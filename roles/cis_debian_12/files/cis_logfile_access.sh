#!/usr/bin/env bash
# 6.1.3.1: owner, group and mode of the files in /var/log.
# Usage: cis_logfile_access.sh check|fix
# Prints one line per file that is wrong. With fix the file is corrected.
set -u
mode_arg="${1:-check}"

# Is $1 one of the |-separated names in $2?
one_of() { [[ "|$2|" == *"|$1|"* ]]; }

# Accounts with a login shell from /etc/shells, other than root, may own
# their own log files.
login_shell() {
  local shell
  shell="$(getent passwd "$1" | cut -d: -f7)"
  [ -n "$shell" ] && grep -qxF -- "$shell" /etc/shells && [[ "$shell" != */nologin ]]
}

while IFS= read -r -d '' f; do
  name="${f##*/}"
  dir="${f%/*}"
  # max mode, owners, groups
  if [[ "$dir" == */apt ]]; then
    max=644 users=root groups="root|adm"
  else
    case "$name" in
      lastlog|lastlog.*|wtmp|wtmp.*|wtmp-*|btmp|btmp.*|btmp-*|README)
        max=664 users=root groups="root|utmp" ;;
      cloud-init.log*|localmessages*|waagent.log*)
        max=644 users="root|syslog" groups="root|adm" ;;
      secure|auth.log|syslog|messages)
        max=640 users="root|syslog" groups="root|adm" ;;
      SSSD|sssd)
        max=660 users="root|SSSD" groups="root|SSSD" ;;
      gdm|gdm3)
        max=660 users=root groups="root|gdm|gdm3" ;;
      *.journal|*.journal~)
        max=640 users=root groups="root|systemd-journal" ;;
      *)
        max=640 users="root|syslog" groups="root|adm"
        read -r owner group < <(stat -Lc '%U %G' "$f")
        # A service account may keep its own log file.
        if [ "$owner" = root ] || ! login_shell "$owner"; then
          users="$users|$owner" groups="$groups|$group"
        fi ;;
    esac
  fi
  read -r mode owner group < <(stat -Lc '%a %U %G' "$f")
  extra=$(( 8#$mode & ~8#$max & 8#777 ))
  wrong=()
  [ "$extra" -ne 0 ] && wrong+=("mode $mode, max $max")
  one_of "$owner" "$users" || wrong+=("owner $owner")
  one_of "$group" "$groups" || wrong+=("group $group")
  [ "${#wrong[@]}" -eq 0 ] && continue
  echo "$f: ${wrong[*]}"
  if [ "$mode_arg" = fix ]; then
    [ "$extra" -ne 0 ] && chmod "$(printf '%o' $(( 8#$mode & ~extra )))" "$f"
    one_of "$owner" "$users" || chown root "$f"
    one_of "$group" "$groups" || chgrp root "$f"
  fi
done < <(find -L /var/log -type f \( -perm /0137 -o ! -user root -o ! -group root \) -print0 2>/dev/null)
exit 0
