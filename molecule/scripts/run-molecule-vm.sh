#!/usr/bin/env bash
# Start or stop a QEMU/KVM VM for Molecule (Ubuntu 24.04, 26.04 or 22.04, Debian 12,
# Debian 13 or Rocky Linux 9).
#
# Usage:
#   run-molecule-vm.sh start    --name ubuntu-2404 [--port 2230] [--memory 2048] [--cpus 2]
#                               [--firmware bios|uefi] [--release 24.04|26.04|22.04|debian12|debian13|rocky9]
#                               [--disk 20]
#   run-molecule-vm.sh stop     --name ubuntu-2404
#   run-molecule-vm.sh wait-ssh --name ubuntu-2404 [--port 2230] [--timeout 300]
#
# Work directory (MOLECULE_VMS_DIR, default /workspace/molecule-vms):
#   images/     cloud images and their SHA256SUMS-<release> or SHA512SUMS-<release> files
#   keys/       SSH keypair
#   runs/NAME/  overlay, seed, pid, socket, logs
#
# Release: the cloud image, Ubuntu 24.04 (default), Ubuntu 26.04, Ubuntu 22.04,
# debian12 or debian13. The Ubuntu images come from cloud-images.ubuntu.com and
# are checked against SHA256SUMS and its GPG signature.
# --release or MOLECULE_VM_RELEASE sets it. debian12 and debian13 are the
# official Debian 12 (bookworm) and Debian 13 (trixie) "generic" cloud
# images, which have the full Debian kernel. Debian publishes a SHA512SUMS
# file for them but no signature, so only the checksum is checked.
# rocky9 is the official Rocky Linux 9 GenericCloud Base image. Its CHECKSUM
# file is signed with the Rocky Linux 9 release key, which is fetched from
# dl.rockylinux.org and must have the fingerprint in ROCKY9_SIGNING_KEY.
# Set MOLECULE_APT_HTTP=1 to make the Debian VM fetch packages over HTTP
# instead of HTTPS, for networks where apt cannot make TLS connections.
#
# One VM per name. Use another name and port for a second run at the same
# time (MOLECULE_VM_NAME and MOLECULE_SSH_PORT in molecule.yml).
# QEMU runs through sudo -n by default. Set MOLECULE_SUDO to an empty string
# to run it as your own user (needs access to /dev/kvm, for example by being
# in the kvm group). Set MOLECULE_QEMU_ACCEL=tcg to run without KVM; it is
# much slower, so the SSH wait is at least 1800s then.
# SSH on 127.0.0.1, ports 2230+.
# Start is refused unless MemAvailable >= memory + 700 MiB.
#
# Firmware: BIOS (SeaBIOS) by default. --firmware uefi boots with OVMF, so the
# guest has /sys/firmware/efi and mounts the EFI system partition (vfat) on
# /boot/efi. The Ubuntu cloud image boots under both. OVMF comes from the
# "ovmf" package (Debian and Ubuntu). Each run gets its own copy of the
# variable store at runs/NAME/OVMF_VARS.fd, which stop deletes with the run.
# The script looks for these pairs and uses the first one that exists:
#   /usr/share/OVMF/OVMF_CODE_4M.fd + /usr/share/OVMF/OVMF_VARS_4M.fd
#   /usr/share/OVMF/OVMF_CODE.fd    + /usr/share/OVMF/OVMF_VARS.fd
# To use other files set MOLECULE_OVMF_CODE and MOLECULE_OVMF_VARS together.

set -euo pipefail

