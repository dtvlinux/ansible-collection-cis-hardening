#!/usr/bin/env bash
# run-molecule-vm.sh
#
# Start or stop a single headless QEMU/KVM virtual machine used by Molecule
# to test the cis_ubuntu_2404 role.
#
# Design (aligned with DTV Linux Bot's lab VMs, but isolated from them):
#   * Plain QEMU, no libvirt or Vagrant.
#   * Upstream Ubuntu 24.04 cloud image, cached and verified against
#     SHA256SUMS and (when the signing key can be fetched) SHA256SUMS.gpg.
#   * A thin qcow2 overlay per run so the base image stays pristine.
#   * cloud-init seed ISO from cloud-localds (user-data + meta-data).
#   * User-mode networking with SSH hostfwd on 127.0.0.1 only, ports 2230+.
#   * Our own work dir, SSH key and ports — never /workspace/vms or its key.
#   * KVM via `sudo -n` (approved for this bot). One VM at a time.
#   * Memory guard: refuse to start unless MemAvailable >= memory + 700 MiB
#     so we do not crowd out DTV Linux Bot if one of its VMs is running.
#   * BIOS boot by default. A later UEFI scenario should be considered
#     carefully: the role's fat-module rule is on by default and can stop
#     /boot/efi from mounting after reboot.
#
# Usage:
#   run-molecule-vm.sh start    --name ubuntu-2404 [--port 2230] [--memory 2048]
#   run-molecule-vm.sh stop     --name ubuntu-2404
#   run-molecule-vm.sh wait-ssh --name ubuntu-2404 [--port 2230] [--timeout 300]
#
# Work directory (outside the git repo):
#   /workspace/molecule-vms/images/     cached cloud images and checksums
#   /workspace/molecule-vms/keys/       SSH keypair for these VMs only
#   /workspace/molecule-vms/runs/NAME/  overlay, seed, pid, socket, logs

set -euo pipefail

WORKDIR="${MOLECULE_VMS_DIR:-/workspace/molecule-vms}"
IMAGE_NAME="ubuntu-24.04-server-cloudimg-amd64.img"
IMAGE_BASE_URL="https://cloud-images.ubuntu.com/releases/24.04/release"
# UEC / Ubuntu cloud image signing key (used for SHA256SUMS.gpg).
IMAGE_SIGNING_KEY="D2EB44626FDDC30B513D5BB71A5D6C4C7DB87C81"
DEFAULT_PORT=2230
DEFAULT_MEMORY=2048
DEFAULT_TIMEOUT=300
SSH_USER="molecule"
QEMU_NAME_PREFIX="mol-vm"

usage() {
  sed -n '2,32p' "$0" | sed 's/^# \?//'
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

# True if DTV Linux Bot already has a lab VM running (name prefix lp-vm).
dtv_linux_bot_vm_running() {
  pgrep -f 'qemu-system-x86_64.*lp-vm' >/dev/null 2>&1
}

# True if one of our Molecule VMs is already running.
our_vm_running() {
  pgrep -f "qemu-system-x86_64.*${QEMU_NAME_PREFIX}-" >/dev/null 2>&1
}

parse_args() {
  CMD="${1:-}"
  shift || true
  NAME=""
  PORT="$DEFAULT_PORT"
  MEMORY="$DEFAULT_MEMORY"
  TIMEOUT="$DEFAULT_TIMEOUT"
  while [ $# -gt 0 ]; do
    case "$1" in
      --name) NAME="${2:-}"; shift 2 ;;
      --port) PORT="${2:-}"; shift 2 ;;
      --memory) MEMORY="${2:-}"; shift 2 ;;
      --timeout) TIMEOUT="${2:-}"; shift 2 ;;
      -h|--help) usage ;;
      *) die "unknown argument: $1" ;;
    esac
  done
  [ -n "$CMD" ] || usage
  [ -n "$NAME" ] || die "--name is required"
  # Restrict --name before any path is built or any rm runs.
  # The regex alone is not enough: '.' and '..' also match it.
  if [ "$NAME" = "." ] || [ "$NAME" = ".." ]; then
    die "--name must not be '.' or '..'"
  fi
  if ! [[ "$NAME" =~ ^[A-Za-z0-9._-]+$ ]]; then
    die "--name must match ^[A-Za-z0-9._-]+$ (got: $NAME)"
  fi
  case "$CMD" in
    start|stop|wait-ssh) ;;
    *) die "unknown command: $CMD (expected start, stop or wait-ssh)" ;;
  esac
  [[ "$PORT" =~ ^[0-9]+$ ]] && [ "$PORT" -ge 2230 ] || \
    die "--port must be an integer >= 2230 (got: $PORT)"
  [[ "$MEMORY" =~ ^[0-9]+$ ]] && [ "$MEMORY" -ge 1024 ] || \
    die "--memory must be an integer MiB value (got: $MEMORY)"
}

