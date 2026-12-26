# cis_el9

This role checks a Rocky Linux 9 host against the CIS Rocky Linux 9 Benchmark v3.0.1. CIS is the Center for Internet Security. A benchmark is its security settings guide for one operating system. Each item in the guide is a rule with an ID such as 5.1.20.

The role has the rule list for the whole benchmark: 352 rules and 367 toggles, because a few rules cover several items. Section 1 (initial setup), section 2 (services), section 3 (network) and section 4 (host based firewall), 189 toggles together, have tasks that check the host and, in apply mode, change it to match. The rules in sections 5 to 7 have no tasks in this version: a rule there that is on is reported as `skipped` with the detail `no result, the task did not run`, and the role does not check or change it.

This is a hobby project. Support is best effort only, through the [contact page](https://dtvlinux.com/contact). You use this role at your own risk. See the [GPL no-warranty terms](https://www.gnu.org/licenses/gpl-3.0.txt).

## Supported distributions

| Distribution | Benchmark | Version |
|---|---|---|
| Rocky Linux 9 | CIS Rocky Linux 9 Benchmark | v3.0.1 |

The role stops at the start on any other system, before it does anything. The message names the system it found.

## Requirements

- A control node: the computer you run Ansible from. It needs ansible-core 2.17 or later.
- One or more managed hosts running Rocky Linux 9.
- An SSH login on each managed host for an account that can use sudo. The play sets `become: true`, which makes Ansible run its tasks as root through sudo.

## Quick start

Install the collection on your control node:

```shell
ansible-galaxy collection install dtvlinux.cis_hardening
```

Create `harden.yml`:

```yaml
- name: Check the hosts against the CIS benchmark
  hosts: all
  become: true
  tasks:
    - name: Run cis_el9
      ansible.builtin.include_role:
        name: dtvlinux.cis_hardening.cis_el9
      vars:
        cis_audit_only: true
        cis_report_dir: reports
```

Run it against your inventory:

```shell
ansible-playbook -i inventory.ini harden.yml
```

## Reading the report

At the end of every run the role prints a summary and one line for each rule that failed, changed or needs a manual check. It prints any warnings after that. Ansible shows the report as a list in the `msg` of the task "Show the CIS report". The first line names the benchmark, the mode (`audit run` or `enforce run`), the level and the profile.

If you set `cis_report_dir`, the full report for every rule is also written to `cis_report_<host>.json` and `cis_report_<host>.csv` in that folder. The same report is kept in the `cis_report` variable on each host.

| Status | Meaning |
|---|---|
| passed | The host already meets the rule. |
| changed | The role changed the host in this run. |
| failed | In audit mode: the host does not meet the rule. In apply mode: the role tried and could not apply the rule. |
| manual | The role cannot decide, or needs a value from you. The detail says which. |
| skipped | The rule is turned off, is not part of your level or profile, or has no task. The detail says which. |

A rule in sections 5 to 7 is reported as `skipped`. The detail says whether the rule is off, and why, or is on but has no task.

The `type` field in the JSON and CSV files is the assessment type the benchmark gives the rule, `automated` or `manual`. The `status` field is the result of this run.

## Audit mode

Audit mode reads the host and reports. It changes nothing. Start it with `cis_audit_only: true`, or run `ansible-playbook` with `--check`. The default is apply mode, which is meant to change the host to match the rules.

With `cis_audit_only: true` and `cis_audit_fail_on_noncompliance: true` the play ends as failed when a rule is reported as `failed`. Only sections 1 to 4 are checked, so a passing audit does not cover sections 5 to 7. Every run shows a warning about this.

Some changes need a reboot to take full effect:

- The crypto policy (1.6): running services keep the old policy until they restart.
- The `/boot/efi` mount options (1.4.2, UEFI only): they apply after a remount.
- The default boot target (2.1.20, level 2 server): the host boots to the text console after a reboot.
- SELinux (1.3.1.4, 1.3.1.5): when SELinux was off at boot, it starts after a reboot, which relabels every file and can take a long time.

## Levels and profiles

Each rule belongs to a level and a profile:

- Level 1 is the baseline. Level 2 adds stricter rules that can reduce functionality, and includes all of Level 1.
- The profile is `server` or `workstation`. A workstation is a host with a desktop. Some rules apply to one profile only, and some have a different level in each profile.

`cis_level` and `cis_profile` choose which rules are on. A rule that is not in your level or profile is reported as skipped, with the reason.

## General settings

Set these in your playbook or inventory.

| Variable | Default | What it does |
|---|---|---|
| `cis_level` | `1` | `1` or `2`. See "Levels and profiles". |
| `cis_profile` | `auto` | `auto`, `server` or `workstation`. `auto` picks `workstation` when the package `gdm`, `gnome-shell` or `gnome-session` is installed, otherwise `server`. Set it yourself if `auto` picks the wrong one. |
| `cis_audit_only` | `false` | `true` makes the role check and report only. |
| `cis_continue_on_error` | `true` | When a rule fails, the role carries on with the other rules and shows the failure in the report. `false` stops at the first failure. |
| `cis_fail_on_error` | `true` | In apply mode, the play ends as failed if any rule failed. |
| `cis_audit_fail_on_noncompliance` | `false` | In audit mode, the play ends as failed if any rule is not compliant. See "Audit mode" for what it does in this role. |
| `cis_skip_rules_in_use` | `true` | Rules that block a kernel module (a driver or filesystem type) skip a module that the host still uses, and 4.1.9 skips a conflicting firewall that is active or enabled. `false` applies them and shows a warning. |
| `cis_allow_containers` | `false` | The role stops at the start when the host is a container, because a container shares the kernel of the host that runs it. `true` runs the role anyway and shows a warning. |
| `cis_report_dir` | `""` (empty) | A folder on the control node for the report files. Empty means no files. A relative path starts from the folder that holds the playbook. An absolute path is used as written. |
| `cis_report_formats` | `[json, csv]` | The file formats written to `cis_report_dir`. |

## Terms used in this README

- **Crypto policy**: one setting in `/etc/crypto-policies` that decides which encryption methods every program on the host may use, for example SSH, TLS and Kerberos. `update-crypto-policies --show` prints it.
- **Base policy**: the main part of the crypto policy: `DEFAULT`, `LEGACY`, `FUTURE` or `FIPS`. `LEGACY` allows old, weak methods so that old systems can still connect, which is why 1.6.1 does not allow it.
- **Subpolicy**: a small change added to the base policy, written after a colon, for example `DEFAULT:NO-SHA1`. Each one turns off one weak method. The role writes its own subpolicies to `/etc/crypto-policies/policies/modules`.
- **FIPS**: `cis_crypto_policy: FIPS` only sets the crypto policy. It does not turn on FIPS mode for the kernel. That needs `fips-mode-setup --enable` and a reboot, which this role does not do.
- **SELinux policy**: the set of rules SELinux uses. Rocky Linux uses `targeted` unless you install and choose `mls`. Each one comes in its own package, `selinux-policy-targeted` or `selinux-policy-mls`.
- **SELinux relabel**: SELinux keeps a label on every file. When SELinux was off, or the policy changes, the labels are missing or wrong. A relabel sets them all again at the next boot. The role asks for it by creating the empty file `/.autorelabel`. It can take a long time on a large disk. When SELinux was disabled, the role sets `permissive` first, reports the rules as not compliant and asks you to reboot and run the role again. It never goes straight from disabled to enforcing.
- **GRUB superuser**: the user name GRUB asks for before anyone can edit a boot entry or open the GRUB command line. On Rocky Linux it is `root`. It is not the Linux root account, and its password is only stored as a hash.

## Impact on other software

- `repo_gpgcheck` (1.2.1.3, level 2) makes dnf check the signature of each repository's metadata. Repositories that do not sign their metadata, such as EPEL and many third-party repositories, stop working. Set `repo_gpgcheck=0` in that repository's `.repo` file if you need it.
- The 1.1.1 kernel module rules block filesystem types that are not in use. A module counts as in use when a filesystem of that type is mounted or listed in `/etc/fstab` (also when it is not mounted), when the module is loaded and used by another module, or when a package that needs it is installed (for example `nfs-utils` for the NFS modules and `fscache`, and `fuse` or `flatpak` for `fuse`).
- 2.1.12 masks rpcbind, which NFSv3 mounts need, and 2.1.1 masks autofs, which automount maps need. While the host has an NFSv3 mount (in `/etc/fstab` or mounted), or autofs is running or enabled with maps, the rule is skipped and the report says why. Maps from NIS or LDAP (a `+` line such as `+auto.master` in `/etc/auto.master`) count as maps. NFSv4 does not need rpcbind.
- 2.1.19 is met only when nothing listens on ports 25, 465 or 587 on an address other than loopback. Postfix with `inet_interfaces` set to `localhost` (the default) or `loopback-only` meets it and is not changed. Any other value is set to `loopback-only` and Postfix is restarted. Other mail servers, such as sendmail or exim, need their own settings changed.
- 2.1.19 and 2.1.23 read the listening ports with `ss` (package `iproute`) or `netstat` (package `net-tools`). Without either, both rules are reported as `manual`.
- 2.4.1.9 and 2.4.2.1 create an empty `/etc/cron.allow` and `/etc/at.allow`. Afterwards only root can use `crontab` and `at`. Add a user name to the file to let that user use them.
- Audit mode reads the dnf cache only (`dnf --cacheonly`), so it does not download metadata or import keys. When there is no cache, 1.2.2.1 is reported as `manual`.
- The `mls` SELinux policy needs `mcstrans`, and removing `mcstrans` removes the policy. With `mls` in use, or set by `cis_selinux_policy: mls`, 1.3.1.7 keeps `mcstrans` and reports `failed` with the reason.
- The 3.3 network rules turn off IP forwarding (`net.ipv4.ip_forward`, level 2 on servers, and the `forwarding` settings for IPv4 and IPv6). Container and virtual machine hosts (Docker, Podman, libvirt, LXC, Kubernetes) need forwarding to give their guests network access. While the host has one of their bridge interfaces, for example `docker0` or `virbr0`, the forwarding rules are skipped and the report says why. A router, or a cloud host that routes traffic, needs forwarding and often has none of these bridge names. The role cannot tell that it routes, so turn the forwarding toggles off on such hosts: `cis_disable_ip_forward`, `cis_disable_ipv4_all_forwarding`, `cis_disable_ipv4_default_forwarding`, `cis_disable_ipv6_all_forwarding` and `cis_disable_ipv6_default_forwarding`.
- 3.3.2.7 and 3.3.2.8 stop the host from accepting IPv6 router advertisements. While the host has an IPv6 default route or address from them, the rules are skipped, because the host would lose IPv6 access when they expire. Give such hosts a fixed IPv6 address and route to apply the rules. IPv4 SSH access is not affected.
- 3.3.1.12 and 3.3.1.13 turn on reverse path filtering (`rp_filter`). This can drop incoming packets on a host that uses asymmetric routing, where replies come back through a different interface or router than the request. Turn `cis_enable_ipv4_all_rp_filter` and `cis_enable_ipv4_default_rp_filter` off on such hosts.
- 3.1.2 blocks the driver of each wireless interface. While a wireless interface is up, the rule is skipped, because blocking its driver would cut that link.
- The role does not turn IPv6 off. 3.1.1 reports whether it is on, for you to check.
- Section 4 configures `firewalld` with the `nftables` backend. Before starting `firewalld` (4.1.3), tightening an active zone target from `ACCEPT` (4.1.4), or switching the default zone to `drop` (4.1.8, level 2), the role allows the SSH ports that `sshd` uses (read with `sshd -T`) so remote access is not cut off. It allows them in every zone that can carry SSH: the default zone, every active zone, zones with an interface or source in the permanent zone files, and zones set on NetworkManager connections. If the role cannot find those zones or confirm that SSH is allowed in all of them, it does not start `firewalld` or change the zone targets or default zone, and reports the rule as `failed` with the reason. Set `cis_firewalld_allow_ssh: false` only if your own rules already allow SSH.
- 4.1.8 (level 2) sets the default zone to `drop`, which silently drops incoming traffic on interfaces in the default zone unless explicitly allowed. Add any required services or ports with `cis_firewalld_allow_services` and `cis_firewalld_allow_ports` before enabling it.
- 4.1.9 removes conflicting firewall utilities (`nftables.service`, `iptables-services`, `ufw`). When a conflicting firewall service is currently active or enabled, 4.1.9 is skipped by default (`cis_skip_rules_in_use: true`) so existing rules are not dropped before they are migrated to `firewalld`. Set `cis_skip_rules_in_use: false` to disable or remove it anyway (with a warning in the report).
- 4.1.10 (level 2) turns on `LogDenied`, which increases kernel log volume on busy or internet-facing hosts. Ensure log rotation and disk space are sized for it.

## Rule settings

These change how some rules are applied.

| Variable | Default | What it does |
|---|---|---|
| `cis_banner_text` | a warning banner | The text written to `/etc/motd`, `/etc/issue` and `/etc/issue.net` (1.7.1 to 1.7.3). Do not put the OS name or version in it. |
| `cis_gdm_banner_text` | a warning banner | The text on the GDM login screen (1.8.1). |
| `cis_grub_password_hash` | `""` (empty) | The GRUB password hash for the root GRUB user (1.4.1). Make it with `grub2-mkpasswd-pbkdf2`. While empty, GRUB is not changed and 1.4.1 shows as manual. Keep it encrypted, for example with Ansible Vault. |
| `cis_selinux_policy` | `targeted` | The SELinux policy set when `/etc/selinux/config` has neither `targeted` nor `mls` (1.3.1.3). |
| `cis_selinux_mode` | `enforcing` | The SELinux mode written to `/etc/selinux/config` when SELinux is running but the file does not say `enforcing` or `permissive` (1.3.1.4): `enforcing` or `permissive`. When SELinux is disabled, the role always writes `permissive` and asks for a relabel. 1.3.1.5 (level 2) sets `enforcing` once SELinux is running. |
| `cis_crypto_policy` | `DEFAULT` | The base crypto policy set when the policy is `LEGACY` (1.6.1). Subpolicies already set are kept. |
| `cis_ptrace_scope` | `1` | `kernel.yama.ptrace_scope` (1.5.7). `1`: a process can inspect only its own child processes. `2`: only administrators can attach a debugger. `3`: nobody can. |
| `cis_ntp_pools` | `[]` | Time pools for `/etc/chrony.conf` (2.3.2), for example `[{name: 2.rocky.pool.ntp.org, options: iburst}]`. While this and `cis_ntp_servers` are empty, the time sources already in `/etc/chrony.conf` are kept. |
| `cis_ntp_servers` | `[]` | Time servers for `/etc/chrony.conf` (2.3.2), in the same format as `cis_ntp_pools`. |
| `cis_firewalld_allow_ssh` | `true` | Allow the active SSH ports from `sshd -T` before enabling `firewalld` (4.1.3), changing an active zone target from `ACCEPT` (4.1.4) or setting the default zone to `drop` (4.1.8). |
| `cis_firewalld_zone_target` | `default` | Target set on any active non-loopback zone whose target is `ACCEPT` (4.1.4): `default`, `DROP` or `%%REJECT%%`. |
| `cis_firewalld_zone` | `""` (empty) | Zone updated by the `cis_firewalld_allow_*` and `cis_firewalld_remove_*` lists (4.1.7). Empty uses the current default zone. |
| `cis_firewalld_allow_services` | `[]` | Service names to allow permanently in `cis_firewalld_zone` (4.1.7), for example `[https]`. |
| `cis_firewalld_allow_ports` | `[]` | Ports to allow permanently in `cis_firewalld_zone` (4.1.7), for example `["8443/tcp"]`. |
| `cis_firewalld_remove_services` | `[]` | Service names to remove permanently from `cis_firewalld_zone` (4.1.7), for example `[cockpit]`. |
| `cis_firewalld_remove_ports` | `[]` | Ports to remove permanently from `cis_firewalld_zone` (4.1.7), for example `["25/tcp"]`. |
| `cis_firewalld_log_denied` | `all` | Value for `LogDenied` (4.1.10, level 2): `all`, `unicast`, `broadcast` or `multicast`. |
| `cis_allow_connection_lockout` | `false` | Stop before changing anything when an enabled rule would lock out the Ansible connecting account. Set `true` to apply anyway with a warning. |
| `cis_sshd_allow_users` / `cis_sshd_allow_groups` | `[]` | Users or groups allowed to log in over SSH (5.1.8). Include the Ansible connecting account when set. |
| `cis_sudo_passwordless_exempt_users` / `_groups` | `[]` | Accounts or groups allowed to keep `NOPASSWD` or `!authenticate` in sudoers (5.2.6, 5.2.7). Add the Ansible connecting account if it uses passwordless sudo. |
| `cis_su_group` | `sugroup` | Empty group allowed to run `su` via `pam_wheel.so` (5.2.12). |
| `cis_authselect_profile` | `sssd` | Default authselect profile selected when no valid profile is active (5.3.2.1). |
| `cis_password_aging_existing_users` | `false` | Also run `chage` on existing local users for 5.4.1 rules. Root, the connecting account, and `cis_password_aging_exclude_users` are left unchanged. |
| `cis_default_umask` | `"027"` | Default umask for root (5.4.2.6), `/etc/login.defs` (5.4.3.3), and shell initialization files (5.4.3.4). |
| `cis_rsyslog_remote_host` | `""` | Remote log host for rsyslog forwarding (6.1.2.9, 6.1.2.11). Uses `cis_rsyslog_remote_port` (`6514`) and TLS when 6.1.2.11 is on. |
| `cis_aide_init` | `true` | Initialize `/var/lib/aide/aide.db.gz` when missing (6.3.1). |
| `cis_aide_report_url` | `"syslog:LOG_LOCAL0"` | AIDE `report_url` directive in `/etc/aide.conf` (6.3.4). |
| `cis_unowned_files_exclude_paths` | `["/var/lib/private"]` | Paths excluded from the unowned files check (7.1.12). |

Rules 1.2.1.1, 1.2.1.4, 1.2.2.1, 1.3.1.6, 2.1.23, 3.1.1 and 4.1.7 list what to review (GPG keys, repository sources, pending updates, unconfined services, listening services, IPv6 status, active firewalld services and ports) and report `manual`. Rules 4.1.5, 4.1.6 and 4.1.8 are also manual in the benchmark: the role configures them in apply mode and reports `manual` once compliant so you can verify them against site policy. The role does not install updates.

Most service rules in 2.1 stop, disable and mask the service and keep its package. 2.1.21 and 2.1.22 remove the X server packages, and the 2.2 rules remove the client packages. A package that another installed package needs is not removed: the rule is skipped and the report names the packages that need it (see `cis_skip_rules_in_use`).

## Rule toggles

Every rule has a toggle: a variable that turns that rule on or off. If you do not set a toggle, `cis_level` and `cis_profile` decide whether the rule is on. Set it to `true` to always turn the rule on, or to `false` to turn it off.

The name says what the rule is about, for example `cis_disable_cramfs` for rule 1.1.1.1. A rule that is the same in the Ubuntu and Debian roles has the same toggle name there.

`defaults/main.yml` in this role lists every toggle with its CIS ID and title. The same list, with each toggle's description, is in the role's `meta/argument_specs.yml` and in the role documentation on Galaxy.