WORKDIR="${MOLECULE_VMS_DIR:-/workspace/molecule-vms}"
DEFAULT_RELEASE="${MOLECULE_VM_RELEASE:-24.04}"
# IMAGE_NAME and IMAGE_BASE_URL are set from the release in parse_args.
IMAGE_NAME=""
IMAGE_BASE_URL=""
SUMS_NAME=""
# Ubuntu cloud image signing key (SHA256SUMS.gpg).
IMAGE_SIGNING_KEY="D2EB44626FDDC30B513D5BB71A5D6C4C7DB87C81"
# Rocky Linux 9 release key (RPM-GPG-KEY-Rocky-9), signs the image CHECKSUM.
ROCKY9_SIGNING_KEY="21CB256AE16FC54C6E652949702D426D350D275D"
ROCKY9_KEY_URL="https://dl.rockylinux.org/pub/rocky/RPM-GPG-KEY-Rocky-9"
DEFAULT_PORT=2230
DEFAULT_MEMORY=2048
DEFAULT_CPUS=2
DEFAULT_TIMEOUT=300
DEFAULT_FIRMWARE=bios
# Size of the VM's overlay disk in GiB. The guest grows its root filesystem to
# it on first boot. A desktop install (task-gnome-desktop) needs more than the
# default 20.
DEFAULT_DISK="${MOLECULE_VM_DISK:-20}"
# kvm or tcg.
ACCEL="${MOLECULE_QEMU_ACCEL:-kvm}"
TCG_MIN_TIMEOUT=1800
SSH_USER="molecule"
QEMU_NAME_PREFIX="mol-vm"
# Command put in front of QEMU and the cleanup commands. Empty means none.
read -r -a SUDO <<< "${MOLECULE_SUDO-sudo -n}"

usage() {
  cat <<'USAGE'
Start or stop a QEMU/KVM VM for Molecule (Ubuntu 24.04, 26.04 or 22.04, Debian 12,
Debian 13 or Rocky Linux 9).

Usage:
  run-molecule-vm.sh start    --name ubuntu-2404 [--port 2230] [--memory 2048] [--cpus 2]
                              [--firmware bios|uefi] [--release 24.04|26.04|22.04|debian12|debian13|rocky9]
                              [--disk 20]
  run-molecule-vm.sh stop     --name ubuntu-2404
  run-molecule-vm.sh wait-ssh --name ubuntu-2404 [--port 2230] [--timeout 300]
USAGE
  exit 2
}

log() { printf '%s %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$*"; }
die() { printf 'ERROR: %s\n' "$*" >&2; exit 1; }

need_cmd() {
  command -v "$1" >/dev/null 2>&1 || die "required command not found: $1"
}

mem_available_mib() {
  awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo
}

# qemu-system-x86_64 process named lp-vm-*.
dtv_linux_bot_vm_running() {
  pgrep -f 'qemu-system-x86_64.*lp-vm' >/dev/null 2>&1
}

# A VM with this name is running.
our_vm_running() {
  pgrep -f "qemu-system-x86_64 -name ${QEMU_NAME_PREFIX}-${NAME}( |$)" >/dev/null 2>&1
}

# Something already listens on the SSH port.
port_in_use() {
  (exec 3<>"/dev/tcp/127.0.0.1/${PORT}") 2>/dev/null
}

parse_args() {
  CMD="${1:-}"
  shift || true
  NAME=""
  PORT="$DEFAULT_PORT"
  MEMORY="$DEFAULT_MEMORY"
  CPUS="$DEFAULT_CPUS"
  TIMEOUT="$DEFAULT_TIMEOUT"
  FIRMWARE="$DEFAULT_FIRMWARE"
  RELEASE="$DEFAULT_RELEASE"
  DISK="$DEFAULT_DISK"
  while [ $# -gt 0 ]; do
    case "$1" in
      --name)
        if [ $# -lt 2 ] || [ -z "${2:-}" ]; then
          die "--name requires a value"
        fi
        NAME="$2"
        shift 2
        ;;
      --port) PORT="${2:-}"; shift 2 ;;
      --memory) MEMORY="${2:-}"; shift 2 ;;
      --cpus) CPUS="${2:-}"; shift 2 ;;
      --timeout) TIMEOUT="${2:-}"; shift 2 ;;
      --firmware) FIRMWARE="${2:-}"; shift 2 ;;
      --release) RELEASE="${2:-}"; shift 2 ;;
      --disk) DISK="${2:-}"; shift 2 ;;
      -h|--help) usage ;;
      *) die "unknown argument: $1" ;;
    esac
  done
  [ -n "$CMD" ] || usage
  [ -n "$NAME" ] || die "--name is required"
  # '.' and '..' also match the character class below.
  if [ "$NAME" = "." ] || [ "$NAME" = ".." ]; then
    die "--name must not be '.' or '..'"
  fi
  if [[ "$NAME" == -* ]]; then
    die "--name must not start with '-'"
  fi
  if ! [[ "$NAME" =~ ^[A-Za-z0-9._-]+$ ]]; then
    die "--name must match ^[A-Za-z0-9._-]+$ (got: $NAME)"
  fi
  case "$CMD" in
    start|stop|wait-ssh) ;;
    *) die "unknown command: $CMD (expected start, stop or wait-ssh)" ;;
  esac
  if ! [[ "$PORT" =~ ^[0-9]+$ ]] || [ "$PORT" -lt 2230 ]; then
    die "--port must be an integer >= 2230 (got: $PORT)"
  fi
  if ! [[ "$MEMORY" =~ ^[0-9]+$ ]] || [ "$MEMORY" -lt 1024 ]; then
    die "--memory must be an integer MiB value (got: $MEMORY)"
  fi
  if ! [[ "$CPUS" =~ ^[0-9]+$ ]] || [ "$CPUS" -lt 1 ]; then
    die "--cpus must be an integer >= 1 (got: $CPUS)"
  fi
  if ! [[ "$DISK" =~ ^[0-9]+$ ]] || [ "$DISK" -lt 5 ]; then
    die "--disk must be an integer GiB value of 5 or more (got: $DISK)"
  fi
  case "$FIRMWARE" in
    bios|uefi) ;;
    *) die "--firmware must be bios or uefi (got: $FIRMWARE)" ;;
  esac
  case "$RELEASE" in
    24.04|26.04|22.04)
      IMAGE_NAME="ubuntu-${RELEASE}-server-cloudimg-amd64.img"
      IMAGE_BASE_URL="https://cloud-images.ubuntu.com/releases/${RELEASE}/release"
      SUMS_NAME=SHA256SUMS
      ;;
    debian12)
      IMAGE_NAME="debian-12-generic-amd64.qcow2"
      IMAGE_BASE_URL="https://cloud.debian.org/images/cloud/bookworm/latest"
      SUMS_NAME=SHA512SUMS
      ;;
    debian13)
      IMAGE_NAME="debian-13-generic-amd64.qcow2"
      IMAGE_BASE_URL="https://cloud.debian.org/images/cloud/trixie/latest"
      SUMS_NAME=SHA512SUMS
      ;;
    rocky9)
      IMAGE_NAME="Rocky-9-GenericCloud-Base.latest.x86_64.qcow2"
      IMAGE_BASE_URL="https://dl.rockylinux.org/pub/rocky/9/images/x86_64"
      SUMS_NAME=CHECKSUM
      ;;
    *) die "--release must be 24.04, 26.04, 22.04, debian12, debian13 or rocky9 (got: $RELEASE)" ;;
  esac
}

