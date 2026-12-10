#!/usr/bin/env bash
# Home directories and dot files of local users who can log in.
# Usage: cis_user_homes.sh homes|dotfiles|dotdirs check|fix   (7.2.9 - 7.2.11)
#        cis_user_homes.sh list                        (print the home directories)
# FIX lines are fixed with fix. REVIEW lines need a person to look.
set -u
what="${1:-}" action="${2:-check}"

shells="$(grep -E '^/' /etc/shells | grep -v '/nologin$' | sort -u)"

# Remove the mode bits in $2 (octal) from $1 when set. Prints FIX lines.
tighten() {
  local f="$1" deny="$2" mode
  mode="$(stat -Lc '%a' "$f")"
  if (( 8#$mode & 8#$deny )); then
    echo "FIX $f: mode $mode"
    [ "$action" = fix ] && chmod "$(printf '%o' $(( 8#$mode & ~8#$deny )))" "$f"
  fi
}

getent passwd | while IFS=: read -r user _ _ gid _ home shell; do
  grep -qxF -- "$shell" <<< "$shells" || continue
  if [ ! -d "$home" ]; then
    [ "$what" = homes ] && echo "REVIEW $user: home $home does not exist"
    continue
  fi
  case "$what" in
    homes)
      owner="$(stat -Lc '%U' "$home")"
      if [ "$owner" != "$user" ]; then
        echo "FIX $home: owned by $owner, not $user"
        [ "$action" = fix ] && chown "$user" "$home"
      fi
      # 1027: group write, all access for others and the sticky bit.
      tighten "$home" 1027
      ;;
    list)
      # Without a trailing slash, so the path matches what find prints.
      home="${home%/}"
      echo "${home:-/}"
      ;;
    dotfiles)
      group="$(getent group "$gid" | cut -d: -f1)"
      while IFS= read -r -d '' f; do
        case "${f##*/}" in
          .forward|.rhost)
            echo "REVIEW $f: remove it by hand" ;;
          .netrc|.bash_history)
            tighten "$f" 177 ;;
          *)
            tighten "$f" 133 ;;
        esac
        read -r fowner fgroup < <(stat -Lc '%U %G' "$f")
        if [ "$fowner" != "$user" ]; then
          echo "FIX $f: owned by $fowner, not $user"
          [ "$action" = fix ] && chown "$user" "$f"
        fi
        if [ -n "$group" ] && [ "$fgroup" != "$group" ]; then
          echo "FIX $f: group $fgroup, not $group"
          [ "$action" = fix ] && chgrp "$group" "$f"
        fi
      done < <(find "$home" -xdev -type f -name '.*' -print0 2>/dev/null)
      ;;
    dotdirs)
      # Dot directories at the top of the home: 0750 or tighter, .ssh 0700
      # or tighter, owned by the user and the user's primary group.
      group="$(getent group "$gid" | cut -d: -f1)"
      while IFS= read -r -d '' d; do
        case "${d##*/}" in
          .ssh) tighten "$d" 077 ;;
          *) tighten "$d" 027 ;;
        esac
        read -r downer dgroup < <(stat -Lc '%U %G' "$d")
        if [ "$downer" != "$user" ]; then
          echo "FIX $d: owned by $downer, not $user"
          [ "$action" = fix ] && chown "$user" "$d"
        fi
        if [ -n "$group" ] && [ "$dgroup" != "$group" ]; then
          echo "FIX $d: group $dgroup, not $group"
          [ "$action" = fix ] && chgrp "$group" "$d"
        fi
      done < <(find "$home" -mindepth 1 -maxdepth 1 -xdev -type d -name '.*' -print0 2>/dev/null)
      ;;
    *)
      echo "usage: $0 homes|dotfiles|dotdirs [check|fix] or $0 list" >&2
      exit 2
      ;;
  esac
done
exit 0
