#!/usr/bin/env bash
# Look through the local file systems.
# Usage: cis_local_files.sh world-writable check|fix   (7.1.11)
#        cis_local_files.sh unowned                    (7.1.12)
#        cis_local_files.sh setid                      (7.1.13)
# CIS_SKIP_DIRS: directories (one per line) that world-writable leaves alone.
# Only the directory itself is skipped, not what is inside it.
# CIS_EXCLUDE_PATHS: paths (one per line) that unowned leaves out, with
# everything under them.
set -u
what="${1:-}" action="${2:-check}"
skip_dirs="${CIS_SKIP_DIRS:-}"
exclude_paths="${CIS_EXCLUDE_PATHS:-}"

# find arguments that leave the excluded paths and what is inside them out.
exclude=()
while IFS= read -r p; do
  [ -n "$p" ] && exclude+=( \( -path "${p%/}" -o -path "${p%/}/*" \) -prune -o )
done <<< "$exclude_paths"

# File systems that are not on a local disk, or that the kernel makes up.
skip_types="$(awk '$1 == "nodev" {print $2}' /proc/filesystems | paste -sd'|')"
skip_types="${skip_types}|vfat|msdos|iso9660|nfs|nfs4|cifs|smb3|fuse.sshfs"

mounts() {
  findmnt -rnk -o TARGET,FSTYPE | while read -r target fstype; do
    [[ "$fstype" =~ ^($skip_types)$ ]] && continue
    printf '%b\n' "$target"
  done
}

# Paths other tools own and change all the time. Docker and LXD keep their
# image layers and containers under */docker/* and */lxd/*, and a change
# there can break a container.
prune=( \( -path '*/containers/storage/*' -o -path '*/containerd/*' -o -path '*/kubelet/*'
          -o -path '*/docker/*' -o -path '*/lxd/*'
          -o -path '/snap/*' -o -path '/boot/efi/*' \) -prune -o )

while IFS= read -r m; do
  case "$what" in
    world-writable)
      while IFS= read -r -d '' p; do
        if [ -f "$p" ]; then
          echo "FIX $p: file is writable by everyone"
          [ "$action" = fix ] && chmod o-w "$p"
        elif [ -d "$p" ] && [ ! -k "$p" ]; then
          [ -n "$skip_dirs" ] && grep -qxF -- "$p" <<< "$skip_dirs" && continue
          echo "FIX $p: directory is writable by everyone without the sticky bit"
          [ "$action" = fix ] && chmod +t "$p"
        fi
      done < <(find "$m" -xdev "${prune[@]}" \( -type f -o -type d \) -perm -0002 -print0 2>/dev/null)
      ;;
    unowned)
      find "$m" -xdev "${prune[@]}" "${exclude[@]}" \( -nouser -o -nogroup \) -printf 'REVIEW %p: no owner or group\n' 2>/dev/null
      ;;
    setid)
      find "$m" -xdev "${prune[@]}" -type f -perm /6000 -printf '%p\n' 2>/dev/null
      ;;
    *)
      echo "usage: $0 world-writable|unowned|setid [check|fix]" >&2
      exit 2
      ;;
  esac
done < <(mounts | sort -u)
exit 0