run_dir() { printf '%s/runs/%s' "$WORKDIR" "$NAME"; }

# Confirm a run directory resolves to a subdirectory of $WORKDIR/runs
# before any sudo rm. This is a second guard if --name validation is skipped.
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

# Download the Ubuntu 24.04 release cloud image if needed, then verify it.
ensure_image() {
  local imgdir="$WORKDIR/images"
  local img="$imgdir/$IMAGE_NAME"
  mkdir -p "$imgdir"
  if [ ! -f "$imgdir/SHA256SUMS" ] || [ ! -f "$imgdir/SHA256SUMS.gpg" ]; then
    log "downloading SHA256SUMS and SHA256SUMS.gpg"
    curl -fsSL -o "$imgdir/SHA256SUMS" "$IMAGE_BASE_URL/SHA256SUMS"
    curl -fsSL -o "$imgdir/SHA256SUMS.gpg" "$IMAGE_BASE_URL/SHA256SUMS.gpg"
  fi
  if [ ! -f "$img" ]; then
    log "downloading $IMAGE_NAME"
    curl -fL --retry 3 --retry-delay 5 \
      -o "$img.partial" "$IMAGE_BASE_URL/$IMAGE_NAME"
    mv "$img.partial" "$img"
  fi

  log "verifying SHA256 for $IMAGE_NAME"
  (cd "$imgdir" && sha256sum -c --ignore-missing SHA256SUMS)

  # GPG is best-effort: we require a good signature when the key can be
  # imported, but a keyserver outage must not block a SHA256-verified image.
  local gpghome="$WORKDIR/gnupg"
  mkdir -p "$gpghome"
  chmod 700 "$gpghome"
  if GNUPGHOME="$gpghome" gpg --batch --keyserver hkps://keyserver.ubuntu.com \
       --recv-keys "$IMAGE_SIGNING_KEY" >/dev/null 2>&1 \
     && GNUPGHOME="$gpghome" gpg --batch --verify \
       "$imgdir/SHA256SUMS.gpg" "$imgdir/SHA256SUMS" >/dev/null 2>&1; then
    log "GPG signature on SHA256SUMS is good ($IMAGE_SIGNING_KEY)"
  else
    log "WARNING: could not verify SHA256SUMS.gpg (SHA256 check still passed)"
  fi
}

write_cloud_init() {
  local rdir="$1"
  local pubkey
  pubkey=$(cat "$WORKDIR/keys/molecule_vmkey.pub")
  cat > "$rdir/user-data" <<USERDATA
#cloud-config
hostname: ${NAME}
fqdn: ${NAME}.molecule
manage_etc_hosts: true
users:
  - name: ${SSH_USER}
    groups: [sudo]
    sudo: ALL=(ALL) NOPASSWD:ALL
    shell: /bin/bash
    lock_passwd: true
    ssh_authorized_keys:
      - ${pubkey}
ssh_pwauth: false
package_update: false
package_upgrade: false
runcmd:
  - systemctl disable --now apt-daily.timer apt-daily-upgrade.timer unattended-upgrades.service || true
USERDATA
  # Change instance-id on every create so cloud-init always runs on a new overlay.
  cat > "$rdir/meta-data" <<METADATA
instance-id: ${NAME}-$(date +%s)
local-hostname: ${NAME}
METADATA
  cloud-localds "$rdir/seed.iso" "$rdir/user-data" "$rdir/meta-data"
}

