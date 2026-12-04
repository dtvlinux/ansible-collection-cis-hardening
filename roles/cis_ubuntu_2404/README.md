# cis_ubuntu_2404

Applies or audits the CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0 on Ubuntu 24.04 (noble).

The rules are grouped as in the benchmark: filesystem kernel modules and partitions (1.1), package management (1.2), AppArmor (1.3), bootloader (1.4), process hardening (1.5), banners (1.6), GDM (1.7), server and client services (2.1, 2.2), time synchronization (2.3), job schedulers (2.4), network (3.1 to 3.3), the ufw firewall (4.1), SSH (5.1), sudo (5.2), PAM (5.3), user accounts (5.4), logging (6.1), auditd (6.2), AIDE (6.3), and system file and user and group checks (7.1, 7.2).

This is a hobby project and comes with no support. You can use the [contact page](https://dtvlinux.com/contact); the maintainer will respond on a best-efforts basis only. Anyone who uses this role does so at their own risk. See the [GPL no-warranty terms](https://www.gnu.org/licenses/gpl-3.0.txt).

## Requirements

- ansible-core 2.17 or later
- The ``ansible.posix`` and ``community.general`` collections
- Privilege escalation (``become: true``)

## Example

```yaml
- name: Harden Ubuntu 24.04 hosts
  hosts: all
  become: true
  tasks:
    - name: Apply CIS Ubuntu 24.04
      ansible.builtin.include_role:
        name: dtvlinux.cis_hardening.cis_ubuntu_2404
      vars:
        cis_level: 2
        cis_report_dir: reports
        cis_disable_usb_storage: false
```

## General settings

These come from the ``cis_common`` role defaults.

| Variable | Default | Description |
|---|---|---|
| `cis_level` | `1` | 1 or 2. Level 2 includes level 1. |
| `cis_profile` | `auto` | `auto`, `server` or `workstation`. `auto` picks workstation when ubuntu-desktop, gdm3 or ubuntu-session is installed. |
| `cis_audit_only` | `false` | Report only, nothing is changed. `--check` does the same. |
| `cis_continue_on_error` | `true` | Carry on with the other rules when one fails. |
| `cis_fail_on_error` | `true` | Fail at the end of an enforce run when a rule failed. |
| `cis_allow_connection_lockout` | `false` | Apply rules that would lock out the account Ansible connects as. See the lockout check below. |
| `cis_audit_fail_on_noncompliance` | `false` | Fail at the end of an audit run when a rule is not compliant. |
| `cis_skip_rules_in_use` | `false` | Skip a kernel module rule when the module is in use. When false the rule is applied and the report shows a warning. The fat module is always skipped when a fat filesystem is used for an EFI system partition (/boot/efi, /efi or /boot/firmware), including a vfat fstab entry that is not mounted. |
| `cis_report_dir` | `""` | Directory on the controller for `cis_report_<host>.json` and `.csv`. Empty means no files. A relative path is resolved against `playbook_dir`, the directory of the playbook being run, not the directory you run `ansible-playbook` from. An absolute path is used as it is. |
| `cis_report_formats` | `[json, csv]` | Report file formats. |

## Settings to decide before running

Some rules depend on site policy that the role cannot guess. Each of these settings has a default, and the table says what happens if you keep it. Rules marked manual in the report stay manual until the setting is given a value; they do not change the host.

| Setting | CIS ID | Default | If you keep the default |
|---|---|---|---|
| `cis_banner_text` | 1.6.1, 1.6.2, 1.6.3 | generic warning | The generic warning is written to /etc/motd, /etc/issue and /etc/issue.net. Replace it with your organisation's wording. |
| `cis_pam_motd_text`, `cis_pam_motd_file` | 1.6.4 | same warning as `cis_banner_text`, `/etc/cis_pam_motd` | The text is written to the file and pam_motd is pointed at it. |
| `cis_gdm_banner_text` | 1.7.1 | generic warning | The same generic warning is shown on the GDM login screen. |
| `cis_grub_password_hash` | 1.4.1 | `""` | GRUB is not changed and 1.4.1 is manual. Make a hash with `grub-mkpasswd-pbkdf2` to apply it. |
| `cis_ntp_daemon`, `cis_ntp_pools`, `cis_ntp_servers` | 2.3.2.1, 2.3.3.1 | `systemd-timesyncd`, Ubuntu pools, time.google.com | These public time sources are used. Set your own if the host must use internal NTP servers. |
| `cis_ufw_allow_in` | 4.1.3 | `[]` | Once ufw is enabled with a default deny, only the SSH ports are allowed in. Add every other port the host serves. |
| `cis_ufw_allow_out` | 4.1.4 | DNS, DHCP, HTTP, NTP, HTTPS | Used only with 4.1.4 (level 2). Any other outgoing traffic is blocked. |
| `cis_sshd_allow_users`, `cis_sshd_allow_groups` | 5.1.4 | `[]` | No AllowUsers or AllowGroups line is written and 5.1.4 is manual. When set, include the account Ansible connects as, or the run stops before any change. |
| `cis_sshd_listen_addresses` | 5.1.24 | `[]` | sshd keeps listening on every address and 5.1.24 is manual. |
| `cis_sudo_passwordless_exempt_users`, `cis_sudo_passwordless_exempt_groups` | 5.2.4, 5.2.5 | `[]` | Every NOPASSWD tag (5.2.4, level 2) and !authenticate setting (5.2.5, level 1) in sudoers is removed, for the account Ansible connects as too. If that account would lose passwordless sudo the run stops before any change. Accounts without a usable password, such as key-only accounts with a locked password, can no longer use sudo afterwards, and the report warns about each. List the users or groups that keep theirs, such as the Ansible account and any key-only admin accounts. |
| `cis_su_group` | 5.2.7 | `sugroup` | An empty group with this name is created, so only root can use su. |
| `cis_pwquality_minclass` | 5.3.3.2.3 | `4` | Passwords need all four character classes. 5.3.3.2.3 is manual in the benchmark, so the report asks you to confirm the value. |
| `cis_pass_min_days` | 5.4.1.2 | `1` | PASS_MIN_DAYS is 1. 5.4.1.2 is reported as manual so you confirm the value. |
| `cis_password_aging_existing_users` | 5.4.1.1, 5.4.1.2, 5.4.1.3, 5.4.1.5 | `false` | Aging applies to new users only. The report lists existing users that are not compliant. |
| `cis_journald_rotation` | 6.1.1.1.5 | `{}` | journald rotation is not changed. The report shows the current values and 6.1.1.1.5 is manual. Set `SystemMaxUse`, `SystemKeepFree`, `RuntimeMaxUse`, `RuntimeKeepFree` or `MaxFileSec` to have them written to the journald drop-in. |
| `cis_rsyslog_remote_host` | 6.1.2.5, 6.1.2.9 | `""` | Logs are not forwarded and both rules are manual. |
| `cis_rsyslog_ca_file` | 6.1.2.10 | `/etc/ssl/certs/ca-certificates.crt` | The system CA bundle is used. 6.1.2.10 is manual so you confirm it is the right CA for the log host. |
| `cis_auditd_disk_full_action`, `cis_auditd_disk_error_action`, `cis_auditd_space_left_action`, `cis_auditd_admin_space_left_action` | 6.2.2.3, 6.2.2.4 | `single`, `syslog`, `email`, `single` | The host goes to single-user mode when the audit disk is full or very low. See the auditd note under Things to know. |

The role never changes these rules, which only report: 1.2.1.1 (APT sources without Signed-By), 1.2.2.1 (pending updates), 2.1.4 (listening services), 3.1.1 (IPv6 status), 6.1.1.1.4 (journal file access), 6.1.2.4 (rsyslog rules), 6.1.2.7 (logrotate), 6.2.3.30 (loaded audit rules) and 7.1.13 (setuid and setgid files). Their report detail lists what was found so it can be reviewed without logging in to the host.

## Role settings

| Variable | Default | Description |
|---|---|---|
| `cis_banner_text` | warning text | Text for /etc/motd, /etc/issue and /etc/issue.net. |
| `cis_gdm_banner_text` | warning text | Text for the GDM login screen. |
| `cis_sshd_banner_file` | `/etc/issue.net` | Banner file for the SSH `Banner` option. |
| `cis_pam_motd_text` | `cis_banner_text` | Text shown by pam_motd (1.6.4). Must not contain `\v`, `\r`, `\m`, `\s` or the OS name. |
| `cis_pam_motd_file` | `/etc/cis_pam_motd` | File pam_motd is pointed at (1.6.4). |
| `cis_grub_password_user` | `root` | GRUB superuser. |
| `cis_grub_password_hash` | `""` | Hash from `grub-mkpasswd-pbkdf2`. While empty, `cis_set_grub_password` is reported as manual and GRUB is not changed. |
| `cis_grub_unrestricted_boot` | `true` | Default boot entries start without the password. |
| `cis_ptrace_scope` | `1` | kernel.yama.ptrace_scope value. |
| `cis_sshd_ciphers` | weak ones removed | Ciphers value for sshd. A leading - removes them from the defaults. |
| `cis_sshd_kex_algorithms` | weak ones removed | KexAlgorithms value for sshd. |
| `cis_sshd_macs` | weak ones removed | MACs value for sshd. |
| `cis_sshd_client_alive_interval` | `15` | ClientAliveInterval, above 0. |
| `cis_sshd_client_alive_count_max` | `3` | ClientAliveCountMax, above 0. |
| `cis_sshd_login_grace_time` | `60` | LoginGraceTime in seconds, 60 or less. |
| `cis_sshd_log_level` | `VERBOSE` | LogLevel, VERBOSE or INFO. |
| `cis_sshd_max_auth_tries` | `4` | MaxAuthTries, 4 or less. |
| `cis_sshd_max_startups` | `10:30:60` | MaxStartups, 10:30:60 or stricter. |
| `cis_sshd_max_sessions` | `10` | MaxSessions, 10 or less. |
| `cis_sshd_allow_users` | `[]` | Users for AllowUsers (5.1.4). Empty with no groups means manual. |
| `cis_sshd_allow_groups` | `[]` | Groups for AllowGroups (5.1.4). |
| `cis_sshd_listen_addresses` | `[]` | Addresses for ListenAddress (5.1.24). Empty means manual. |
| `cis_sudo_logfile` | `/var/log/sudo.log` | sudo log file (5.2.3). |
| `cis_sudo_timestamp_timeout` | `15` | sudo timestamp_timeout in minutes, 15 or less (5.2.6). |
| `cis_sudo_passwordless_exempt_users` | `[]` | Users who keep their NOPASSWD tags and !authenticate settings when 5.2.4 and 5.2.5 are on. A line is kept only when every user it names is listed. Entries for ALL, a netgroup, a non-Unix group and a global Defaults line cannot be exempted. List key-only accounts here too, or they lose sudo once their tag is removed. |
| `cis_sudo_passwordless_exempt_groups` | `[]` | Groups, without the `%`, that keep theirs. Use it for a group the connecting account is in. |
| `cis_su_group` | `sugroup` | Empty group allowed to use su (5.2.7). |
| `cis_faillock_deny` | `5` | faillock deny, 5 or less (5.3.3.1.1). |
| `cis_faillock_unlock_time` | `900` | faillock unlock_time, 0 or 900 and more (5.3.3.1.2). |
| `cis_faillock_root_unlock_time` | `60` | faillock root_unlock_time, 60 or more (5.3.3.1.3). |
| `cis_pwquality_difok` | `2` | pwquality difok (5.3.3.2.1). |
| `cis_pwquality_minlen` | `14` | pwquality minlen (5.3.3.2.2). |
| `cis_pwquality_minclass` | `4` | pwquality minclass (5.3.3.2.3). |
| `cis_pwquality_maxrepeat` | `3` | pwquality maxrepeat (5.3.3.2.4). |
| `cis_pwquality_maxsequence` | `3` | pwquality maxsequence (5.3.3.2.5). |
| `cis_pwhistory_remember` | `24` | pam_pwhistory remember (5.3.3.3.1). |
| `cis_pass_max_days` | `365` | PASS_MAX_DAYS (5.4.1.1). |
| `cis_pass_min_days` | `1` | PASS_MIN_DAYS (5.4.1.2). |
| `cis_pass_warn_age` | `7` | PASS_WARN_AGE (5.4.1.3). |
| `cis_encrypt_method` | `YESCRYPT` | ENCRYPT_METHOD, YESCRYPT or SHA512 (5.4.1.4). |
| `cis_inactive_days` | `45` | Password inactivity days (5.4.1.5). |
| `cis_password_aging_existing_users` | `false` | Apply the aging values to existing users with chage. A user whose password is older than the maximum days plus the inactive days gets `chage -d 0` (a password change at next login) instead of being locked. The connecting account, root, and `cis_password_aging_exclude_users` are left unchanged. |
| `cis_password_aging_exclude_users` | `[]` | Extra accounts left out of every 5.4.1 chage change, on top of the connecting account and root. They are reported as a warning, not a failure. |
| `cis_shell_timeout` | `900` | TMOUT in seconds (5.4.3.2). |
| `cis_default_umask` | `027` | Default umask (5.4.3.3). |
| `cis_journald_rotation` | `{}` | journald rotation values (6.1.1.1.5): `SystemMaxUse`, `SystemKeepFree`, `RuntimeMaxUse`, `RuntimeKeepFree` and `MaxFileSec`, for example `{SystemMaxUse: 1G, MaxFileSec: 1month}`. While empty 6.1.1.1.5 is manual and rotation is not changed. |
| `cis_rsyslog_remote_host` | `""` | Remote log host for rsyslog (6.1.2.5). While empty 6.1.2.5 is manual. |
| `cis_rsyslog_remote_port` | `514` | Port of the remote log host. With 6.1.2.9 on, use the TLS port, usually 6514. |
| `cis_rsyslog_ca_file` | `/etc/ssl/certs/ca-certificates.crt` | CA file for forwarding over TLS (6.1.2.10). |
| `cis_audit_backlog_limit` | `8192` | audit_backlog_limit kernel parameter (6.2.1.4). |
| `cis_auditd_max_log_file` | `8` | max_log_file in MB (6.2.2.1). |
| `cis_auditd_disk_full_action` | `single` | disk_full_action (6.2.2.3). Default is `single` (single-user mode); `halt` is also valid. |
| `cis_auditd_disk_error_action` | `syslog` | disk_error_action (6.2.2.3). Default is `syslog`; `single` and `halt` are also valid. |
| `cis_auditd_space_left_action` | `email` | space_left_action (6.2.2.4). Default is `email`, which needs a working MTA or it only logs; `exec`, `single` and `halt` are also valid. |
| `cis_auditd_admin_space_left_action` | `single` | admin_space_left_action (6.2.2.4). Default is `single` (single-user mode); `halt` is also valid. |
| `cis_aide_init` | `true` | Build the AIDE database when there is none (6.3.1). |
| `cis_ufw_allow_ssh` | `true` | Allow the SSH ports from `sshd -T` in ufw before it is enabled. |
| `cis_ufw_allow_in` | `[]` | Extra incoming ufw rules: `port`, `proto`, `from_ip`, `comment`. |
| `cis_ufw_allow_out` | DNS, DHCP, HTTP, NTP, HTTPS | Outgoing ufw rules, used only when `cis_set_ufw_default_outgoing` is on. |
| `cis_ufw_default_incoming` | `deny` | `deny` or `reject`. |
| `cis_ufw_default_outgoing` | `deny` | `deny` or `reject`. |
| `cis_ntp_daemon` | `systemd-timesyncd` | `systemd-timesyncd` or `chrony`. The other one is removed. |
| `cis_ntp_pools` | Ubuntu pools | Time pools, each with `name` and `options`. |
| `cis_ntp_servers` | time.google.com | Time servers, each with `name` and `options`. |

## Rule toggles

Every rule has a toggle. Leave it unset to follow `cis_level` and `cis_profile`, or set it to `true` or `false`. The Server and Workstation columns show the CIS level, `-` means the rule is not part of that profile.

Rules that are not in v2.0.0 were removed. Every rule has a v2.0.0 ID. 1.5.10 is listed in the v2.0.0 appendix without a body page, which appears to be an oversight, so its level follows v1.0.0 rule 1.5.3 (Level 1 Server and Workstation). 1.2.1.3, 1.2.1.4, 1.2.1.5, 1.2.1.7, 1.2.1.8 and 1.2.1.9 are Level 1 Server and Level 2 Workstation. v2.0.0 lists Level 1 - Server and Level 2 - Server for these, which looks like a typo for a Workstation level; Workstation Level 2 is the role's choice.

| Toggle | CIS ID (v2.0.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_disable_cramfs` | 1.1.1.1 | Ensure cramfs kernel module is not available | 1 | 1 |
| `cis_disable_freevxfs` | 1.1.1.2 | Ensure freevxfs kernel module is not available | 1 | 1 |
| `cis_disable_hfs` | 1.1.1.3 | Ensure hfs kernel module is not available | 1 | 1 |
| `cis_disable_hfsplus` | 1.1.1.4 | Ensure hfsplus kernel module is not available | 1 | 1 |
| `cis_disable_jffs2` | 1.1.1.5 | Ensure jffs2 kernel module is not available | 1 | 1 |
| `cis_disable_overlay` | 1.1.1.6 | Ensure overlay kernel module is not available | 2 | 2 |
| `cis_disable_squashfs` | 1.1.1.7 | Ensure squashfs kernel module is not available | 2 | 2 |
| `cis_disable_udf` | 1.1.1.8 | Ensure udf kernel module is not available | 2 | 2 |
| `cis_disable_firewire_core` | 1.1.1.9 | Ensure firewire-core kernel module is not available | 1 | 2 |
| `cis_disable_usb_storage` | 1.1.1.10 | Ensure usb-storage kernel module is not available | 1 | 2 |
| `cis_disable_afs` | 1.1.1.11 | Ensure unused filesystems kernel modules are not available | 1 | 1 |
| `cis_disable_ceph` | 1.1.1.11 | Ensure unused filesystems kernel modules are not available | 1 | 1 |
| `cis_disable_exfat` | 1.1.1.11 | Ensure unused filesystems kernel modules are not available | 1 | 1 |
| `cis_disable_ext4` | 1.1.1.11 | Ensure unused filesystems kernel modules are not available | 1 | 1 |
| `cis_disable_fat` | 1.1.1.11 | Ensure unused filesystems kernel modules are not available | 1 | 1 |
| `cis_disable_fscache` | 1.1.1.11 | Ensure unused filesystems kernel modules are not available | 1 | 1 |
| `cis_disable_fuse` | 1.1.1.11 | Ensure unused filesystems kernel modules are not available | 1 | 1 |
| `cis_disable_gfs2` | 1.1.1.11 | Ensure unused filesystems kernel modules are not available | 1 | 1 |
| `cis_disable_nfs` | 1.1.1.11 | Ensure unused filesystems kernel modules are not available | 1 | 1 |
| `cis_disable_nfsd` | 1.1.1.11 | Ensure unused filesystems kernel modules are not available | 1 | 1 |
| `cis_disable_smbfs_common` | 1.1.1.11 | Ensure unused filesystems kernel modules are not available | 1 | 1 |
| `cis_check_tmp_partition` | 1.1.2.1.1 | Ensure /tmp is tmpfs or a separate partition | 1 | 1 |
| `cis_set_tmp_nodev` | 1.1.2.1.2 | Ensure nodev option set on /tmp partition | 1 | 1 |
| `cis_set_tmp_nosuid` | 1.1.2.1.3 | Ensure nosuid option set on /tmp partition | 1 | 1 |
| `cis_set_tmp_noexec` | 1.1.2.1.4 | Ensure noexec option set on /tmp partition | 1 | 1 |
| `cis_check_dev_shm_partition` | 1.1.2.2.1 | Ensure /dev/shm is tmpfs or a separate partition | 1 | 1 |
| `cis_set_dev_shm_nodev` | 1.1.2.2.2 | Ensure nodev option set on /dev/shm partition | 1 | 1 |
| `cis_set_dev_shm_nosuid` | 1.1.2.2.3 | Ensure nosuid option set on /dev/shm partition | 1 | 1 |
| `cis_set_dev_shm_noexec` | 1.1.2.2.4 | Ensure noexec option set on /dev/shm partition | 1 | 1 |
| `cis_check_home_partition` | 1.1.2.3.1 | Ensure separate partition exists for /home | 2 | 2 |
| `cis_set_home_nodev` | 1.1.2.3.2 | Ensure nodev option set on /home partition | 1 | 1 |
| `cis_set_home_nosuid` | 1.1.2.3.3 | Ensure nosuid option set on /home partition | 1 | 1 |
| `cis_check_var_partition` | 1.1.2.4.1 | Ensure separate partition exists for /var | 2 | 2 |
| `cis_set_var_nodev` | 1.1.2.4.2 | Ensure nodev option set on /var partition | 1 | 1 |
| `cis_set_var_nosuid` | 1.1.2.4.3 | Ensure nosuid option set on /var partition | 1 | 1 |
| `cis_check_var_tmp_partition` | 1.1.2.5.1 | Ensure separate partition exists for /var/tmp | 2 | 2 |
| `cis_set_var_tmp_nodev` | 1.1.2.5.2 | Ensure nodev option set on /var/tmp partition | 1 | 1 |
| `cis_set_var_tmp_nosuid` | 1.1.2.5.3 | Ensure nosuid option set on /var/tmp partition | 1 | 1 |
| `cis_set_var_tmp_noexec` | 1.1.2.5.4 | Ensure noexec option set on /var/tmp partition | 1 | 1 |
| `cis_check_var_log_partition` | 1.1.2.6.1 | Ensure separate partition exists for /var/log | 2 | 2 |
| `cis_set_var_log_nodev` | 1.1.2.6.2 | Ensure nodev option set on /var/log partition | 1 | 1 |
| `cis_set_var_log_nosuid` | 1.1.2.6.3 | Ensure nosuid option set on /var/log partition | 1 | 1 |
| `cis_set_var_log_noexec` | 1.1.2.6.4 | Ensure noexec option set on /var/log partition | 1 | 1 |
| `cis_check_var_log_audit_partition` | 1.1.2.7.1 | Ensure separate partition exists for /var/log/audit | 2 | 2 |
| `cis_set_var_log_audit_nodev` | 1.1.2.7.2 | Ensure nodev option set on /var/log/audit partition | 1 | 1 |
| `cis_set_var_log_audit_nosuid` | 1.1.2.7.3 | Ensure nosuid option set on /var/log/audit partition | 1 | 1 |
| `cis_set_var_log_audit_noexec` | 1.1.2.7.4 | Ensure noexec option set on /var/log/audit partition | 1 | 1 |
| `cis_check_apt_signed_by` | 1.2.1.1 | Ensure the source.list and .source files use the Signed-By option | 1 | 1 |
| `cis_disable_apt_weak_dependencies` | 1.2.1.2 | Ensure weak dependencies are configured | 2 | 2 |
| `cis_set_apt_key_permissions` | 1.2.1.3 | Ensure access to gpg key files are configured | 1 | 2 |
| `cis_set_apt_trusted_gpg_dir_permissions` | 1.2.1.4 | Ensure access to /etc/apt/trusted.gpg.d directory is configured | 1 | 2 |
| `cis_set_apt_auth_conf_dir_permissions` | 1.2.1.5 | Ensure access to /etc/apt/auth.conf.d directory is configured | 1 | 2 |
| `cis_set_apt_auth_conf_permissions` | 1.2.1.6 | Ensure access to files in the /etc/apt/auth.conf.d/ directory is configured | 1 | 1 |
| `cis_set_keyrings_dir_permissions` | 1.2.1.7 | Ensure access to /usr/share/keyrings directory is configured | 1 | 2 |
| `cis_set_apt_sources_dir_permissions` | 1.2.1.8 | Ensure access to /etc/apt/sources.list.d directory is configured | 1 | 2 |
| `cis_set_apt_sources_permissions` | 1.2.1.9 | Ensure access to files in /etc/apt/sources.list.d are configured | 1 | 2 |
| `cis_check_package_updates` | 1.2.2.1 | Ensure updates, patches, and additional security software are installed | 1 | 1 |
| `cis_install_apparmor` | 1.3.1.1 | Ensure apparmor packages are installed | 1 | 1 |
| `cis_enable_apparmor_bootloader` | 1.3.1.2 | Ensure AppArmor is enabled | 1 | 1 |
| `cis_enforce_apparmor_profiles` | 1.3.1.3 | Ensure all AppArmor Profiles are enforcing | 2 | 2 |
| `cis_restrict_unprivileged_unconfined` | 1.3.1.4 | Ensure apparmor_restrict_unprivileged_unconfined is enabled | 1 | 1 |
| `cis_set_grub_password` | 1.4.1 | Ensure bootloader password is set | 1 | 1 |
| `cis_set_grub_cfg_permissions` | 1.4.2 | Ensure access to bootloader config is configured | 1 | 1 |
| `cis_set_protected_hardlinks` | 1.5.1 | Ensure fs.protected_hardlinks is configured | 1 | 1 |
| `cis_set_protected_symlinks` | 1.5.2 | Ensure fs.protected_symlinks is configured | 2 | 2 |
| `cis_restrict_ptrace` | 1.5.3 | Ensure kernel.yama.ptrace_scope is configured | 1 | 1 |
| `cis_set_suid_dumpable` | 1.5.4 | Ensure fs.suid_dumpable is configured | 1 | 1 |
| `cis_set_dmesg_restrict` | 1.5.5 | Ensure kernel.dmesg_restrict is configured | 1 | 1 |
| `cis_remove_prelink` | 1.5.6 | Ensure prelink is not installed | 1 | 1 |
| `cis_disable_apport` | 1.5.7 | Ensure Automatic Error Reporting is configured | 1 | 1 |
| `cis_set_kptr_restrict` | 1.5.8 | Ensure kernel.kptr_restrict is configured | 1 | 1 |
| `cis_enable_aslr` | 1.5.9 | Ensure kernel.randomize_va_space is configured | 1 | 1 |
| `cis_set_core_hard_limit` | 1.5.10 | Ensure core file size is configured | 1 | 1 |
| `cis_set_coredump_process_size_max` | 1.5.11 | Ensure systemd-coredump ProcessSizeMax is configured | 1 | 1 |
| `cis_set_coredump_storage` | 1.5.12 | Ensure systemd-coredump Storage is configured | 1 | 1 |
| `cis_configure_motd` | 1.6.1 | Ensure /etc/motd is configured | 1 | 1 |
| `cis_configure_issue` | 1.6.2 | Ensure /etc/issue is configured | 1 | 1 |
| `cis_configure_issue_net` | 1.6.3 | Ensure /etc/issue.net is configured | 1 | 1 |
| `cis_check_pam_motd` | 1.6.4 | Ensure pam_motd is configured | 1 | 1 |
| `cis_configure_sshd_banner` | 1.6.5 | Ensure sshd warning Banner is configured | 1 | 1 |
| `cis_set_motd_permissions` | 1.6.6 | Ensure access to /etc/motd is configured | 1 | 1 |
| `cis_set_issue_permissions` | 1.6.7 | Ensure access to /etc/issue is configured | 1 | 1 |
| `cis_set_issue_net_permissions` | 1.6.8 | Ensure access to /etc/issue.net is configured | 1 | 1 |
| `cis_set_pam_motd_permissions` | 1.6.9 | Ensure access to pam_motd file is configured | 1 | 1 |
| `cis_set_sshd_banner_permissions` | 1.6.10 | Ensure access to sshd warning banner is configured | 1 | 1 |
| `cis_configure_gdm_banner` | 1.7.1 | Ensure GDM login banner is configured | 1 | 1 |
| `cis_disable_gdm_user_list` | 1.7.2 | Ensure GDM disable-user-list is configured | 1 | 1 |
| `cis_configure_gdm_screen_lock` | 1.7.3 | Ensure GDM screen lock is configured | 1 | 1 |
| `cis_lock_gdm_screen_lock` | 1.7.3 | Ensure GDM screen lock is configured | 1 | 1 |
| `cis_disable_gdm_automount` | 1.7.4 | Ensure GDM automount is configured | 1 | 2 |
| `cis_lock_gdm_automount` | 1.7.4 | Ensure GDM automount is configured | 1 | 2 |
| `cis_enable_gdm_autorun_never` | 1.7.5 | Ensure GDM autorun-never is configured | 1 | 1 |
| `cis_lock_gdm_autorun_never` | 1.7.5 | Ensure GDM autorun-never is configured | 1 | 1 |
| `cis_disable_xdmcp` | 1.7.6 | Ensure XDMCP is not enabled | 1 | 1 |
| `cis_disable_xwayland` | 1.7.7 | Ensure Xwayland is configured | 2 | 2 |
| `cis_disable_autofs` | 2.1.1 | Ensure autofs services are not in use | 1 | 2 |
| `cis_configure_mta_local_only` | 2.1.2 | Ensure mail transfer agents are configured for local-only mode | 1 | 1 |
| `cis_disable_avahi` | 2.1.3 | Ensure avahi daemon services are not in use | 1 | 2 |
| `cis_check_listening_services` | 2.1.4 | Ensure only approved services are listening on a network interface | 1 | 1 |
| `cis_disable_dhcp_server` | 2.1.5 | Ensure dhcp server services are not in use | 1 | 1 |
| `cis_disable_web_server` | 2.1.6 | Ensure web server services are not in use | 1 | 1 |
| `cis_disable_dns_server` | 2.1.7 | Ensure dns server services are not in use | 1 | 1 |
| `cis_disable_ftp_server` | 2.1.8 | Ensure ftp server services are not in use | 1 | 1 |
| `cis_disable_dnsmasq` | 2.1.9 | Ensure dnsmasq services are not in use | 1 | 1 |
| `cis_disable_ldap_server` | 2.1.10 | Ensure ldap server services are not in use | 1 | 1 |
| `cis_disable_mail_access_server` | 2.1.11 | Ensure message access server services are not in use | 1 | 1 |
| `cis_disable_nfs_server` | 2.1.12 | Ensure network file system services are not in use | 1 | 1 |
| `cis_disable_nis_server` | 2.1.13 | Ensure nis server services are not in use | 1 | 1 |
| `cis_disable_print_server` | 2.1.14 | Ensure print server services are not in use | 1 | 2 |
| `cis_disable_rpcbind` | 2.1.15 | Ensure rpcbind services are not in use | 1 | 1 |
| `cis_disable_rsync` | 2.1.16 | Ensure rsync services are not in use | 1 | 1 |
| `cis_disable_samba` | 2.1.17 | Ensure samba file server services are not in use | 1 | 1 |
| `cis_disable_snmp` | 2.1.18 | Ensure snmp services are not in use | 1 | 1 |
| `cis_disable_telnet_server` | 2.1.19 | Ensure telnet server services are not in use | 1 | 1 |
| `cis_disable_tftp_server` | 2.1.20 | Ensure tftp server services are not in use | 1 | 1 |
| `cis_disable_web_proxy` | 2.1.21 | Ensure web proxy server services are not in use | 1 | 1 |
| `cis_disable_xinetd` | 2.1.22 | Ensure xinetd services are not in use | 1 | 1 |
| `cis_remove_xserver` | 2.1.23 | Ensure X window server services are not in use | 2 | - |
| `cis_remove_nis_client` | 2.2.1 | Ensure nis client is not installed | 1 | 1 |
| `cis_remove_rsh_client` | 2.2.2 | Ensure rsh client is not installed | 1 | 1 |
| `cis_remove_talk_client` | 2.2.3 | Ensure talk client is not installed | 1 | 1 |
| `cis_remove_telnet_client` | 2.2.4 | Ensure telnet client is not installed | 1 | 1 |
| `cis_remove_ldap_client` | 2.2.5 | Ensure ldap client is not installed | 1 | 1 |
| `cis_remove_ftp_client` | 2.2.6 | Ensure ftp client is not installed | 1 | 1 |
| `cis_use_single_time_daemon` | 2.3.1.1 | Ensure a single time synchronization daemon is in use | 1 | 1 |
| `cis_configure_timesyncd` | 2.3.2.1 | Ensure systemd-timesyncd configured with authorized timeserver | 1 | 1 |
| `cis_enable_timesyncd` | 2.3.2.2 | Ensure systemd-timesyncd is enabled and running | 1 | 1 |
| `cis_configure_chrony` | 2.3.3.1 | Ensure chrony is configured | 1 | 1 |
| `cis_run_chrony_as_chrony_user` | 2.3.3.2 | Ensure chrony is running as user _chrony | 1 | 1 |
| `cis_enable_chrony` | 2.3.3.3 | Ensure chrony is enabled and running | 1 | 1 |
| `cis_enable_cron` | 2.4.1.1 | Ensure cron daemon is enabled and active | 1 | 1 |
| `cis_set_crontab_permissions` | 2.4.1.2 | Ensure access to /etc/crontab is configured | 1 | 1 |
| `cis_set_cron_hourly_permissions` | 2.4.1.3 | Ensure access to /etc/cron.hourly is configured | 1 | 1 |
| `cis_set_cron_daily_permissions` | 2.4.1.4 | Ensure access to /etc/cron.daily is configured | 1 | 1 |
| `cis_set_cron_weekly_permissions` | 2.4.1.5 | Ensure access to /etc/cron.weekly is configured | 1 | 1 |
| `cis_set_cron_monthly_permissions` | 2.4.1.6 | Ensure access to /etc/cron.monthly is configured | 1 | 1 |
| `cis_set_cron_yearly_permissions` | 2.4.1.7 | Ensure access to /etc/cron.yearly is configured | 1 | 1 |
| `cis_set_cron_d_permissions` | 2.4.1.8 | Ensure access to /etc/cron.d is configured | 1 | 1 |
| `cis_restrict_crontab` | 2.4.1.9 | Ensure access to crontab is configured | 1 | 1 |
| `cis_restrict_at` | 2.4.2.1 | Ensure access to at is configured | 1 | 1 |
| `cis_check_ipv6_status` | 3.1.1 | Ensure IPv6 status is identified | 1 | 1 |
| `cis_disable_wireless` | 3.1.2 | Ensure wireless interfaces are not available | 1 | - |
| `cis_disable_bluetooth` | 3.1.3 | Ensure bluetooth services are not in use | 1 | 2 |
| `cis_disable_atm` | 3.2.1 | Ensure atm kernel module is not available | 1 | 1 |
| `cis_disable_can` | 3.2.2 | Ensure can kernel module is not available | 1 | 1 |
| `cis_disable_dccp` | 3.2.3 | Ensure dccp kernel module is not available | 1 | 1 |
| `cis_disable_rds` | 3.2.4 | Ensure rds kernel module is not available | 1 | 1 |
| `cis_disable_sctp` | 3.2.5 | Ensure sctp kernel module is not available | 1 | 1 |
| `cis_disable_tipc` | 3.2.6 | Ensure tipc kernel module is not available | 1 | 1 |
| `cis_disable_ip_forward` | 3.3.1.1 | Ensure net.ipv4.ip_forward is configured | 2 | 1 |
| `cis_disable_ipv4_all_forwarding` | 3.3.1.2 | Ensure net.ipv4.conf.all.forwarding is configured | 1 | 1 |
| `cis_disable_ipv4_default_forwarding` | 3.3.1.3 | Ensure net.ipv4.conf.default.forwarding is configured | 1 | 1 |
| `cis_disable_ipv4_all_send_redirects` | 3.3.1.4 | Ensure net.ipv4.conf.all.send_redirects is configured | 1 | 1 |
| `cis_disable_ipv4_default_send_redirects` | 3.3.1.5 | Ensure net.ipv4.conf.default.send_redirects is configured | 1 | 1 |
| `cis_ignore_bogus_icmp_responses` | 3.3.1.6 | Ensure net.ipv4.icmp_ignore_bogus_error_responses is configured | 1 | 1 |
| `cis_ignore_icmp_broadcasts` | 3.3.1.7 | Ensure net.ipv4.icmp_echo_ignore_broadcasts is configured | 1 | 1 |
| `cis_disable_ipv4_all_accept_redirects` | 3.3.1.8 | Ensure net.ipv4.conf.all.accept_redirects is configured | 1 | 1 |
| `cis_disable_ipv4_default_accept_redirects` | 3.3.1.9 | Ensure net.ipv4.conf.default.accept_redirects is configured | 1 | 1 |
| `cis_disable_ipv4_all_secure_redirects` | 3.3.1.10 | Ensure net.ipv4.conf.all.secure_redirects is configured | 1 | 1 |
| `cis_disable_ipv4_default_secure_redirects` | 3.3.1.11 | Ensure net.ipv4.conf.default.secure_redirects is configured | 1 | 1 |
| `cis_enable_ipv4_all_rp_filter` | 3.3.1.12 | Ensure net.ipv4.conf.all.rp_filter is configured | 1 | 1 |
| `cis_enable_ipv4_default_rp_filter` | 3.3.1.13 | Ensure net.ipv4.conf.default.rp_filter is configured | 1 | 1 |
| `cis_disable_ipv4_all_source_route` | 3.3.1.14 | Ensure net.ipv4.conf.all.accept_source_route is configured | 1 | 1 |
| `cis_disable_ipv4_default_source_route` | 3.3.1.15 | Ensure net.ipv4.conf.default.accept_source_route is configured | 1 | 1 |
| `cis_enable_ipv4_all_log_martians` | 3.3.1.16 | Ensure net.ipv4.conf.all.log_martians is configured | 1 | 1 |
| `cis_enable_ipv4_default_log_martians` | 3.3.1.17 | Ensure net.ipv4.conf.default.log_martians is configured | 1 | 1 |
| `cis_enable_tcp_syncookies` | 3.3.1.18 | Ensure net.ipv4.tcp_syncookies is configured | 1 | 1 |
| `cis_disable_ipv6_all_forwarding` | 3.3.2.1 | Ensure net.ipv6.conf.all.forwarding is configured | 1 | 1 |
| `cis_disable_ipv6_default_forwarding` | 3.3.2.2 | Ensure net.ipv6.conf.default.forwarding is configured | 1 | 1 |
| `cis_disable_ipv6_all_accept_redirects` | 3.3.2.3 | Ensure net.ipv6.conf.all.accept_redirects is configured | 1 | 1 |
| `cis_disable_ipv6_default_accept_redirects` | 3.3.2.4 | Ensure net.ipv6.conf.default.accept_redirects is configured | 1 | 1 |
| `cis_disable_ipv6_all_source_route` | 3.3.2.5 | Ensure net.ipv6.conf.all.accept_source_route is configured | 1 | 1 |
| `cis_disable_ipv6_default_source_route` | 3.3.2.6 | Ensure net.ipv6.conf.default.accept_source_route is configured | 1 | 1 |
| `cis_disable_ipv6_all_accept_ra` | 3.3.2.7 | Ensure net.ipv6.conf.all.accept_ra is configured | 1 | 1 |
| `cis_disable_ipv6_default_accept_ra` | 3.3.2.8 | Ensure net.ipv6.conf.default.accept_ra is configured | 1 | 1 |
| `cis_install_ufw` | 4.1.1 | Ensure ufw is installed | 1 | 1 |
| `cis_enable_ufw` | 4.1.2 | Ensure ufw service is configured | 1 | 1 |
| `cis_set_ufw_default_incoming` | 4.1.3 | Ensure ufw incoming default is configured | 1 | 1 |
| `cis_set_ufw_default_outgoing` | 4.1.4 | Ensure ufw outgoing default is configured | 2 | 2 |
| `cis_set_ufw_default_routed` | 4.1.5 | Ensure ufw routed default is configured | 1 | 1 |
| `cis_set_sshd_config_permissions` | 5.1.1 | Ensure access to /etc/ssh/sshd_config is configured | 1 | 1 |
| `cis_set_ssh_private_key_permissions` | 5.1.2 | Ensure access to SSH private host key files is configured | 1 | 1 |
| `cis_set_ssh_public_key_permissions` | 5.1.3 | Ensure access to SSH public host key files is configured | 1 | 1 |
| `cis_configure_sshd_access` | 5.1.4 | Ensure sshd access is configured | 1 | 1 |
| `cis_set_sshd_banner` | 5.1.5 | Ensure sshd Banner is configured | 1 | 1 |
| `cis_set_sshd_ciphers` | 5.1.6 | Ensure sshd Ciphers are configured | 1 | 1 |
| `cis_set_sshd_client_alive` | 5.1.7 | Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured | 1 | 1 |
| `cis_set_sshd_disable_forwarding` | 5.1.8 | Ensure sshd DisableForwarding is enabled | 2 | 1 |
| `cis_disable_sshd_gssapi` | 5.1.9 | Ensure sshd GSSAPIAuthentication is disabled | 2 | 1 |
| `cis_disable_sshd_hostbased_auth` | 5.1.10 | Ensure sshd HostbasedAuthentication is disabled | 1 | 1 |
| `cis_set_sshd_ignore_rhosts` | 5.1.11 | Ensure sshd IgnoreRhosts is enabled | 1 | 1 |
| `cis_set_sshd_kex_algorithms` | 5.1.12 | Ensure sshd KexAlgorithms is configured | 1 | 1 |
| `cis_set_sshd_login_grace_time` | 5.1.13 | Ensure sshd LoginGraceTime is configured | 1 | 1 |
| `cis_set_sshd_log_level` | 5.1.14 | Ensure sshd LogLevel is configured | 1 | 1 |
| `cis_set_sshd_macs` | 5.1.15 | Ensure sshd MACs are configured | 1 | 1 |
| `cis_set_sshd_max_auth_tries` | 5.1.16 | Ensure sshd MaxAuthTries is configured | 1 | 1 |
| `cis_set_sshd_max_startups` | 5.1.17 | Ensure sshd MaxStartups is configured | 1 | 1 |
| `cis_set_sshd_max_sessions` | 5.1.18 | Ensure sshd MaxSessions is configured | 1 | 1 |
| `cis_disable_sshd_empty_passwords` | 5.1.19 | Ensure sshd PermitEmptyPasswords is disabled | 1 | 1 |
| `cis_disable_sshd_root_login` | 5.1.20 | Ensure sshd PermitRootLogin is disabled | 1 | 1 |
| `cis_disable_sshd_user_environment` | 5.1.21 | Ensure sshd PermitUserEnvironment is disabled | 1 | 1 |
| `cis_enable_sshd_use_pam` | 5.1.22 | Ensure sshd UsePAM is enabled | 1 | 1 |
| `cis_check_sshd_pq_kex` | 5.1.23 | Ensure sshd post-quantum cryptography key exchange algorithms are configured | 1 | 1 |
| `cis_set_sshd_listen_address` | 5.1.24 | Ensure sshd ListenAddress is configured | 2 | 2 |
| `cis_install_sudo` | 5.2.1 | Ensure sudo is installed | 1 | 1 |
| `cis_set_sudo_use_pty` | 5.2.2 | Ensure sudo commands use pty | 1 | 1 |
| `cis_set_sudo_logfile` | 5.2.3 | Ensure sudo log file exists | 1 | 1 |
| `cis_check_sudo_nopasswd` | 5.2.4 | Ensure users must provide password for escalation | 2 | 2 |
| `cis_check_sudo_authenticate` | 5.2.5 | Ensure re-authentication for privilege escalation is not disabled globally | 1 | 1 |
| `cis_set_sudo_timestamp_timeout` | 5.2.6 | Ensure sudo timestamp_timeout is configured | 1 | 1 |
| `cis_restrict_su` | 5.2.7 | Ensure access to the su command is restricted | 1 | 1 |
| `cis_install_pam_runtime` | 5.3.1.1 | Ensure latest version of pam is installed | 1 | 1 |
| `cis_install_pam_modules` | 5.3.1.2 | Ensure latest version of libpam-modules is installed | 1 | 1 |
| `cis_install_pam_pwquality` | 5.3.1.3 | Ensure latest version of libpam-pwquality is installed | 1 | 1 |
| `cis_install_cracklib_runtime` | 5.3.1.4 | Ensure latest version of cracklib-runtime is installed | 1 | 1 |
| `cis_enable_pam_unix` | 5.3.2.1 | Ensure pam_unix module is enabled | 1 | 1 |
| `cis_enable_pam_faillock` | 5.3.2.2 | Ensure pam_faillock module is enabled | 1 | 1 |
| `cis_enable_pam_pwquality` | 5.3.2.3 | Ensure pam_pwquality module is enabled | 1 | 1 |
| `cis_enable_pam_pwhistory` | 5.3.2.4 | Ensure pam_pwhistory module is enabled | 1 | 1 |
| `cis_set_faillock_deny` | 5.3.3.1.1 | Ensure password failed attempts lockout is configured | 1 | 1 |
| `cis_set_faillock_unlock_time` | 5.3.3.1.2 | Ensure password unlock time is configured | 1 | 1 |
| `cis_set_faillock_root` | 5.3.3.1.3 | Ensure password failed attempts lockout includes root account | 2 | 2 |
| `cis_set_pwquality_difok` | 5.3.3.2.1 | Ensure password number of changed characters is configured | 1 | 1 |
| `cis_set_pwquality_minlen` | 5.3.3.2.2 | Ensure password length is configured | 1 | 1 |
| `cis_set_pwquality_complexity` | 5.3.3.2.3 | Ensure password complexity is configured | 1 | 1 |
| `cis_set_pwquality_maxrepeat` | 5.3.3.2.4 | Ensure password same consecutive characters is configured | 1 | 1 |
| `cis_set_pwquality_maxsequence` | 5.3.3.2.5 | Ensure password maximum sequential characters is configured | 1 | 1 |
| `cis_enable_pwquality_dictcheck` | 5.3.3.2.6 | Ensure password dictionary check is enabled | 1 | 1 |
| `cis_enable_pwquality_enforcing` | 5.3.3.2.7 | Ensure password quality checking is enforced | 1 | 1 |
| `cis_set_pwquality_root` | 5.3.3.2.8 | Ensure password quality is enforced for the root user | 1 | 1 |
| `cis_set_pwhistory_remember` | 5.3.3.3.1 | Ensure password history remember is configured | 1 | 1 |
| `cis_set_pwhistory_root` | 5.3.3.3.2 | Ensure password history is enforced for the root user | 1 | 1 |
| `cis_set_pwhistory_use_authtok` | 5.3.3.3.3 | Ensure pam_pwhistory includes use_authtok | 1 | 1 |
| `cis_remove_pam_unix_nullok` | 5.3.3.4.1 | Ensure pam_unix does not include nullok | 1 | 1 |
| `cis_remove_pam_unix_remember` | 5.3.3.4.2 | Ensure pam_unix does not include remember | 1 | 1 |
| `cis_set_pam_unix_hashing` | 5.3.3.4.3 | Ensure pam_unix includes a strong password hashing algorithm | 1 | 1 |
| `cis_set_pam_unix_use_authtok` | 5.3.3.4.4 | Ensure pam_unix includes use_authtok | 1 | 1 |
| `cis_set_pass_max_days` | 5.4.1.1 | Ensure password expiration is configured | 1 | 1 |
| `cis_set_pass_min_days` | 5.4.1.2 | Ensure minimum password days is configured | 2 | 2 |
| `cis_set_pass_warn_age` | 5.4.1.3 | Ensure password expiration warning days is configured | 1 | 1 |
| `cis_set_encrypt_method` | 5.4.1.4 | Ensure strong password hashing algorithm is configured | 1 | 1 |
| `cis_set_inactive_lock` | 5.4.1.5 | Ensure inactive password lock is configured | 1 | 1 |
| `cis_check_password_change_dates` | 5.4.1.6 | Ensure all users last password change date is in the past | 1 | 1 |
| `cis_check_uid_0` | 5.4.2.1 | Ensure root is the only UID 0 account | 1 | 1 |
| `cis_check_root_gid_0` | 5.4.2.2 | Ensure root is the only GID 0 account | 1 | 1 |
| `cis_check_group_gid_0` | 5.4.2.3 | Ensure group root is the only GID 0 group | 1 | 1 |
| `cis_check_root_access` | 5.4.2.4 | Ensure root account access is controlled | 1 | 1 |
| `cis_set_root_path` | 5.4.2.5 | Ensure root path integrity | 1 | 1 |
| `cis_set_root_umask` | 5.4.2.6 | Ensure root user umask is configured | 1 | 1 |
| `cis_set_system_account_shells` | 5.4.2.7 | Ensure system accounts do not have a valid login shell | 1 | 1 |
| `cis_lock_nologin_accounts` | 5.4.2.8 | Ensure accounts without a valid login shell are locked | 1 | 1 |
| `cis_remove_nologin_from_shells` | 5.4.3.1 | Ensure nologin is not listed in /etc/shells | 2 | 2 |
| `cis_set_shell_timeout` | 5.4.3.2 | Ensure default user shell timeout is configured | 1 | 1 |
| `cis_set_default_umask` | 5.4.3.3 | Ensure default user umask is configured | 1 | 1 |
| `cis_enable_journald` | 6.1.1.1.1 | Ensure journald service is active | 1 | 1 |
| `cis_disable_journal_remote` | 6.1.1.1.2 | Ensure systemd-journal-remote service is not in use | 1 | 1 |
| `cis_set_journald_forward_to_syslog` | 6.1.1.1.3 | Ensure journald is configured to send logs to rsyslog | 1 | 1 |
| `cis_check_journald_file_access` | 6.1.1.1.4 | Ensure journald log file access is configured | 1 | 1 |
| `cis_check_journald_rotation` | 6.1.1.1.5 | Ensure journald log file rotation is configured | 1 | 1 |
| `cis_set_journald_storage` | 6.1.1.1.6 | Ensure journald Storage is configured | 1 | 1 |
| `cis_set_journald_compress` | 6.1.1.1.7 | Ensure journald Compress is configured | 1 | 1 |
| `cis_install_rsyslog` | 6.1.2.1 | Ensure rsyslog is installed | 1 | 1 |
| `cis_enable_rsyslog` | 6.1.2.2 | Ensure rsyslog service is enabled and active | 1 | 1 |
| `cis_set_rsyslog_file_create_mode` | 6.1.2.3 | Ensure rsyslog log file creation mode is configured | 1 | 1 |
| `cis_check_rsyslog_logging` | 6.1.2.4 | Ensure rsyslog logging is configured | 1 | 1 |
| `cis_set_rsyslog_remote_host` | 6.1.2.5 | Ensure rsyslog is configured to send logs to a remote log host | 1 | 1 |
| `cis_disable_rsyslog_receive` | 6.1.2.6 | Ensure rsyslog is not configured to receive logs from a remote client | 1 | 1 |
| `cis_check_logrotate` | 6.1.2.7 | Ensure logrotate is configured | 1 | 1 |
| `cis_install_rsyslog_gnutls` | 6.1.2.8 | Ensure rsyslog-gnutls is installed | 2 | 2 |
| `cis_set_rsyslog_forward_gtls` | 6.1.2.9 | Ensure rsyslog forwarding uses gtls | 2 | 2 |
| `cis_set_rsyslog_ca_file` | 6.1.2.10 | Ensure rsyslog CA certificates are configured | 2 | 2 |
| `cis_set_logfile_access` | 6.1.3.1 | Ensure access to all logfiles has been configured | 1 | 1 |
| `cis_install_auditd` | 6.2.1.1 | Ensure auditd packages are installed | 2 | 2 |
| `cis_enable_auditd` | 6.2.1.2 | Ensure auditd service is enabled and active | 2 | 2 |
| `cis_enable_audit_at_boot` | 6.2.1.3 | Ensure auditing for processes that start prior to auditd is enabled | 2 | 2 |
| `cis_set_audit_backlog_limit` | 6.2.1.4 | Ensure audit_backlog_limit is configured | 2 | 2 |
| `cis_set_auditd_max_log_file` | 6.2.2.1 | Ensure audit log storage size is configured | 2 | 2 |
| `cis_set_auditd_keep_logs` | 6.2.2.2 | Ensure audit logs are not automatically deleted | 2 | 2 |
| `cis_set_auditd_disk_full_action` | 6.2.2.3 | Ensure system is disabled when audit logs are full | 2 | 2 |
| `cis_set_auditd_space_left_action` | 6.2.2.4 | Ensure system warns when audit logs are low on space | 2 | 2 |
| `cis_audit_sudoers` | 6.2.3.1 | Ensure changes to system administration scope (sudoers) is collected | 2 | 2 |
| `cis_audit_user_emulation` | 6.2.3.2 | Ensure actions as another user are always logged | 2 | 2 |
| `cis_audit_sudo_log` | 6.2.3.3 | Ensure events that modify the sudo log file are collected | 2 | 2 |
| `cis_audit_time_change` | 6.2.3.4 | Ensure events that modify date and time information are collected | 2 | 2 |
| `cis_audit_hostname` | 6.2.3.5 | Ensure events that modify sethostname and setdomainname are collected | 2 | 2 |
| `cis_audit_issue` | 6.2.3.6 | Ensure events that modify /etc/issue and /etc/issue.net are collected | 2 | 2 |
| `cis_audit_hosts` | 6.2.3.7 | Ensure events that modify /etc/hosts and /etc/hostname are collected | 2 | 2 |
| `cis_audit_network` | 6.2.3.8 | Ensure events that modify /etc/network and /etc/networks are collected | 2 | 2 |
| `cis_audit_netplan` | 6.2.3.9 | Ensure events that modify /etc/netplan are collected | 2 | 2 |
| `cis_audit_privileged` | 6.2.3.10 | Ensure use of privileged commands are collected | 2 | 2 |
| `cis_audit_group` | 6.2.3.11 | Ensure events that modify /etc/group information are collected | 2 | 2 |
| `cis_audit_passwd` | 6.2.3.12 | Ensure events that modify /etc/passwd information are collected | 2 | 2 |
| `cis_audit_shadow` | 6.2.3.13 | Ensure events that modify /etc/shadow and /etc/gshadow are collected | 2 | 2 |
| `cis_audit_opasswd` | 6.2.3.14 | Ensure events that modify /etc/security/opasswd are collected | 2 | 2 |
| `cis_audit_nsswitch` | 6.2.3.15 | Ensure events that modify /etc/nsswitch.conf file are collected | 2 | 2 |
| `cis_audit_pam` | 6.2.3.16 | Ensure events that modify /etc/pam.conf and /etc/pam.d/ information are collected | 2 | 2 |
| `cis_audit_access` | 6.2.3.17 | Ensure unsuccessful file access attempts are collected | 2 | 2 |
| `cis_audit_perm_mod` | 6.2.3.18 | Ensure discretionary access control permission modification events are collected | 2 | 2 |
| `cis_audit_mounts` | 6.2.3.19 | Ensure successful file system mounts are collected | 2 | 2 |
| `cis_audit_session` | 6.2.3.20 | Ensure session initiation information is collected | 2 | 2 |
| `cis_audit_logins` | 6.2.3.21 | Ensure login and logout events are collected | 2 | 2 |
| `cis_audit_delete` | 6.2.3.22 | Ensure file deletion events by users are collected | 2 | 2 |
| `cis_audit_mac_policy` | 6.2.3.23 | Ensure events that modify the system's Mandatory Access Controls are collected | 2 | 2 |
| `cis_audit_chcon` | 6.2.3.24 | Ensure successful and unsuccessful attempts to use the chcon command are collected | 2 | 2 |
| `cis_audit_setfacl` | 6.2.3.25 | Ensure successful and unsuccessful attempts to use the setfacl command are collected | 2 | 2 |
| `cis_audit_chacl` | 6.2.3.26 | Ensure successful and unsuccessful attempts to use the chacl command are collected | 2 | 2 |
| `cis_audit_usermod` | 6.2.3.27 | Ensure successful and unsuccessful attempts to use the usermod command are collected | 2 | 2 |
| `cis_audit_kernel_modules` | 6.2.3.28 | Ensure kernel module loading unloading and modification is collected | 2 | 2 |
| `cis_set_audit_immutable` | 6.2.3.29 | Ensure the audit configuration is immutable | 2 | 2 |
| `cis_check_audit_rules_loaded` | 6.2.3.30 | Ensure the running and on disk configuration is the same | 2 | 2 |
| `cis_set_audit_log_dir_mode` | 6.2.4.1 | Ensure the audit log file directory mode is configured | 2 | 2 |
| `cis_set_audit_log_mode` | 6.2.4.2 | Ensure audit log files mode is configured | 2 | 2 |
| `cis_set_audit_log_owner` | 6.2.4.3 | Ensure audit log files owner is configured | 2 | 2 |
| `cis_set_audit_log_group` | 6.2.4.4 | Ensure audit log files group owner is configured | 2 | 2 |
| `cis_set_audit_conf_mode` | 6.2.4.5 | Ensure audit configuration files mode is configured | 2 | 2 |
| `cis_set_audit_conf_owner` | 6.2.4.6 | Ensure audit configuration files owner is configured | 2 | 2 |
| `cis_set_audit_conf_group` | 6.2.4.7 | Ensure audit configuration files group owner is configured | 2 | 2 |
| `cis_set_audit_tools_mode` | 6.2.4.8 | Ensure audit tools mode is configured | 2 | 2 |
| `cis_set_audit_tools_owner` | 6.2.4.9 | Ensure audit tools owner is configured | 2 | 2 |
| `cis_set_audit_tools_group` | 6.2.4.10 | Ensure audit tools group owner is configured | 2 | 2 |
| `cis_install_aide` | 6.3.1 | Ensure AIDE is installed | 1 | 1 |
| `cis_enable_aide_check` | 6.3.2 | Ensure filesystem integrity is regularly checked | 1 | 1 |
| `cis_set_aide_audit_tools` | 6.3.3 | Ensure cryptographic mechanisms are used to protect the integrity of audit tools | 2 | 2 |
| `cis_set_passwd_permissions` | 7.1.1 | Ensure access to /etc/passwd is configured | 1 | 1 |
| `cis_set_passwd_backup_permissions` | 7.1.2 | Ensure access to /etc/passwd- is configured | 1 | 1 |
| `cis_set_group_permissions` | 7.1.3 | Ensure access to /etc/group is configured | 1 | 1 |
| `cis_set_group_backup_permissions` | 7.1.4 | Ensure access to /etc/group- is configured | 1 | 1 |
| `cis_set_shadow_permissions` | 7.1.5 | Ensure access to /etc/shadow is configured | 1 | 1 |
| `cis_set_shadow_backup_permissions` | 7.1.6 | Ensure access to /etc/shadow- is configured | 1 | 1 |
| `cis_set_gshadow_permissions` | 7.1.7 | Ensure access to /etc/gshadow is configured | 1 | 1 |
| `cis_set_gshadow_backup_permissions` | 7.1.8 | Ensure access to /etc/gshadow- is configured | 1 | 1 |
| `cis_set_shells_permissions` | 7.1.9 | Ensure access to /etc/shells is configured | 1 | 1 |
| `cis_set_opasswd_permissions` | 7.1.10 | Ensure access to /etc/security/opasswd is configured | 1 | 1 |
| `cis_secure_world_writable` | 7.1.11 | Ensure world writable files and directories are secured | 1 | 1 |
| `cis_check_unowned_files` | 7.1.12 | Ensure no files or directories without an owner and a group exist | 1 | 1 |
| `cis_check_suid_sgid_files` | 7.1.13 | Ensure SUID and SGID files are reviewed | 1 | 1 |
| `cis_check_shadowed_passwords` | 7.2.1 | Ensure accounts in /etc/passwd use shadowed passwords | 1 | 1 |
| `cis_check_empty_passwords` | 7.2.2 | Ensure /etc/shadow password fields are not empty | 1 | 1 |
| `cis_check_passwd_groups` | 7.2.3 | Ensure all groups in /etc/passwd exist in /etc/group | 1 | 1 |
| `cis_check_shadow_group` | 7.2.4 | Ensure shadow group is empty | 1 | 1 |
| `cis_check_duplicate_uids` | 7.2.5 | Ensure no duplicate UIDs exist | 1 | 1 |
| `cis_check_duplicate_gids` | 7.2.6 | Ensure no duplicate GIDs exist | 1 | 1 |
| `cis_check_duplicate_user_names` | 7.2.7 | Ensure no duplicate user names exist | 1 | 1 |
| `cis_check_duplicate_group_names` | 7.2.8 | Ensure no duplicate group names exist | 1 | 1 |
| `cis_set_home_directories` | 7.2.9 | Ensure local interactive user home directories are configured | 1 | 1 |
| `cis_set_dot_files` | 7.2.10 | Ensure local interactive user dot files access is configured | 1 | 1 |

## Report

At the end of the run the role shows the counts and every rule that failed, changed or needs a manual check, plus warnings. The full report is in the `cis_report` fact, and in the files when `cis_report_dir` is set. Each rule has one status:

- passed: already compliant
- changed: fixed in this run
- failed: a task failed, or in audit mode the host is not compliant
- manual: needs a person to check, the detail says what to review and, where a setting would apply the change, names it
- skipped: turned off, not in this level or profile, or not used on this host

The `type` field is the CIS assessment type from the benchmark, `automated` or `manual`. It does not depend on the result. The `status` field is the result of this run. An automated rule can still have the status manual when a site value is needed before the role will change the host, for example 1.4.1 while `cis_grub_password_hash` is empty.

A failed rule does not stop the other rules. With `cis_fail_on_error` the play fails at the end.

## Audit mode

Set `cis_audit_only: true` or run with `--check`. Remediation tasks run in check mode and handlers do nothing, so nothing on the host is changed. The report shows what is not compliant. The pending-updates list may be stale, because the APT cache is not refreshed in audit mode.

## Things to know

- The role does not create partitions. A path that is not a separate partition is reported as manual, and its mount option rules are skipped.
- Blocking a kernel module that is in use, for example ext4 on /, can stop the host booting. The report warns about this. Turn the rule off, or set `cis_skip_rules_in_use: true`. The fat module is always skipped when a fat filesystem is used for an EFI system partition (/boot/efi, /efi or /boot/firmware), including a vfat fstab entry that is not mounted.
- Hosts that are not Ubuntu 24.04 fail at the start.
- `cis_restrict_crontab` (2.4.1.9) and `cis_restrict_at` (2.4.2.1) create /etc/cron.allow and /etc/at.allow. After that only root and the users listed in those files can use crontab and at. Add the users first.
- `cis_configure_sshd_banner` (1.6.5) writes /etc/ssh/sshd_config.d/00-cis_hardening.conf. sshd is reloaded only when `sshd -t` passes.
- `cis_disable_apt_weak_dependencies` (1.2.1.2) stops APT installing recommended and suggested packages.
- `cis_check_apt_signed_by` (1.2.1.1) checks each deb and deb-src line in /etc/apt/sources.list and the .list files, and each enabled deb822 stanza in the .sources files, in /etc/apt/sources.list.d. Entries without Signed-By are listed with their file (the first 20, then a count) and the rule is manual. When every entry has Signed-By the detail gives the number of entries and files checked.
- `cis_check_pam_motd` (1.6.4) writes `cis_pam_motd_text` to `cis_pam_motd_file` (default /etc/cis_pam_motd) and points the pam_motd `motd=` lines at that file. The default text is the same warning as `cis_banner_text` and has no OS or version details. A value that itself contains `\v`, `\r`, `\m`, `\s` or the OS name is rejected and the rule fails.
- The SSH rules (5.1) write /etc/ssh/sshd_config.d/00-cis_hardening.conf and reload sshd only when `sshd -t` passes. `cis_disable_sshd_root_login` stops root logging in over SSH, `cis_set_sshd_max_auth_tries` can lock out users with many keys in their agent, and `cis_configure_sshd_access` only lets the listed users and groups in, so add your own first. See the lockout check below. If `sshd -t` rejects the drop-in after a change, the old file is put back and the 5.1 rules are reported as failed. Weak ciphers, MACs and key exchange algorithms (5.1.6, 5.1.12, 5.1.15) are removed with `-` lists in the sshd drop-in, not with crypto-policies, which Ubuntu does not use for OpenSSH. The result is checked with `sshd -T` as in the benchmark audit.
- `cis_restrict_su` (5.2.7) adds pam_wheel to /etc/pam.d/su with an empty group, so only root can use su. That breaks `become_method: su` for the account Ansible connects as. The lockout check does not cover this. Use sudo instead.
- `cis_check_sudo_nopasswd` (5.2.4, level 2) removes NOPASSWD tags and `cis_check_sudo_authenticate` (5.2.5) removes `!authenticate` from Defaults lines. They read /etc/sudoers, every file in /etc/sudoers.d (including files sudo itself would skip because of a dot in the name) and the files these include. A line such as `alice ALL=(ALL) NOPASSWD: ALL` becomes `alice ALL=(ALL) ALL`; a Defaults line with nothing else left is deleted. Removing only the tag, rather than the whole line as the benchmark remediation says, is a deliberate deviation: the CIS audit still passes and it is less disruptive, because a user with a password keeps sudo and is asked for it. A user without a usable password (empty, `!` or `*`, as on key-only accounts) can no longer use sudo, and the rule warning names each such user, so give them a password or exempt them. Quoted text, such as a command argument, is never changed, and a user given by uid (`#1001`) is matched by its name. Netgroup (`+name`) and non-Unix group (`%:name`) entries cannot be exempted and count as possibly including the account Ansible connects as. Each changed file is checked with `visudo -cf` before it replaces the original, and the whole configuration is checked afterwards; if a file cannot be replaced or that check fails, every file already changed is put back. Users and groups in `cis_sudo_passwordless_exempt_users` and `cis_sudo_passwordless_exempt_groups` keep their lines (a line naming several users is kept only when all of them are exempt). A line that mentions NOPASSWD or !authenticate without it being a tag, such as an alias name or a trailing comment, is not changed and makes the rule manual. The rule detail lists what was removed, what was kept as exempt and any such line, each with its file and line number. These rules run last in the role, after the handlers, because Ansible's become needs passwordless sudo: without an exemption for the account Ansible connects as, the lockout check stops the run before any change.
- The PAM rules (5.3) add pam-auth-update profiles for faillock and pwhistory in /usr/share/pam-configs, remove nullok and remember from the unix profile, and run `pam-auth-update`. If /etc/pam.d/common-* were edited by hand, pam-auth-update leaves them and the rules are reported as failed. faillock locks an account for 15 minutes after 5 failed passwords, root included when `cis_set_faillock_root` (level 2) is on. Keep a console or SSH key login open while testing.
- Password aging (5.4.1) is set in /etc/login.defs for new users. Existing users are only changed when `cis_password_aging_existing_users` is true (default false). A user whose last password change is older than `cis_pass_max_days` plus `cis_inactive_days` would be locked at once, so that user gets `chage -d 0` first, which forces a password change at next login, and then the normal values. Other users just get the normal values. The account Ansible connects as, root, and any names in `cis_password_aging_exclude_users` are left unchanged, because a forced password change would break non-interactive SSH or sudo. They are listed as a warning, not a failure, so `cis_fail_on_error` does not trip on the exclusion alone. The 5.4.1.x rows fail only when other users still need a change. With the option off, the report lists the users to fix.
- `cis_set_system_account_shells` (5.4.2.7) sets nologin on system accounts and `cis_lock_nologin_accounts` (5.4.2.8) locks the password of accounts without a login shell. Check service accounts that need a shell first. See the lockout check below.
- `cis_set_root_path` (5.4.2.5) removes missing directories, empty entries and "." from PATH in /etc/environment and ENV_SUPATH and ENV_PATH in /etc/login.defs, and adds /etc/profile.d/zz-cis_hardening-root-path.sh to drop them at root login when a package script adds one, for example /snap/bin before any snap is installed. The PATH directories are made root owned and not group or other writable. The PATH in /etc/environment applies to every user, not only root, and ENV_PATH in /etc/login.defs is the PATH for users other than root, so both lose any directory that does not exist. A value that would end up empty is not written. A PATH line in /root/.profile or /root/.bashrc is not changed, it is reported.
- `cis_set_shell_timeout` (5.4.3.2) makes TMOUT read-only, so users cannot turn the idle logout off.
- Logging (6.1) uses rsyslog, with journald forwarding to it. For journald only, turn off `cis_set_journald_forward_to_syslog` and the 6.1.2 rsyslog rules. `cis_set_journald_storage` keeps the journal on disk, so check /var/log has room.
- `cis_set_logfile_access` (6.1.3.1) removes extra permissions from files in /var/log and changes the owner or group to root where it is not one the benchmark allows. A service that writes its own log as another user may need its logging set up again.
- auditd (6.2) is level 2. `cis_enable_audit_at_boot` and `cis_set_audit_backlog_limit` change the kernel command line, which needs a reboot; the report says so. The four auditd actions (6.2.2.3, 6.2.2.4) default to the least disruptive values CIS accepts: `cis_auditd_disk_full_action` is `single` (single-user mode when the audit disk is full; `halt` is also valid and shuts the host down); `cis_auditd_disk_error_action` is `syslog` (up to 5 warnings to syslog when the audit log disk reports an error; `single` and `halt` are also valid); `cis_auditd_space_left_action` is `email` (mail to root and syslog when space is getting low; this needs a working MTA or it only logs, and 2.1.2 keeps mail local only; `exec`, `single` and `halt` are also valid); and `cis_auditd_admin_space_left_action` is `single` (single-user mode when space is very low; `halt` is also valid). Give /var/log/audit its own space before leaving `single` or choosing `halt`. The report warns when `disk_full_action` or `admin_space_left_action` is `single` and /var/log/audit is not a separate mount. You can set another of those values, or turn the rules off. `cis_set_auditd_keep_logs` (6.2.2.2) never removes old audit logs, so with `single` or `halt` a full /var/log/audit takes the host to single-user mode or shuts it down.
- `cis_set_audit_immutable` (6.2.3.29) adds `-e 2`. After that the audit rules cannot change until the next boot, so later rule changes are reported as needing a reboot. Turn it on last.
- `cis_audit_privileged` (6.2.3.10) writes a rule for every setuid and setgid program found on local file systems not mounted nosuid or noexec. Run the role again after installing software that adds one.
- `cis_check_audit_rules_loaded` (6.2.3.30) is manual. The report shows the `augenrules --check` result.
- `cis_install_aide` (6.3.1) builds the AIDE database with `aideinit` when there is none. This reads the whole file system and can take several minutes. Set `cis_aide_init: false` to build it yourself.
- `cis_secure_world_writable` (7.1.11) removes write for others from world writable files and adds the sticky bit to world writable directories on local file systems. The report shows the first 20 paths. The full list is written to /var/log/cis_hardening_world_writable_<time>.log on the host, so a change can be undone. Paths under */docker/* and */lxd/* are skipped, as well as the ones other tools own such as containerd and snap. An application that relies on a shared writable file stops working until it is set up another way.
- `cis_check_unowned_files` (7.1.12) only lists files without an owner or group, and `cis_check_suid_sgid_files` (7.1.13) lists setuid and setgid files as manual. Both walk every local file system, so they take a while on big disks.
- `cis_check_empty_passwords` (7.2.2) locks accounts with an empty password, and `cis_check_shadow_group` (7.2.4) removes all members from the shadow group. The other 7.2 checks only report.
- `cis_set_home_directories` (7.2.9) and `cis_set_dot_files` (7.2.10) fix the owner, group and mode of the home directories and dot files of users who can log in. .forward and .rhost files are listed to remove by hand.
- The ufw rules (4.1) can lock you out. The SSH ports from `sshd -T` are allowed before ufw is enabled (`cis_ufw_allow_ssh`), but anything else the host serves needs a rule in `cis_ufw_allow_in` first. `cis_set_ufw_default_outgoing` (level 2) blocks all outgoing traffic except `cis_ufw_allow_out`, so check that list covers DNS, DHCP, NTP, package mirrors and anything else the host talks to. The default list has no port 853 (DNS over TLS) and no SMTP (25, 465, 587), so add them if the host needs them. If firewalld, nftables.service, iptables-persistent or netfilter-persistent is found, the report shows a warning, because ufw does not manage those rules and they can conflict. Test on a host with console access first.
- Network rules (3.3) can break hosts that route traffic. `cis_disable_ip_forward` and the forwarding rules stop routers, VPN gateways and container hosts (Docker, Kubernetes) passing traffic. The `accept_ra` rules (3.3.2.7, 3.3.2.8) stop IPv6 router advertisements, so a host that gets its IPv6 address or route that way loses it. Turn these off where needed.
- If /etc/ufw/sysctl.conf sets one of the 3.3 parameters to a different value, the line is changed to the CIS value, because ufw loads that file after /etc/sysctl.d.
- `cis_disable_wireless` (3.1.2) blocks the driver modules of wireless interfaces found on the host. A loaded driver is unloaded only when nothing uses it, otherwise it is blocked from the next boot. `cis_disable_bluetooth` (3.1.3) stops and masks bluetooth.service.
- IPv6 rules (3.3.2) pass with a note when IPv6 is disabled in the kernel. `cis_check_ipv6_status` (3.1.1) is always manual.
- `cis_disable_xwayland` (1.7.7, level 2) turns off Wayland in GDM with `WaylandEnable=false` in /etc/gdm3/custom.conf, the Ubuntu path (the benchmark text says /etc/gdm/custom.conf). Desktops then use Xorg.
- The 1.5.10 level follows CIS Ubuntu 24.04 v1.0.0 rule 1.5.3 (Level 1 Server and Workstation). v2.0.0 lists 1.5.10 in its appendix without a body page, which appears to be an oversight.
- Lockout check. Before any change the role works out whether a rule that is on would lock out the account Ansible connects as: `cis_set_system_account_shells` (5.4.2.7) if that account has a UID below UID_MIN and a shell, `cis_disable_sshd_root_login` (5.1.20) when Ansible connects as root, `cis_configure_sshd_access` (5.1.4) when `cis_sshd_allow_users` or `cis_sshd_allow_groups` does not cover it (its groups are checked too), and `cis_check_sudo_nopasswd` (5.2.4) or `cis_check_sudo_authenticate` (5.2.5) when they would remove passwordless sudo from an entry that names the account, its uid, one of its groups or ALL, or a netgroup or non-Unix group that may include it, and it is not exempt in `cis_sudo_passwordless_exempt_users` or `cis_sudo_passwordless_exempt_groups`. The account is the SUDO_USER of a local run under sudo, otherwise the user the connection logs in as before become. If any rule would lock it out, the run stops before changing anything and the message names the rules and, for the sudo rules, each entry and whether an exemption can keep it (a Defaults line for all users, ALL, a netgroup or a non-Unix group cannot be exempted). Connect with a non-root sudo account that has a UID of UID_MIN or more, add the account to `cis_sshd_allow_users` or `cis_sshd_allow_groups`, or exempt it for the sudo rules. Set `cis_allow_connection_lockout: true` (in group or host vars) to apply every rule as configured; the report then shows a warning for each. Audit runs never stop and always show the warning.

## Migration from 0.12.x

All variables were renamed in 0.13.0. Old names are ignored and listed in a warning.

| Old variable | New variable |
|---|---|
| `cis_ubuntu_2404_level` | `cis_level` |
| `cis_ubuntu_2404_profile` | `cis_profile` |
| `cis_ubuntu_2404_cli_banner_text` | `cis_banner_text` |
| `cis_ubuntu_2404_gui_banner_text` | `cis_gdm_banner_text` |
| `cis_ubuntu_2404_rule_1_3_1_3_mode` | removed, not in v2.0.0 |
| `cis_ubuntu_2404_rule_1_4_1_password_user` | `cis_grub_password_user` |
| `cis_ubuntu_2404_rule_1_4_1_password_hash` | `cis_grub_password_hash` |
| `cis_ubuntu_2404_rule_1_4_1_password_unrestricted_boot` | `cis_grub_unrestricted_boot` |
| `cis_ubuntu_2404_rule_1_5_2_scope` | `cis_ptrace_scope` |
| `cis_ubuntu_2404_ntp_daemon` | `cis_ntp_daemon` |
| `cis_ubuntu_2404_ntp_pools` | `cis_ntp_pools` |
| `cis_ubuntu_2404_ntp_servers` | `cis_ntp_servers` |
| `cis_ubuntu_2404_reboot` | removed |
| `cis_ubuntu_2404_dedicated_disk_*` | removed, the role no longer creates partitions |

Rule toggles:

| Old variable (0.12.x) | New variable |
|---|---|
| `cis_ubuntu_2404_rule_1_1_1_1_enabled` | `cis_disable_cramfs` |
| `cis_ubuntu_2404_rule_1_1_1_2_enabled` | `cis_disable_freevxfs` |
| `cis_ubuntu_2404_rule_1_1_1_3_enabled` | `cis_disable_hfs` |
| `cis_ubuntu_2404_rule_1_1_1_4_enabled` | `cis_disable_hfsplus` |
| `cis_ubuntu_2404_rule_1_1_1_5_enabled` | `cis_disable_jffs2` |
| `cis_ubuntu_2404_rule_1_1_1_6_enabled` | `cis_disable_overlay` |
| `cis_ubuntu_2404_rule_1_1_1_7_enabled` | `cis_disable_squashfs` |
| `cis_ubuntu_2404_rule_1_1_1_8_enabled` | `cis_disable_udf` |
| `cis_ubuntu_2404_rule_1_1_1_9_enabled` | `cis_disable_usb_storage` |
| `cis_ubuntu_2404_rule_1_1_1_10_afs_enabled` | `cis_disable_afs` |
| `cis_ubuntu_2404_rule_1_1_1_10_ceph_enabled` | `cis_disable_ceph` |
| `cis_ubuntu_2404_rule_1_1_1_10_exfat_enabled` | `cis_disable_exfat` |
| `cis_ubuntu_2404_rule_1_1_1_10_ext_enabled` | `cis_disable_ext4` |
| `cis_ubuntu_2404_rule_1_1_1_10_fat_enabled` | `cis_disable_fat` |
| `cis_ubuntu_2404_rule_1_1_1_10_fscache_enabled` | `cis_disable_fscache` |
| `cis_ubuntu_2404_rule_1_1_1_10_fuse_enabled` | `cis_disable_fuse` |
| `cis_ubuntu_2404_rule_1_1_1_10_gfs2_enabled` | `cis_disable_gfs2` |
| `cis_ubuntu_2404_rule_1_1_1_10_nfs_enabled` | `cis_disable_nfs` |
| `cis_ubuntu_2404_rule_1_1_1_10_nfsd_enabled` | `cis_disable_nfsd` |
| `cis_ubuntu_2404_rule_1_1_1_10_smbfs_common_enabled` | `cis_disable_smbfs_common` |
| `cis_ubuntu_2404_rule_1_1_2_1_1_enabled` | `cis_check_tmp_partition` |
| `cis_ubuntu_2404_rule_1_1_2_1_2_enabled` | `cis_set_tmp_nodev` |
| `cis_ubuntu_2404_rule_1_1_2_1_3_enabled` | `cis_set_tmp_nosuid` |
| `cis_ubuntu_2404_rule_1_1_2_1_4_enabled` | `cis_set_tmp_noexec` |
| `cis_ubuntu_2404_rule_1_1_2_2_1_enabled` | `cis_check_dev_shm_partition` |
| `cis_ubuntu_2404_rule_1_1_2_2_2_enabled` | `cis_set_dev_shm_nodev` |
| `cis_ubuntu_2404_rule_1_1_2_2_3_enabled` | `cis_set_dev_shm_nosuid` |
| `cis_ubuntu_2404_rule_1_1_2_2_4_enabled` | `cis_set_dev_shm_noexec` |
| `cis_ubuntu_2404_rule_1_1_2_3_1_enabled` | `cis_check_home_partition` |
| `cis_ubuntu_2404_rule_1_1_2_3_2_enabled` | `cis_set_home_nodev` |
| `cis_ubuntu_2404_rule_1_1_2_3_3_enabled` | `cis_set_home_nosuid` |
| `cis_ubuntu_2404_rule_1_1_2_4_1_enabled` | `cis_check_var_partition` |
| `cis_ubuntu_2404_rule_1_1_2_4_2_enabled` | `cis_set_var_nodev` |
| `cis_ubuntu_2404_rule_1_1_2_4_3_enabled` | `cis_set_var_nosuid` |
| `cis_ubuntu_2404_rule_1_1_2_5_1_enabled` | `cis_check_var_tmp_partition` |
| `cis_ubuntu_2404_rule_1_1_2_5_2_enabled` | `cis_set_var_tmp_nodev` |
| `cis_ubuntu_2404_rule_1_1_2_5_3_enabled` | `cis_set_var_tmp_nosuid` |
| `cis_ubuntu_2404_rule_1_1_2_5_4_enabled` | `cis_set_var_tmp_noexec` |
| `cis_ubuntu_2404_rule_1_1_2_6_1_enabled` | `cis_check_var_log_partition` |
| `cis_ubuntu_2404_rule_1_1_2_6_2_enabled` | `cis_set_var_log_nodev` |
| `cis_ubuntu_2404_rule_1_1_2_6_3_enabled` | `cis_set_var_log_nosuid` |
| `cis_ubuntu_2404_rule_1_1_2_6_4_enabled` | `cis_set_var_log_noexec` |
| `cis_ubuntu_2404_rule_1_1_2_7_1_enabled` | `cis_check_var_log_audit_partition` |
| `cis_ubuntu_2404_rule_1_1_2_7_2_enabled` | `cis_set_var_log_audit_nodev` |
| `cis_ubuntu_2404_rule_1_1_2_7_3_enabled` | `cis_set_var_log_audit_nosuid` |
| `cis_ubuntu_2404_rule_1_1_2_7_4_enabled` | `cis_set_var_log_audit_noexec` |
| `cis_ubuntu_2404_rule_1_2_1_1_enabled` | removed, not in v2.0.0 |
| `cis_ubuntu_2404_rule_1_2_1_2_enabled` | removed, not in v2.0.0 |
| `cis_ubuntu_2404_rule_1_2_2_1_enabled` | `cis_check_package_updates` |
| `cis_ubuntu_2404_rule_1_3_1_1_enabled` | `cis_install_apparmor` |
| `cis_ubuntu_2404_rule_1_3_1_2_enabled` | `cis_enable_apparmor_bootloader` |
| `cis_ubuntu_2404_rule_1_3_1_3_enabled` | removed, not in v2.0.0 |
| `cis_ubuntu_2404_rule_1_3_1_4_enabled` | `cis_enforce_apparmor_profiles` |
| `cis_ubuntu_2404_rule_1_4_1_enabled` | `cis_set_grub_password` |
| `cis_ubuntu_2404_rule_1_4_2_enabled` | `cis_set_grub_cfg_permissions` |
| `cis_ubuntu_2404_rule_1_5_1_enabled` | `cis_enable_aslr` |
| `cis_ubuntu_2404_rule_1_5_2_enabled` | `cis_restrict_ptrace` |
| `cis_ubuntu_2404_rule_1_5_3_enabled` | `cis_set_suid_dumpable`, `cis_set_core_hard_limit`, `cis_set_coredump_process_size_max`, `cis_set_coredump_storage` |
| `cis_ubuntu_2404_rule_1_5_4_enabled` | `cis_remove_prelink` |
| `cis_ubuntu_2404_rule_1_5_5_enabled` | `cis_disable_apport` |
| `cis_ubuntu_2404_rule_1_6_1_enabled` | `cis_configure_motd` |
| `cis_ubuntu_2404_rule_1_6_2_enabled` | `cis_configure_issue` |
| `cis_ubuntu_2404_rule_1_6_3_enabled` | `cis_configure_issue_net` |
| `cis_ubuntu_2404_rule_1_6_4_enabled` | `cis_set_motd_permissions` |
| `cis_ubuntu_2404_rule_1_6_5_enabled` | `cis_set_issue_permissions` |
| `cis_ubuntu_2404_rule_1_6_6_enabled` | `cis_set_issue_net_permissions` |
| `cis_ubuntu_2404_rule_1_7_1_enabled` | removed, not in v2.0.0 |
| `cis_ubuntu_2404_rule_1_7_2_enabled` | `cis_configure_gdm_banner` |
| `cis_ubuntu_2404_rule_1_7_3_enabled` | `cis_disable_gdm_user_list` |
| `cis_ubuntu_2404_rule_1_7_4_enabled` | `cis_configure_gdm_screen_lock` |
| `cis_ubuntu_2404_rule_1_7_5_enabled` | `cis_lock_gdm_screen_lock` |
| `cis_ubuntu_2404_rule_1_7_6_enabled` | `cis_disable_gdm_automount` |
| `cis_ubuntu_2404_rule_1_7_7_enabled` | `cis_lock_gdm_automount` |
| `cis_ubuntu_2404_rule_1_7_8_enabled` | `cis_enable_gdm_autorun_never` |
| `cis_ubuntu_2404_rule_1_7_9_enabled` | `cis_lock_gdm_autorun_never` |
| `cis_ubuntu_2404_rule_1_7_10_enabled` | `cis_disable_xdmcp` |
| `cis_ubuntu_2404_rule_2_1_1_enabled` | `cis_disable_autofs` |
| `cis_ubuntu_2404_rule_2_1_2_enabled` | `cis_disable_avahi` |
| `cis_ubuntu_2404_rule_2_1_3_enabled` | `cis_disable_dhcp_server` |
| `cis_ubuntu_2404_rule_2_1_4_enabled` | `cis_disable_dns_server` |
| `cis_ubuntu_2404_rule_2_1_5_enabled` | `cis_disable_dnsmasq` |
| `cis_ubuntu_2404_rule_2_1_6_enabled` | `cis_disable_ftp_server` |
| `cis_ubuntu_2404_rule_2_1_7_enabled` | `cis_disable_ldap_server` |
| `cis_ubuntu_2404_rule_2_1_8_enabled` | `cis_disable_mail_access_server` |
| `cis_ubuntu_2404_rule_2_1_9_enabled` | `cis_disable_nfs_server` |
| `cis_ubuntu_2404_rule_2_1_10_enabled` | `cis_disable_nis_server` |
| `cis_ubuntu_2404_rule_2_1_11_enabled` | `cis_disable_print_server` |
| `cis_ubuntu_2404_rule_2_1_12_enabled` | `cis_disable_rpcbind` |
| `cis_ubuntu_2404_rule_2_1_13_enabled` | `cis_disable_rsync` |
| `cis_ubuntu_2404_rule_2_1_14_enabled` | `cis_disable_samba` |
| `cis_ubuntu_2404_rule_2_1_15_enabled` | `cis_disable_snmp` |
| `cis_ubuntu_2404_rule_2_1_16_enabled` | `cis_disable_tftp_server` |
| `cis_ubuntu_2404_rule_2_1_17_enabled` | `cis_disable_web_proxy` |
| `cis_ubuntu_2404_rule_2_1_18_enabled` | `cis_disable_web_server` |
| `cis_ubuntu_2404_rule_2_1_19_enabled` | `cis_disable_xinetd` |
| `cis_ubuntu_2404_rule_2_1_20_enabled` | `cis_remove_xserver` |
| `cis_ubuntu_2404_rule_2_1_21_enabled` | `cis_configure_mta_local_only` |
| `cis_ubuntu_2404_rule_2_1_22_enabled` | `cis_check_listening_services` |
| `cis_ubuntu_2404_rule_2_2_1_enabled` | `cis_remove_nis_client` |
| `cis_ubuntu_2404_rule_2_2_2_enabled` | `cis_remove_rsh_client` |
| `cis_ubuntu_2404_rule_2_2_3_enabled` | `cis_remove_talk_client` |
| `cis_ubuntu_2404_rule_2_2_4_enabled` | `cis_remove_telnet_client` |
| `cis_ubuntu_2404_rule_2_2_5_enabled` | `cis_remove_ldap_client` |
| `cis_ubuntu_2404_rule_2_2_6_enabled` | `cis_remove_ftp_client` |
| `cis_ubuntu_2404_rule_2_3_1_1_enabled` | `cis_use_single_time_daemon` |
| `cis_ubuntu_2404_rule_2_3_2_1_enabled` | `cis_configure_timesyncd` |
| `cis_ubuntu_2404_rule_2_3_2_2_enabled` | `cis_enable_timesyncd` |
| `cis_ubuntu_2404_rule_2_3_3_1_enabled` | `cis_configure_chrony` |
| `cis_ubuntu_2404_rule_2_3_3_2_enabled` | `cis_run_chrony_as_chrony_user` |
| `cis_ubuntu_2404_rule_2_3_3_3_enabled` | `cis_enable_chrony` |