run_dir() { printf '%s/runs/%s' "$WORKDIR" "$NAME"; }

# Resolved path must be a subdirectory of $WORKDIR/runs.
assert_run_dir_safe() {
  local rdir="$1"
  local runs_root resolved
  command -v realpath >/dev/null 2>&1 || die "realpath is required to validate the run directory"
  runs_root=$(realpath -m "$WORKDIR/runs")
  resolved=$(realpath -m "$rdir")
  case "$resolved" in
    "$runs_root"/*) ;;
    *)
      die "refusing to remove '$resolved'; it is not under '$runs_root'"
      ;;
  esac
}

ensure_ssh_key() {
  local key="$WORKDIR/keys/molecule_vmkey"
  mkdir -p "$WORKDIR/keys"
  if [ ! -f "$key" ]; then
    ssh-keygen -t ed25519 -N '' -f "$key" -C 'molecule-cis-hardening@local'
    log "generated SSH key $key"
  fi
}

# Download and verify the cloud image for RELEASE if it is not already cached.
# Each release keeps its own checksum file (SHA256SUMS-<release> for Ubuntu,
# SHA512SUMS-<release> for Debian). Ubuntu also has a .gpg signature.
ensure_image() {
  local imgdir="$WORKDIR/images"
  local img="$imgdir/$IMAGE_NAME"
  mkdir -p "$imgdir"
  if [ "$SUMS_NAME" = CHECKSUM ]; then
    ensure_image_rocky "$imgdir" "$img"
    return 0
  fi
  local sums="$imgdir/${SUMS_NAME}-${RELEASE}"
  local signed=true
  [ "$SUMS_NAME" = SHA256SUMS ] || signed=false
  # A 24.04 cache made before per-release files keeps its plain SHA256SUMS, so
  # the cached image is checked against the sums it was downloaded with.
  if [ "$RELEASE" = 24.04 ] && [ ! -f "$sums" ] && [ -f "$imgdir/SHA256SUMS" ] && [ -f "$imgdir/SHA256SUMS.gpg" ]; then
    sums="$imgdir/SHA256SUMS"
  fi
  # The Debian images are bookworm/latest and trixie/latest, so a re-downloaded image can be newer
  # than the cached SHA512SUMS. Download the sums again whenever the image is
  # (re)downloaded.
  if [ ! -f "$sums" ] || { [ "$signed" = true ] && [ ! -f "$sums.gpg" ]; } \
     || { [ "$SUMS_NAME" = SHA512SUMS ] && [ ! -f "$img" ]; }; then
    log "downloading $SUMS_NAME for $RELEASE"
    curl -fsSL -o "$sums" "$IMAGE_BASE_URL/$SUMS_NAME"
    if [ "$signed" = true ]; then
      curl -fsSL -o "$sums.gpg" "$IMAGE_BASE_URL/SHA256SUMS.gpg"
    fi
  fi
  if [ ! -f "$img" ]; then
    log "downloading $IMAGE_NAME"
    curl -fL --retry 3 --retry-delay 5 \
      -o "$img.partial" "$IMAGE_BASE_URL/$IMAGE_NAME"
    mv "$img.partial" "$img"
  fi

  if [ "$SUMS_NAME" = SHA512SUMS ]; then
    log "verifying SHA512 for $IMAGE_NAME"
    (cd "$imgdir" && grep -E "  ${IMAGE_NAME}\$" "$(basename "$sums")" | sha512sum -c -)
    log "Debian publishes no signature for $SUMS_NAME; only the checksum was checked"
    return 0
  fi

  log "verifying SHA256 for $IMAGE_NAME"
  (cd "$imgdir" && sha256sum -c --ignore-missing "$(basename "$sums")")

  # SHA256 is required. GPG verification is skipped if the signing key cannot be fetched.
  local gpghome="$WORKDIR/gnupg"
  mkdir -p "$gpghome"
  chmod 700 "$gpghome"
  if GNUPGHOME="$gpghome" gpg --batch --keyserver hkps://keyserver.ubuntu.com \
       --recv-keys "$IMAGE_SIGNING_KEY" >/dev/null 2>&1 \
     && GNUPGHOME="$gpghome" gpg --batch --verify \
       "$sums.gpg" "$sums" >/dev/null 2>&1; then
    log "GPG signature on SHA256SUMS is good ($IMAGE_SIGNING_KEY)"
  else
    log "WARNING: could not verify SHA256SUMS.gpg (SHA256 check still passed)"
  fi
}

# Rocky Linux publishes one CHECKSUM file per image, next to it, with a
# detached GPG signature (.CHECKSUM.asc). The image is "latest", so the
# CHECKSUM is fetched again whenever the image is (re)downloaded. The
# signature must be good, from the key with fingerprint ROCKY9_SIGNING_KEY.
ensure_image_rocky() {
  local imgdir="$1" img="$2"
  local sums="$img.CHECKSUM"
  if [ ! -f "$img" ] || [ ! -f "$sums" ] || [ ! -f "$sums.asc" ]; then
    log "downloading $IMAGE_NAME.CHECKSUM and its signature"
    curl -fsSL -o "$sums" "$IMAGE_BASE_URL/$IMAGE_NAME.CHECKSUM"
    curl -fsSL -o "$sums.asc" "$IMAGE_BASE_URL/$IMAGE_NAME.CHECKSUM.asc"
  fi
  if [ ! -f "$img" ]; then
    log "downloading $IMAGE_NAME"
    curl -fL --retry 3 --retry-delay 5 \
      -o "$img.partial" "$IMAGE_BASE_URL/$IMAGE_NAME"
    mv "$img.partial" "$img"
  fi

  local gpghome="$WORKDIR/gnupg"
  mkdir -p "$gpghome"
  chmod 700 "$gpghome"
  if ! GNUPGHOME="$gpghome" gpg --batch --list-keys "$ROCKY9_SIGNING_KEY" >/dev/null 2>&1; then
    curl -fsSL "$ROCKY9_KEY_URL" | GNUPGHOME="$gpghome" gpg --batch --import >/dev/null 2>&1 \
      || die "could not import the Rocky Linux 9 key from $ROCKY9_KEY_URL"
  fi
  local status
  status=$(GNUPGHOME="$gpghome" gpg --batch --status-fd 1 --verify "$sums.asc" "$sums" 2>/dev/null || true)
  if ! grep -q "^\[GNUPG:\] VALIDSIG $ROCKY9_SIGNING_KEY " <<< "$status"; then
    die "the signature on $IMAGE_NAME.CHECKSUM is not a good signature from $ROCKY9_SIGNING_KEY"
  fi
  log "GPG signature on $IMAGE_NAME.CHECKSUM is good ($ROCKY9_SIGNING_KEY)"

  # The file holds lines such as "SHA256 (name) = hash". Only that line is checked.
  log "verifying SHA256 for $IMAGE_NAME"
  (cd "$imgdir" && grep -E "^SHA256 \($IMAGE_NAME\) = " "$(basename "$sums")" | sha256sum -c -)
}

write_cloud_init() {
  local rdir="$1"
  local pubkey admin_group timers
  pubkey=$(cat "$WORKDIR/keys/molecule_vmkey.pub")
  # The admin group is sudo on Debian and Ubuntu, wheel on Rocky Linux. The
  # timers that refresh package lists in the background are turned off, so
  # they do not hold the package manager lock during a test.
  if [ "$RELEASE" = rocky9 ]; then
    admin_group=wheel
    timers="dnf-makecache.timer"
  else
    admin_group=sudo
    timers="apt-daily.timer apt-daily-upgrade.timer unattended-upgrades.service"
  fi
  cat > "$rdir/user-data" <<USERDATA
#cloud-config
hostname: ${NAME}
fqdn: ${NAME}.molecule
manage_etc_hosts: true
users:
  - name: ${SSH_USER}
    groups: [${admin_group}]
    sudo: ALL=(ALL) NOPASSWD:ALL
    shell: /bin/bash
    lock_passwd: true
    ssh_authorized_keys:
      - ${pubkey}
ssh_pwauth: false
package_update: false
package_upgrade: false
runcmd:
  - systemctl disable --now ${timers} || true
USERDATA
  # MOLECULE_APT_HTTP=1: fetch Debian packages over plain HTTP. Some networks
  # (for example a proxy that breaks apt's TLS handshake) need this. apt still
  # checks the archive signatures, so the packages are verified either way.
  if [ "${MOLECULE_APT_HTTP:-0}" = 1 ] && [[ "$RELEASE" == debian1[23] ]]; then
    # runcmd runs after cloud-init writes the APT mirror files.
    cat >> "$rdir/user-data" <<'APTHTTP'
  - sed -i 's|https://|http://|' /etc/apt/mirrors/debian.list /etc/apt/mirrors/debian-security.list
APTHTTP
  fi
  # New instance-id so cloud-init runs on a new overlay.
  cat > "$rdir/meta-data" <<METADATA
instance-id: ${NAME}-$(date +%s)
local-hostname: ${NAME}
METADATA
  cloud-localds "$rdir/seed.iso" "$rdir/user-data" "$rdir/meta-data"
}

# Stop the VM and delete this run's files only.
cmd_stop() {
  local rdir
  rdir=$(run_dir)
  local sock="$rdir/monitor.sock"
  local pidfile="$rdir/qemu.pid"

  # Without socat the VM is stopped with SIGTERM below instead.
  if [ -S "$sock" ] && command -v socat >/dev/null 2>&1; then
    log "sending system_powerdown to $sock"
    # The monitor socket is root-owned when QEMU runs under sudo.
    printf 'system_powerdown\n' | "${SUDO[@]}" socat - "UNIX-CONNECT:$sock" >/dev/null 2>&1 || true
    local i=0
    while [ "$i" -lt 30 ]; do
      if [ -f "$pidfile" ]; then
        local pid
        pid=$("${SUDO[@]}" cat "$pidfile" 2>/dev/null || true)
        if [ -n "${pid:-}" ] && "${SUDO[@]}" kill -0 "$pid" 2>/dev/null; then
          sleep 1
          i=$((i + 1))
          continue
        fi
      fi
      if ! pgrep -f "qemu-system-x86_64 -name ${QEMU_NAME_PREFIX}-${NAME}( |$)" >/dev/null 2>&1; then
        break
      fi
      sleep 1
      i=$((i + 1))
    done
  fi

  if [ -f "$pidfile" ]; then
    local pid
    pid=$("${SUDO[@]}" cat "$pidfile" 2>/dev/null || true)
    if [ -n "${pid:-}" ] && "${SUDO[@]}" kill -0 "$pid" 2>/dev/null; then
      log "QEMU still running (pid $pid); sending SIGTERM"
      "${SUDO[@]}" kill "$pid" || true
      sleep 2
      if "${SUDO[@]}" kill -0 "$pid" 2>/dev/null; then
        log "QEMU still running; sending SIGKILL"
        "${SUDO[@]}" kill -9 "$pid" || true
      fi
    fi
  fi

  assert_run_dir_safe "$rdir"
  if [ -d "$rdir" ]; then
    "${SUDO[@]}" rm -rf -- "$rdir"
    log "removed $rdir"
  else
    log "no run directory $rdir"
  fi
}

# Find the OVMF firmware for --firmware uefi. Sets OVMF_CODE and OVMF_VARS_SRC.
# CODE and VARS must come from the same build, so they are picked as a pair.
find_ovmf() {
  local code vars
  OVMF_CODE=""
  OVMF_VARS_SRC=""
  if [ -n "${MOLECULE_OVMF_CODE:-}" ] || [ -n "${MOLECULE_OVMF_VARS:-}" ]; then
    [ -n "${MOLECULE_OVMF_CODE:-}" ] && [ -n "${MOLECULE_OVMF_VARS:-}" ] \
      || die "set both MOLECULE_OVMF_CODE and MOLECULE_OVMF_VARS, or neither"
    [ -r "$MOLECULE_OVMF_CODE" ] || die "MOLECULE_OVMF_CODE is not readable: $MOLECULE_OVMF_CODE"
    [ -r "$MOLECULE_OVMF_VARS" ] || die "MOLECULE_OVMF_VARS is not readable: $MOLECULE_OVMF_VARS"
    OVMF_CODE="$MOLECULE_OVMF_CODE"
    OVMF_VARS_SRC="$MOLECULE_OVMF_VARS"
    return 0
  fi
  for pair in \
    "/usr/share/OVMF/OVMF_CODE_4M.fd /usr/share/OVMF/OVMF_VARS_4M.fd" \
    "/usr/share/OVMF/OVMF_CODE.fd /usr/share/OVMF/OVMF_VARS.fd"; do
    read -r code vars <<< "$pair"
    if [ -r "$code" ] && [ -r "$vars" ]; then
      OVMF_CODE="$code"
      OVMF_VARS_SRC="$vars"
      return 0
    fi
  done
  die "--firmware uefi needs OVMF, but no firmware pair was found under /usr/share/OVMF (expected OVMF_CODE_4M.fd and OVMF_VARS_4M.fd). Install the ovmf package, or set MOLECULE_OVMF_CODE and MOLECULE_OVMF_VARS."
}

cmd_start() {
  need_cmd qemu-system-x86_64
  need_cmd qemu-img
  need_cmd cloud-localds
  need_cmd curl
  need_cmd ssh
  if [ "${#SUDO[@]}" -gt 0 ]; then
    need_cmd "${SUDO[0]}"
  fi

  if [ "${#SUDO[@]}" -gt 0 ]; then
    "${SUDO[@]}" true 2>/dev/null || die "'${SUDO[*]}' does not work; set MOLECULE_SUDO= to run QEMU as your own user"
  elif [ ! -w /dev/kvm ] && [ "$ACCEL" = kvm ]; then
    die "/dev/kvm is not writable by this user"
  fi

  # Fail before anything is created when the firmware is missing.
  if [ "$FIRMWARE" = uefi ]; then
    find_ovmf
  fi

  if our_vm_running; then
    die "a Molecule VM named ${NAME} is already running"
  fi
  if port_in_use; then
    die "port ${PORT} is already in use, set another port"
  fi

  local avail
  avail=$(mem_available_mib)
  local needed=$((MEMORY + 700))
  if [ "$avail" -lt "$needed" ]; then
    if dtv_linux_bot_vm_running; then
      die "only ${avail} MiB available; an lp-vm process is running and MemAvailable is below memory+700 (${needed} MiB)"
    fi
    die "only ${avail} MiB available; need at least ${needed} MiB (memory ${MEMORY} + 700)"
  fi
  if dtv_linux_bot_vm_running; then
    log "an lp-vm process is running; MemAvailable ${avail} MiB is enough to continue"
  fi

  cmd_stop
  local rdir
  rdir=$(run_dir)
  mkdir -p "$rdir"

  ensure_ssh_key
  ensure_image

  local base="$WORKDIR/images/$IMAGE_NAME"
  local overlay="$rdir/os.qcow2"
  log "creating thin overlay $overlay (${DISK}G, backing file $IMAGE_NAME)"
  qemu-img create -f qcow2 -F qcow2 -b "$base" "$overlay" "${DISK}G" >/dev/null

  write_cloud_init "$rdir"

  # BIOS is the QEMU default. UEFI needs the q35 machine type and the OVMF
  # code image (read-only) plus a private, writable copy of the variable store.
  local fw_args=()
  if [ "$FIRMWARE" = uefi ]; then
    cp -- "$OVMF_VARS_SRC" "$rdir/OVMF_VARS.fd"
    fw_args=(
      -machine q35
      -drive "if=pflash,format=raw,unit=0,readonly=on,file=${OVMF_CODE}"
      -drive "if=pflash,format=raw,unit=1,file=${rdir}/OVMF_VARS.fd"
    )
  fi

  local qemu_log="$rdir/qemu.log"
  local serial_log="$rdir/serial.log"
  local sock="$rdir/monitor.sock"
  local pidfile="$rdir/qemu.pid"

  local accel_args
  case "$ACCEL" in
    kvm) accel_args=(-accel kvm -cpu host) ;;
    tcg) accel_args=(-accel "tcg,thread=multi" -cpu max) ;;
    *) die "MOLECULE_QEMU_ACCEL must be kvm or tcg, not ${ACCEL}" ;;
  esac

  log "starting QEMU (${ACCEL}, ${FIRMWARE}, ${CPUS} CPUs, ${MEMORY} MiB, SSH 127.0.0.1:${PORT})"
  setsid nohup "${SUDO[@]}" qemu-system-x86_64 \
    -name "${QEMU_NAME_PREFIX}-${NAME}" \
    "${accel_args[@]}" ${fw_args[@]+"${fw_args[@]}"} -smp "$CPUS" -m "$MEMORY" \
    -drive "file=${overlay},if=virtio,format=qcow2" \
    -drive "file=${rdir}/seed.iso,if=virtio,format=raw,readonly=on" \
    -netdev "user,id=n0,hostfwd=tcp:127.0.0.1:${PORT}-:22" \
    -device virtio-net-pci,netdev=n0 \
    -monitor "unix:${sock},server,nowait" \
    -serial "file:${serial_log}" \
    -display none \
    -pidfile "$pidfile" \
    </dev/null >"$qemu_log" 2>&1 &

  sleep 3
  if [ -s "$qemu_log" ]; then
    cat "$qemu_log"
  fi
  if ! pgrep -f "qemu-system-x86_64 -name ${QEMU_NAME_PREFIX}-${NAME}( |$)" >/dev/null 2>&1; then
    die "QEMU failed to start; see $qemu_log"
  fi
  log "QEMU started"
}

cmd_wait_ssh() {
  local key="$WORKDIR/keys/molecule_vmkey"
  [ -f "$key" ] || die "SSH key not found: $key"
  if [ "$ACCEL" = tcg ] && [ "$TIMEOUT" -lt "$TCG_MIN_TIMEOUT" ]; then
    TIMEOUT="$TCG_MIN_TIMEOUT"
  fi
  log "waiting up to ${TIMEOUT}s for SSH on 127.0.0.1:${PORT}"
  local start now
  start=$(date +%s)
  while true; do
    if ssh -i "$key" -p "$PORT" \
         -o StrictHostKeyChecking=no \
         -o UserKnownHostsFile=/dev/null \
         -o IdentitiesOnly=yes \
         -o ConnectTimeout=5 \
         -o BatchMode=yes \
         "${SSH_USER}@127.0.0.1" 'cloud-init status --wait >/dev/null 2>&1 || true; echo ready' \
         >/dev/null 2>&1; then
      log "SSH is up and cloud-init has finished (or is absent)"
      return 0
    fi
    now=$(date +%s)
    if [ $((now - start)) -ge "$TIMEOUT" ]; then
      die "timed out waiting for SSH on 127.0.0.1:${PORT}"
    fi
    sleep 3
  done
}

parse_args "$@"
case "$CMD" in
  start) cmd_start; cmd_wait_ssh ;;
  stop) cmd_stop ;;
  wait-ssh) cmd_wait_ssh ;;
esac