# Graceful shutdown via the QEMU monitor, then delete only this run's files.
# Never touches the cached base image, the SSH key, or anything under /workspace/vms.
cmd_stop() {
  local rdir
  rdir=$(run_dir)
  local sock="$rdir/monitor.sock"
  local pidfile="$rdir/qemu.pid"

  if [ -S "$sock" ]; then
    log "sending system_powerdown to $sock"
    # The socket is created by root because qemu is started with sudo -n.
    printf 'system_powerdown\n' | sudo -n socat - "UNIX-CONNECT:$sock" >/dev/null 2>&1 || true
    local i=0
    while [ "$i" -lt 30 ]; do
      if [ -f "$pidfile" ]; then
        local pid
        pid=$(sudo -n cat "$pidfile" 2>/dev/null || true)
        if [ -n "${pid:-}" ] && sudo -n kill -0 "$pid" 2>/dev/null; then
          sleep 1
          i=$((i + 1))
          continue
        fi
      fi
      # Also exit the wait if the process is already gone.
      if ! pgrep -f "qemu-system-x86_64.*${QEMU_NAME_PREFIX}-${NAME}" >/dev/null 2>&1; then
        break
      fi
      sleep 1
      i=$((i + 1))
    done
  fi

  if [ -f "$pidfile" ]; then
    local pid
    pid=$(sudo -n cat "$pidfile" 2>/dev/null || true)
    if [ -n "${pid:-}" ] && sudo -n kill -0 "$pid" 2>/dev/null; then
      log "QEMU still running (pid $pid); sending SIGTERM"
      sudo -n kill "$pid" || true
      sleep 2
      if sudo -n kill -0 "$pid" 2>/dev/null; then
        log "QEMU still running; sending SIGKILL"
        sudo -n kill -9 "$pid" || true
      fi
    fi
  fi

  # Remove only this run's artefacts (overlay, seed, logs, socket, pidfile).
  # The path must resolve under $WORKDIR/runs/<name>, never $WORKDIR/runs itself.
  assert_run_dir_safe "$rdir"
  if [ -d "$rdir" ]; then
    sudo -n rm -rf -- "$rdir"
    log "removed $rdir"
  else
    log "no run directory $rdir"
  fi
}

cmd_start() {
  need_cmd qemu-system-x86_64
  need_cmd qemu-img
  need_cmd cloud-localds
  need_cmd curl
  need_cmd ssh
  need_cmd sudo
  need_cmd socat

  sudo -n true 2>/dev/null || die "sudo -n is required to start QEMU with KVM"

  if our_vm_running; then
    die "a Molecule VM is already running (only one at a time)"
  fi

  local avail
  avail=$(mem_available_mib)
  local needed=$((MEMORY + 700))
  if [ "$avail" -lt "$needed" ]; then
    if dtv_linux_bot_vm_running; then
      die "only ${avail} MiB available; DTV Linux Bot has a VM running and MemAvailable is below memory+700 (${needed} MiB)"
    fi
    die "only ${avail} MiB available; need at least ${needed} MiB (memory ${MEMORY} + 700)"
  fi
  if dtv_linux_bot_vm_running; then
    log "DTV Linux Bot VM is running; MemAvailable ${avail} MiB is enough to continue"
  fi

  # Fresh run directory each start.
  cmd_stop
  local rdir
  rdir=$(run_dir)
  mkdir -p "$rdir"

  ensure_ssh_key
  ensure_image

  local base="$WORKDIR/images/$IMAGE_NAME"
  local overlay="$rdir/os.qcow2"
  log "creating thin overlay $overlay (20G, backing file $IMAGE_NAME)"
  qemu-img create -f qcow2 -F qcow2 -b "$base" "$overlay" 20G >/dev/null

  write_cloud_init "$rdir"

  local qemu_log="$rdir/qemu.log"
  local serial_log="$rdir/serial.log"
  local sock="$rdir/monitor.sock"
  local pidfile="$rdir/qemu.pid"

  log "starting QEMU (KVM, ${MEMORY} MiB, SSH 127.0.0.1:${PORT})"
  # BIOS boot (no OVMF). KVM is required here; we do not fall back to TCG.
  # stdin/stdout are detached so Molecule can return after wait-ssh.
  setsid nohup sudo -n qemu-system-x86_64 \
    -name "${QEMU_NAME_PREFIX}-${NAME}" \
    -accel kvm -cpu host -smp 2 -m "$MEMORY" \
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
  if ! pgrep -f "qemu-system-x86_64.*${QEMU_NAME_PREFIX}-${NAME}" >/dev/null 2>&1; then
    die "QEMU failed to start; see $qemu_log"
  fi
  log "QEMU started"
}

cmd_wait_ssh() {
  local key="$WORKDIR/keys/molecule_vmkey"
  [ -f "$key" ] || die "SSH key not found: $key"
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
