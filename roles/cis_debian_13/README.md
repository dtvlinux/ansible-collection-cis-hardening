# cis_debian_13

This role checks a Debian 13 (trixie) host against the CIS Debian Linux 13 Benchmark v1.1.0 and, if you choose, changes the host to match it. CIS is the Center for Internet Security. A benchmark is its security settings guide for one operating system. Each item in the guide is a rule with an ID such as 5.1.22.

The role has two modes:

- Audit mode (`cis_audit_only: true`, or `--check`) reads the host and reports. Nothing changes.
- Apply mode (the default) fixes the settings that do not match, then reports what it changed.

Both modes end with a report that lists every rule and its result. Run audit mode first. See "Quick start" and "Before you run it" below.

The rule IDs follow the benchmark's sections:

| Section | Topic |
|---|---|
| 1.1 | Filesystem kernel modules and partitions |
| 1.2 | Package management (APT) |
| 1.3 | AppArmor, the Linux program confinement system |
| 1.4 | Bootloader (GRUB) |
| 1.5 | Process hardening |
| 1.6 | Login banners |
| 1.7 | GDM, the graphical login screen |
| 2.1, 2.2 | Services that run on the host and client programs |
| 2.3 | Time synchronization |
| 2.4 | Job schedulers (cron and at) |
| 3.1 to 3.3 | Network devices, kernel modules and kernel parameters |
| 4.1 | ufw, the Uncomplicated Firewall |
| 5.1 | SSH server |
| 5.2 | sudo |
| 5.3 | PAM, the Linux login and password checks |
| 5.4 | User accounts and password aging |
| 6.1 | Logging (journald and rsyslog) |
| 6.2 | auditd, the Linux audit system |
| 6.3 | AIDE, a file integrity checker |
| 7.1, 7.2 | System file permissions, local users and groups |

This is a hobby project. Support is best effort only, through the [contact page](https://dtvlinux.com/contact). You use this role at your own risk. See the [GPL no-warranty terms](https://www.gnu.org/licenses/gpl-3.0.txt).

The [collection README](https://github.com/dtvlinux/ansible-collection-cis-hardening/blob/main/README.md#glossary) has a glossary of the terms used here.

## Requirements

- A control node: the computer you run Ansible from. It needs ansible-core 2.17 or later.
- One or more managed hosts running Debian 13. The role stops at the start on any other system.
- An SSH login on each managed host for an account that can use sudo. The play sets `become: true`, which makes Ansible run its tasks as root through sudo.
- The `ansible.posix` (1.5.4 or later) and `community.general` (8.0.0 or later) collections. `ansible-galaxy` installs them with this collection.

## Quick start

This example audits one host first and then applies the rules. You need a Debian 13 host that you can log in to over SSH with an account that can use sudo. Use a test host the first time.

### 1. Install the collection on your control node

```shell
ansible-galaxy collection install dtvlinux.cis_hardening
```

### 2. Create `inventory.ini`

It lists the hosts to harden. Replace the address and user name with your own:

```ini
[debian]
192.0.2.10 ansible_user=admin
```

### 3. Create `harden.yml`

```yaml
- name: Harden Debian 13 hosts
  hosts: debian
  become: true
  tasks:
    - name: Apply CIS Debian 13
      ansible.builtin.include_role:
        name: dtvlinux.cis_hardening.cis_debian_13
      vars:
        cis_level: 1
        cis_report_dir: reports
```

`cis_level: 1` selects the Level 1 rules. `cis_report_dir: reports` writes the report files to a `reports` folder next to `harden.yml`.

### 4. Check that Ansible can reach the host

```shell
ansible -i inventory.ini debian -m ansible.builtin.ping
```

Add `--ask-become-pass` to the `ansible-playbook` commands below if sudo on the host asks for a password.

### 5. Run an audit. Nothing on the host changes

```shell
ansible-playbook -i inventory.ini harden.yml -e cis_audit_only=true
```

In audit mode the Ansible recap at the end can show `changed` above 0. Ansible counts a task that would change something as changed, even though nothing on the host changed. Read the CIS report line instead, for example `passed 106, changed 0, failed 135, manual 11, skipped 94`.

Read the report at the end of the output. See "Reading the report".

### 6. Read "Before you run it"

Fix anything that applies to your host, for example by listing the users who must keep passwordless sudo.

### 7. Apply the rules

```shell
ansible-playbook -i inventory.ini harden.yml
```

### 8. Run step 7 again

The Ansible recap line at the end should now show `changed=0`. That confirms the host matches the rules you applied.

`192.0.2.10` is an address reserved for documentation examples. Use the address of your own host.

### Change one rule

```yaml
- name: Harden Debian 13 hosts at Level 2, keeping USB storage usable
  hosts: debian
  become: true
  tasks:
    - name: Apply CIS Debian 13
      ansible.builtin.include_role:
        name: dtvlinux.cis_hardening.cis_debian_13
      vars:
        cis_level: 2                    # Apply the stricter Level 2 rules as well as Level 1.
        cis_report_dir: reports         # Write JSON and CSV reports to ./reports next to this playbook.
        cis_disable_usb_storage: false  # Never run rule 1.1.1.10, so USB storage drives still work.
```

## Before you run it

Some rules change how you can log in. Applied to the wrong host, they can lock you out. Read this section before you apply the rules, and run audit mode first.

Before you apply:

- Use a test host first.
- Make sure you can reach the host's console without the network, for example through your cloud provider's console or your hypervisor. If SSH stops working, the console is how you get back in.
- Keep one SSH session open while you test. A change that affects new logins does not end a session that is already open.

### The lockout check

Before it changes anything, the role checks whether a rule that is turned on would lock out the account Ansible connects as. That account is the user Ansible logs in to the host as, for example `ansible_user` in your inventory. On a local run under sudo it is the user who ran sudo.

The role stops, and changes nothing, in these cases:

| Rule | What it does | When it locks out the account |
|---|---|---|
| 5.4.2.7 | Sets `nologin` as the shell of system accounts, so they cannot log in | The account has a user ID below `UID_MIN` (the lowest normal user ID, set in `/etc/login.defs`, usually 1000) and a login shell |
| 5.1.22 | Turns off root login over SSH | Ansible connects as root |
| 5.1.5 | Lets only the users and groups in `cis_sshd_allow_users` and `cis_sshd_allow_groups` log in over SSH | You set either list and the account is not in it, directly or through a group |
| 5.2.4 and 5.2.5 | Remove passwordless sudo | The account has passwordless sudo and is not exempt (see "sudo and passwordless sudo") |

The message lists each rule that would lock out the account.

To fix it, do one of these:

- Connect with a non-root account that can use sudo and has a user ID of `UID_MIN` or more.
- Add the account to `cis_sshd_allow_users` or `cis_sshd_allow_groups`.
- For the sudo rules, add the account to `cis_sudo_passwordless_exempt_users` or one of its groups to `cis_sudo_passwordless_exempt_groups`.

To apply every rule as configured anyway, set `cis_allow_connection_lockout: true` in your group or host variables. The report then shows a warning for each rule that would have stopped the run. Audit runs never stop and always show these warnings.

The lockout check does not cover `cis_restrict_su` (5.2.7). See "sudo and passwordless sudo" below.

### Firewall (ufw, rules 4.1)

ufw is the Uncomplicated Firewall. Debian 13 does not install it by default, so rule 4.1.1 installs it. When the role turns it on with a default of "deny incoming", only the SSH ports are allowed in. The role reads those ports from `sshd -T`, which prints the settings sshd is using. If the host also serves other ports, such as web traffic, add them to `cis_ufw_allow_in` first, or those services stop being reachable.

At Level 2, `cis_set_ufw_default_outgoing` blocks all outgoing traffic except the rules in `cis_ufw_allow_out`. The default list allows DNS, DHCP, HTTP, NTP and HTTPS. It does not allow DNS over TLS (port 853) or mail (ports 25, 465 and 587). Add them if the host needs them. Check that the list also covers your package mirrors and anything else the host contacts.

If the host runs firewalld or nftables.service, or has the iptables-persistent or netfilter-persistent package installed, the report shows a warning. ufw does not manage those firewalls and the rules can conflict.

### SSH (rules 5.1)

- `cis_disable_sshd_root_login` stops root logging in over SSH.
- `cis_configure_sshd_access` lets only the listed users and groups in. Add your own account first.
- `cis_set_sshd_max_auth_tries` limits login attempts per connection. A user with many keys loaded in their SSH agent can run out of attempts before the right key is tried.

The role writes the SSH settings to its own file, `/etc/ssh/sshd_config.d/00-cis_hardening.conf`, and reloads sshd only after `sshd -t` (the sshd syntax check) passes. If `sshd -t` rejects the file, the role restores the old one and reports the 5.1 rules as failed.

### Password aging and account locks (rules 5.4.1 and 5.3)

- By default the password aging settings apply to new users only. Existing users that do not match are listed in the report.
- If you set `cis_password_aging_existing_users: true`, the role changes existing users with `chage`, the command that sets password aging. A user whose password is already older than `cis_pass_max_days` plus `cis_inactive_days` would be locked at once. That user is told to choose a new password at the next login instead.
- Root, the account Ansible connects as, and the users in `cis_password_aging_exclude_users` are never changed, because a forced password change would break non-interactive logins. The report lists them as a warning.
- Rules in section 5.3 lock an account for 15 minutes after 5 failed password attempts. At Level 2 this includes root. Keep a console or an SSH key login open while you test.

### sudo and passwordless sudo (rules 5.2)

sudo can be set so that a user never has to type a password. Rules 5.2.4 and 5.2.5 remove that setting. 5.2.5 is a Level 1 rule, so the default level applies it. 5.2.4 is Level 2. "What the sudo rules change", under "What each group of rules changes" below, explains exactly what is removed.

A user with no usable password, such as a key-only account, cannot use sudo after the setting is removed. This includes the account Ansible uses, if it is key-only. To keep passwordless sudo for chosen users or groups, list them:

```yaml
cis_sudo_passwordless_exempt_users:
  - admin
cis_sudo_passwordless_exempt_groups:
  - ops-admins
```

The rule `cis_restrict_su` (5.2.7) allows only members of an empty group to use `su`, so only root can. Ansible runs that use `become_method: su` stop working. Use `sudo`.

### Other changes that can break a host

- Kernel modules: blocking one that is in use, such as `ext4` on `/`, can stop the host booting. By default the role skips a kernel module rule when the host uses that module, and the report shows the rule as skipped with the reason. For example, `cis_disable_squashfs` (1.1.1.7, Level 2) is skipped when snapd is installed, because snaps need squashfs. Debian 13 has no snapd by default, so the rule normally applies. Set `cis_skip_rules_in_use: false` to block those modules anyway. See `cis_skip_rules_in_use`.
- cron and at: after `cis_restrict_crontab` and `cis_restrict_at` run, only root and the users in `/etc/cron.allow` and `/etc/at.allow` can use `crontab` and `at`. Add the users first.
- Network rules (3.3): `cis_disable_ip_forward` and the related rules stop routers, VPN gateways and container hosts (Docker, Kubernetes) from passing traffic. The `accept_ra` rules stop the host using IPv6 router advertisements, so a host that gets its IPv6 address or route that way loses it. Turn these rules off where you need them.
- auditd disk space (6.2): see "auditd (section 6.2)" below. A full audit log disk can put the host into single-user mode.
- Services: some rules restart services.

### What is different on Debian 13

A rule that is the same as in the CIS Debian Linux 12 Benchmark keeps the same toggle as the `cis_debian_12` role, so your group and host variables carry over. The rule IDs have moved in places, so check the tables below. New rules have new toggles, listed in the tables below. A fresh Debian 13 host differs in a few ways that change what the first run does:

- ufw, auditd, AIDE, rsyslog and `libpam-pwquality` are not installed by default. Apply mode installs them when their rules are on, so the first run downloads packages. Audit mode reports them as not installed and installs nothing.
- cron is not installed by default. Rule 2.4.1.1 applies only when cron is installed, so the report shows it as passed with "cron is not installed". The other cron rules pass for the same reason.
- AppArmor is installed and on, but `apparmor-utils` is not. Rule 1.3.1.1 installs it.
- `cis_restrict_unprivileged_unconfined` (1.3.1.4) sets the kernel parameter `kernel.apparmor_restrict_unprivileged_unconfined`. The standard Debian 13 kernel does not have this parameter, because it comes from an AppArmor kernel change that Ubuntu adds. When the running kernel does not have it, the role sets nothing and the report shows the rule as manual. Check with your security team whether that meets your policy.
- Some rules name Ubuntu files that Debian does not use, for example `/etc/netplan` (6.2.3.8), the `update-notifier-motd` service and timer (1.6.11, 1.6.12) and Automatic Error Reporting, apport (1.5.7). The role still applies them. An audit rule for a folder that does not exist is not written (auditd would refuse it) and the report shows the rule as passed. A service or package that is not installed passes.
- Risk, APT over https (1.2.1.10, 1.2.1.11): apply mode changes every `http://` repository in `/etc/apt/sources.list`, `/etc/apt/sources.list.d/*.list` and `/etc/apt/sources.list.d/*.sources` to `https://`. Every `http://` URI in a deb822 `URIs:` field is changed, including several on one line. A host installed with the Debian installer usually has `http://deb.debian.org` URIs, so they change. Debian cloud images use `mirror+file:` URIs, which are not changed. If a mirror or firewall does not allow https, `apt update` fails after the run. When apt uses an http proxy (`Acquire::http::Proxy`, or `Acquire::http::Proxy-Auto-Detect` / `Acquire::http::ProxyAutoDetect`) or an apt-cacher-ng cache (port 3142), the role changes nothing and the report shows the rules as manual, because https would bypass or break the proxy. Check that your mirrors serve https before you apply these rules, or set the toggles to `false`.
- Risk, ufw routed traffic (4.1.5): the role sets the ufw default for routed (forwarded) traffic to deny. A host that routes traffic for others, for example a router, VPN server or container host, stops forwarding it. Set `cis_set_ufw_default_routed` to `false` or add `ufw route` rules for that traffic.
- sudo-rs (5.2): Debian 13 has two sudo packages, the classic `sudo` and `sudo-rs`. The role works with both. It uses sudo-rs rules when `sudo-rs` is installed and `sudo` is not, or when `/usr/bin/sudo` is a link to sudo-rs. It then checks sudoers changes with `visudo-rs` and reads `/etc/sudoers-rs` when that file exists. When the main sudoers file has no `@includedir /etc/sudoers.d`, the role writes the 5.2.2, 5.2.3 and 5.2.6 defaults into the main file instead of `/etc/sudoers.d/cis_hardening` and shows a warning, because sudo would not read the drop-in. Rule 5.2.1 passes when `sudo-rs` is installed, and the role does not add classic sudo. sudo-rs has no `logfile` setting, so for 5.2.3 the role sends the `authpriv` log to `cis_sudo_logfile` with rsyslog instead. sudo-rs always uses a pty (5.2.2) and always asks for the password again (5.2.5). Ansible's become runs `sudo`. On a host with only sudo-rs, set `ansible_become_exe: sudo-rs`.
- APT options (1.2.1.12 - 1.2.1.15) are written to `/etc/apt/apt.conf.d/99-cis_hardening-repositories`. A file that sorts after it and sets another value overrides it, and the report shows the rule as failed.
- The default time servers are the Debian pools (`0.debian.pool.ntp.org` to `3.debian.pool.ntp.org`). Set `cis_ntp_pools` and `cis_ntp_servers` if the host must use your own time servers.

### Containers

This role is for full machines and virtual machines (VMs), because the CIS Debian Linux 13 Benchmark is written for them. A container (for example LXC, LXD, Docker or Podman) shares the kernel of the host that runs it. The kernel is the core of the operating system that manages hardware, drivers and network settings. Because of that, rules about kernel modules, kernel parameters (sysctl), mounts, the bootloader, auditd and time synchronization fail inside a container, or change things that belong to the host. The check detects LXC/LXD, Docker, Podman, containerd, systemd-nspawn and OpenVZ containers, but not WSL (Windows Subsystem for Linux).

CIS has LXD benchmarks, but only for Ubuntu 18.04: CIS Ubuntu 18.04 LXD Container Benchmark 1.0.0 and CIS Ubuntu 18.04 LXD Host Benchmark 1.0.0. There is no CIS container benchmark for Debian 13.

Before it runs any rule or changes anything, the role looks at Ansible's virtualization facts. When they show that the host is a container, the run stops with a message and nothing is changed. To run the role on a container anyway, set `cis_allow_containers: true` in your group or host variables. The role then shows a warning and carries on.

## Reading the report

At the end of every run the role prints a summary and one line for each rule that failed, changed or needs a manual check. It then prints any warnings. Ansible prints the report as a list in the `msg` of the task "Show the CIS report". The example below shows the lines without the quotes and commas. This is an example from an audit run:

    CIS Debian Linux 13 Benchmark v1.1.0, audit run, level 1 server
    passed 106, changed 0, failed 135, manual 11, skipped 94
    failed: 1.1.1.1 cis_disable_cramfs - not compliant, would update /etc/modprobe.d/cis_hardening.conf
    manual: 1.4.1 cis_set_grub_password - cis_grub_password_hash is empty, set it to apply this rule

Each line has the status, the rule ID, the toggle name and a detail. The first line says `audit run` in audit mode and `enforce run` in apply mode. If you set `cis_report_dir`, the full report for every rule is also written to `cis_report_<host>.json` and `cis_report_<host>.csv` in that folder. The same report is also kept in the `cis_report` variable on each host, for a later task in the same play to use.

| Status | Meaning | What to do |
|---|---|---|
| passed | The host already meets the rule. | Nothing. |
| changed | The role changed the host in this run. | Nothing. Run again: the rule should now be passed. |
| failed | In audit mode: the host does not meet the rule. In apply mode: the role tried and could not apply the rule. | See below. |
| manual | The role cannot decide, or needs a value from you. The detail says which. | See below. |
| skipped | The rule is turned off, is not part of your level or profile, or does not apply to this host. | Nothing, unless you expected it to run. |

Failed:

- In audit mode, `failed` means "not compliant". The detail says what the role would change. Run apply mode to fix it, or set the rule's toggle to `false` if you accept the difference.
- In apply mode, read the detail. It names the cause, for example a missing package or a rejected SSH configuration. Fix the cause and run the role again. A failed rule does not stop the other rules unless you set `cis_continue_on_error: false`. The play ends as failed when any rule failed, unless you set `cis_fail_on_error: false`.

Manual:

- If the detail names a variable, the rule needs a value from you. For example, `cis_grub_password_hash is empty, set it to apply this rule`. Set the variable and run again.
- If the detail asks you to review something, such as the listening services for rule 2.1.23, check the list against your policy. The role never changes these rules. If you have reviewed a rule and do not want to see it again, set its toggle to `false` and it shows as skipped.

The `type` field in the JSON and CSV files is the assessment type the benchmark gives the rule, `automated` or `manual`. It does not change between runs. The `status` field is the result of this run. An automated rule can have the status `manual` when the role needs a value from you first, for example 1.4.1 while `cis_grub_password_hash` is empty.

To use an audit as a pass or fail check in a pipeline, set `cis_audit_fail_on_noncompliance: true`. The play then ends as failed when any rule is not compliant.

## Audit mode

Audit mode reads the host and reports. It changes nothing.

Start it in either way:

- Add `cis_audit_only: true` to your variables.
- Run `ansible-playbook` with `--check`.

For example:

```shell
ansible-playbook -i inventory.ini harden.yml -e cis_audit_only=true
```

In audit mode the role does not refresh the list of available package updates, so the pending updates in the report (rule 1.2.2.1) can be out of date. Run `apt update` on the host first if you need the current list.

In audit mode the Ansible recap at the end can show `changed` above 0. Ansible counts a task that would change something as changed, even though nothing on the host changed. Read the CIS report line instead, for example `passed 106, changed 0, failed 135, manual 11, skipped 94`.

## General settings

These settings apply to every rule. Set them in your playbook or inventory.

| Variable | Default | What it does and when to change it |
|---|---|---|
| `cis_level` | `1` | `1` or `2`. Level 1 is the baseline. Level 2 adds stricter rules that can reduce functionality, and includes all of Level 1. Set `2` when your security policy asks for it. |
| `cis_profile` | `auto` | `auto`, `server` or `workstation`. Some rules differ for servers and desktops. `auto` picks `workstation` when the package `task-desktop`, `gdm3` or `gnome-session` is installed, otherwise `server`. Set it yourself if `auto` picks the wrong one. |
| `cis_audit_only` | `false` | `true` makes the role check and report only. Nothing on the host changes. `--check` has the same effect. Use it before every first apply. |
| `cis_continue_on_error` | `true` | When a rule fails, the role carries on with the other rules and shows the failure in the report. Set `false` to stop at the first failure. |
| `cis_fail_on_error` | `true` | In apply mode, the play ends as failed if any rule failed. Set `false` if a failed rule must not mark the play as failed. |
| `cis_audit_fail_on_noncompliance` | `false` | In audit mode, the play ends as failed if any rule is not compliant. Set `true` to use the audit as a pass or fail check in a pipeline. |
| `cis_allow_connection_lockout` | `false` | Before it changes anything, the role stops if a rule that is on would lock out the account Ansible connects as. `true` skips that stop and applies the rules anyway, with a warning in the report. See "Before you run it". |
| `cis_skip_rules_in_use` | `true` | Some rules block a kernel module, which is a driver or filesystem type. Blocking one that the host still uses can break software or stop the host booting. `true` skips those rules, and the report shows them as skipped with the module in use. `false` applies them and shows a warning. The role always skips the `fat` module when the host uses it for its boot partition. |
| `cis_allow_containers` | `false` | Before it runs any rule or changes anything, the role stops if the host is a container (for example LXC, LXD, Docker or Podman). `true` runs the role on the container anyway and shows a warning. See "Containers". The check detects LXC/LXD, Docker, Podman, containerd, systemd-nspawn and OpenVZ containers, but not WSL (Windows Subsystem for Linux). |
| `cis_report_dir` | `""` (empty) | A folder on the control node, the computer you run Ansible from. The role writes `cis_report_<host>.json` and `cis_report_<host>.csv` there. Empty means no files. A relative path starts from the folder that holds the playbook, not from the folder you ran `ansible-playbook` in. An absolute path is used as written. |
| `cis_report_formats` | `[json, csv]` | The file formats written to `cis_report_dir`. |

## Settings to decide before running

Some rules depend on your own policy, so the role cannot choose a value for you. Each setting below has a default. The last column says what the role does if you keep the default.

A rule that the report marks "manual" does not change the host. It asks you to check something or set a variable. See "Reading the report".

| Setting | CIS ID | Default | If you keep the default |
|---|---|---|---|
| `cis_banner_text` | 1.6.1, 1.6.2, 1.6.3 | generic warning | The generic warning is written to `/etc/motd`, `/etc/issue` and `/etc/issue.net`. Replace it with your organisation's wording. |
| `cis_pam_motd_text`, `cis_pam_motd_file` | 1.6.4 | same warning as `cis_banner_text`, `/etc/cis_pam_motd` | The text is written to the file, and PAM shows that file at login. |
| `cis_gdm_banner_text` | 1.7.1 | generic warning | The same generic warning is shown on the GDM login screen. |
| `cis_grub_password_hash` | 1.4.1 | `""` (empty) | GRUB is not changed and 1.4.1 shows as manual. Make a hash with `grub-mkpasswd-pbkdf2` to apply it. It is recommended to keep this value encrypted, for example with Ansible Vault, rather than storing it unencrypted. To do this, run `ansible-vault encrypt_string --name cis_grub_password_hash '<hash>'` and paste the output into a vars file. |
| `cis_ntp_daemon`, `cis_ntp_pools`, `cis_ntp_servers` | 2.3.2.1, 2.3.3.1 | `systemd-timesyncd`, Debian pools, time.google.com | These public time sources are used. Set your own if the host must use internal time servers. |
| `cis_ufw_allow_in` | 4.1.3 | `[]` (empty) | Once ufw is on with a default of deny, only the SSH ports are allowed in. Add every other port the host serves. |
| `cis_ufw_allow_out` | 4.1.4 | DNS, DHCP, HTTP, NTP, HTTPS | Used only by 4.1.4 (Level 2). Any other outgoing traffic is blocked. |
| `cis_sshd_allow_users`, `cis_sshd_allow_groups` | 5.1.5 | `[]` (empty) | The role does not restrict who can log in over SSH, and 5.1.5 shows as manual. When you set either list, only those users or groups can log in over SSH. Include the account Ansible connects as, or the run stops before any change. |
| `cis_unneeded_network_modules` | 3.2.7 | `[]` (empty) | No extra network kernel modules are blocked and 3.2.7 shows as manual. List the protocol modules the host does not need, for example `esp4`, `esp6` or `rxrpc`. |
| `cis_sudo_passwordless_exempt_users`, `cis_sudo_passwordless_exempt_groups` | 5.2.4, 5.2.5 | `[]` (empty) | The role removes the `NOPASSWD` tag (a sudo setting that lets a user skip the password prompt) and the `!authenticate` option from the sudo configuration. 5.2.5 is a Level 1 rule, so the default level applies it. 5.2.4 is Level 2. The removal also applies to the account Ansible connects as. If that account would lose passwordless sudo, the run stops before any change. An account with no usable password, such as a key-only account, cannot use sudo after the change. The report names each one. List the users or groups that must keep passwordless sudo, for example the Ansible account and your key-only admin accounts. |
| `cis_su_group` | 5.2.7 | `sugroup` | The role creates this group empty. Only members of the group can use `su`, the command that switches to another user, so in practice only root can. Ansible runs that use `become_method: su` stop working. Use `sudo` instead. |
| `cis_pwquality_minclass` | 5.3.3.2.3 | `4` | Passwords need all four kinds of character. 5.3.3.2.3 is a manual rule in the benchmark, so the report asks you to confirm the value. |
| `cis_pass_min_days` | 5.4.1.2 | `1` | Users must wait 1 day between password changes. 5.4.1.2 shows as manual so that you confirm the value. |
| `cis_password_aging_existing_users` | 5.4.1.1, 5.4.1.2, 5.4.1.3, 5.4.1.5 | `false` | Password aging applies to new users only. The report lists existing users that do not match. |
| `cis_journald_rotation` | 6.1.1.1.5 | `{}` (empty) | journald rotation is not changed. The report shows the current values and 6.1.1.1.5 shows as manual. Set `SystemMaxUse`, `SystemKeepFree`, `RuntimeMaxUse`, `RuntimeKeepFree` or `MaxFileSec` to have them written to the role's journald drop-in file. |
| `cis_rsyslog_remote_host` | 6.1.2.5, 6.1.2.9 | `""` (empty) | Logs are not sent to another host and both rules show as manual. |
| `cis_rsyslog_ca_file` | 6.1.2.10 | `/etc/ssl/certs/ca-certificates.crt` | The system's certificate authority (CA) bundle is used. 6.1.2.10 shows as manual so that you confirm it is the right CA for the log host. |
| `cis_auditd_disk_full_action`, `cis_auditd_disk_error_action`, `cis_auditd_space_left_action`, `cis_auditd_admin_space_left_action` | 6.2.2.3, 6.2.2.4 | `single`, `syslog`, `email`, `single` | These tell auditd, the audit logging service, what to do when the disk for audit logs fills up. `single` puts the host into single-user mode, a minimal maintenance mode with no network login. Give `/var/log/audit` its own disk space before you keep this default. See "auditd (section 6.2)" below. |

The role never changes the rules below. It only reports on them, and their report detail lists what it found so you can review it without logging in to the host.

| Rule | Title |
|---|---|
| 1.2.1.1 | Ensure the source.list and .source files use the Signed-By option |
| 1.2.2.1 | Ensure updates, patches, and additional security software are installed |
| 2.1.23 | Ensure only approved services are listening on a network interface |
| 3.1.1 | Ensure IPv6 status is identified |
| 6.1.1.1.4 | Ensure journald log file access is configured |
| 6.1.2.4 | Ensure rsyslog logging is configured |
| 6.1.2.7 | Ensure logrotate is configured |
| 6.2.3.36 | Ensure the running and on disk configuration is the same |
| 7.1.13 | Ensure SUID and SGID files are reviewed |

## Role settings

| Variable | Default | What it does and when to change it |
|---|---|---|
| `cis_banner_text` | warning text | The warning shown before login and after login, written to `/etc/motd`, `/etc/issue` and `/etc/issue.net` (1.6.1 to 1.6.3). Replace it with your organisation's wording. |
| `cis_gdm_banner_text` | warning text | The warning on the graphical (GDM) login screen (1.7.1). Only used on hosts with GDM installed. |
| `cis_sshd_banner_file` | `/etc/issue.net` | The file whose text sshd shows before SSH login (1.6.5). |
| `cis_pam_motd_text` | same as `cis_banner_text` | Text for the login message that PAM shows (1.6.4). It must not contain `\v`, `\r`, `\m`, `\s` or the operating system name, because those reveal system details. The role rejects such a value and the rule fails. |
| `cis_pam_motd_file` | `/etc/cis_pam_motd` | The file that holds that text. The role points the PAM `motd=` setting at it. |
| `cis_grub_password_user` | `root` | The user name for the GRUB bootloader password (1.4.1). |
| `cis_grub_password_hash` | `""` (empty) | The hashed GRUB password. Make one with `grub-mkpasswd-pbkdf2`. While empty, the role does not change GRUB and 1.4.1 shows as manual. It is recommended to keep this value encrypted, for example with Ansible Vault, rather than storing it unencrypted. To do this, run `ansible-vault encrypt_string --name cis_grub_password_hash '<hash>'` and paste the output into a vars file. |
| `cis_grub_unrestricted_boot` | `true` | Lets the normal boot entries start without the GRUB password. Only the GRUB editor and command line ask for it. Set `false` to ask for the password at every boot, which stops unattended reboots. |
| `cis_ptrace_scope` | `1` | `1`, `2` or `3`. Controls which processes may attach a debugger to or inspect another process (1.5.3). At `1`, a process can inspect only its own child processes. At `2`, only administrators can attach a debugger to a process. At `3`, nobody can. |
| `cis_sshd_ciphers` | the benchmark's weak ciphers removed | The encryption methods sshd must not offer. A leading `-` means "remove these from the OpenSSH default list". Change it only to match your own policy (5.1.7). |
| `cis_sshd_kex_algorithms` | the benchmark's weak key exchange algorithms removed | The key exchange methods sshd must not offer (5.1.13). A leading `-` means "remove these from the OpenSSH default list". Change it only to match your own policy. |
| `cis_sshd_macs` | the benchmark's weak message authentication codes removed | The message authentication codes (MACs) sshd must not offer (5.1.17). A leading `-` means "remove these from the OpenSSH default list". Change it only to match your own policy. |
| `cis_sshd_client_alive_interval` | `15` | Seconds between sshd's checks that an idle SSH client is still there (5.1.8). Must be above 0. |
| `cis_sshd_client_alive_count_max` | `3` | How many unanswered checks sshd allows before it ends the session (5.1.8). With the defaults, a session whose client stops answering ends after about 45 seconds. Must be above 0. |
| `cis_sshd_login_grace_time` | `60` | Seconds a user has to finish logging in before sshd disconnects (5.1.15). 60 or less. |
| `cis_sshd_log_level` | `VERBOSE` | How much sshd logs. `VERBOSE` also records the fingerprint of the key used to log in. `VERBOSE` or `INFO` (5.1.16). |
| `cis_sshd_max_auth_tries` | `4` | Login attempts allowed per SSH connection (5.1.18). 4 or less. A user with many keys in their SSH agent can run out of tries before the right key is offered. |
| `cis_sshd_max_startups` | `10:30:60` | Limits connections that have not logged in yet (5.1.20). When 10 are waiting, sshd refuses 30 percent of new ones, rising to all of them at 60. |
| `cis_sshd_max_sessions` | `10` | Open sessions allowed per SSH connection (5.1.19). 10 or less. |
| `cis_sshd_allow_users` | `[]` (empty) | Users allowed to log in over SSH (5.1.5). While this and `cis_sshd_allow_groups` are both empty, the rule shows as manual. |
| `cis_sshd_allow_groups` | `[]` (empty) | Groups allowed to log in over SSH (5.1.5). |
| `cis_sudo_logfile` | `/var/log/sudo.log` | The file where sudo records every command it runs (5.2.3). |
| `cis_sudo_timestamp_timeout` | `15` | Minutes sudo remembers a password before it asks again (5.2.6). 15 or less. |
| `cis_sudo_passwordless_exempt_users` | `[]` (empty) | Users who keep passwordless sudo when 5.2.4 and 5.2.5 are on. A line is kept only when every user it names is listed. List key-only accounts here too, or they lose sudo. See "What the sudo rules change". |
| `cis_sudo_passwordless_exempt_groups` | `[]` (empty) | Groups, written without the `%`, that keep passwordless sudo. Use it for a group the account Ansible connects as is in. |
| `cis_su_group` | `sugroup` | The group allowed to use `su`, the command that switches user. The role creates it empty, so only root can use `su` (5.2.7). Use `sudo` instead of `su` afterwards. |
| `cis_faillock_deny` | `5` | Failed password attempts before the account is locked (5.3.3.1.1). 5 or less. |
| `cis_faillock_unlock_time` | `900` | Seconds a locked account stays locked, then unlocks by itself (5.3.3.1.2). `0` means it stays locked until an administrator unlocks it. Otherwise 900 or more. |
| `cis_faillock_root_unlock_time` | `60` | The same, for root, when `cis_set_faillock_root` is on (5.3.3.1.3). 60 or more. |
| `cis_pwquality_difok` | `2` | How many characters of a new password must differ from the old one (5.3.3.2.1). |
| `cis_pwquality_minlen` | `14` | Shortest password allowed, in characters (5.3.3.2.2). |
| `cis_pwquality_minclass` | `4` | How many kinds of character a password needs: lower case, upper case, digits and symbols (5.3.3.2.3). |
| `cis_pwquality_maxrepeat` | `3` | Most times the same character may repeat in a row, as in `aaaa` (5.3.3.2.4). |
| `cis_pwquality_maxsequence` | `3` | Longest run of consecutive characters allowed, as in `abcd` or `1234` (5.3.3.2.5). |
| `cis_pwhistory_remember` | `24` | How many previous passwords a user cannot reuse (5.3.3.3.1). |
| `cis_pass_max_days` | `365` | Days a password stays valid before it must be changed (5.4.1.1). Written as `PASS_MAX_DAYS` in `/etc/login.defs`. |
| `cis_pass_min_days` | `1` | Days a user must wait before changing a password again (5.4.1.2). |
| `cis_pass_warn_age` | `7` | Days before a password expires that the user gets a warning (5.4.1.3). |
| `cis_encrypt_method` | `YESCRYPT` | How passwords are hashed for storage. `YESCRYPT` or `SHA512` (5.4.1.4). |
| `cis_inactive_days` | `45` | Days after a password expires before the account is locked (5.4.1.5). |
| `cis_password_aging_existing_users` | `false` | By default the aging settings apply only to users created after the run, and the report lists existing users that do not match. Set `true` to also change existing users with `chage`, the Linux command that sets password aging. A user whose password is already older than `cis_pass_max_days` plus `cis_inactive_days` would be locked at once. That user is instead told to choose a new password at the next login (`chage -d 0`). Root and the account Ansible connects as are never changed, because a forced password change would break their non-interactive logins. |
| `cis_password_aging_exclude_users` | `[]` (empty) | More accounts to leave out of the aging changes, such as service accounts. The report shows each one as a warning, not as a failure. |
| `cis_shell_timeout` | `900` | Seconds of idle time before a login shell logs out (5.4.3.2). The role sets `TMOUT`, the shell variable for this, as read-only. |
| `cis_default_umask` | `027` | The default permissions mask for new files (5.4.3.3). `027` means the owner keeps full access, the group cannot write, and everyone else has no access. |
| `cis_journald_rotation` | `{}` (empty) | When journald starts new log files and how much space it uses (6.1.1.1.5). Use the keys `SystemMaxUse`, `SystemKeepFree`, `RuntimeMaxUse`, `RuntimeKeepFree` and `MaxFileSec`, for example `{SystemMaxUse: 1G, MaxFileSec: 1month}`. While empty, 6.1.1.1.5 shows as manual and rotation is not changed. |
| `cis_rsyslog_remote_host` | `""` (empty) | The host that rsyslog sends logs to (6.1.2.5). While empty, 6.1.2.5 shows as manual. |
| `cis_rsyslog_remote_port` | `514` | The port of that host. When 6.1.2.9 is on, use the port the log host uses for TLS, usually 6514. |
| `cis_rsyslog_ca_file` | `/etc/ssl/certs/ca-certificates.crt` | The certificate authority (CA) file used to check the log host when logs are sent over TLS (6.1.2.10). |
| `cis_audit_backlog_limit` | `8192` | How many audit events can wait in the kernel queue (6.2.1.4). Needs a reboot to take effect. |
| `cis_auditd_max_log_file` | `8` | Size in MB at which auditd starts a new log file (6.2.2.1). |
| `cis_auditd_disk_full_action` | `single` | What auditd does when the audit disk is full (6.2.2.3). See "auditd (section 6.2)". |
| `cis_auditd_disk_error_action` | `syslog` | What auditd does when the audit disk reports an error (6.2.2.3). |
| `cis_auditd_space_left_action` | `email` | What auditd does when space is getting low (6.2.2.4). |
| `cis_auditd_admin_space_left_action` | `single` | What auditd does when space is very low (6.2.2.4). |
| `cis_unowned_files_exclude_paths` | `['/var/lib/private']` | Paths that the check for files without an owner or group (7.1.12) leaves out, with everything under them. `/var/lib/private` holds the files of services that systemd runs as a temporary user (DynamicUser). The owner of those files exists only while the service runs, so they always look unowned. Set `[]` to check every path. |
| `cis_aide_init` | `true` | Build the AIDE database when there is none (6.3.1). Set `false` to build it yourself. |
| `cis_ufw_allow_ssh` | `true` | Before ufw is turned on, allow the SSH ports that sshd is using, read from `sshd -T`. Set `false` only if `cis_ufw_allow_in` already allows your SSH connection. |
| `cis_ufw_allow_in` | `[]` (empty) | More incoming ufw rules. Each item has `port`, `proto`, `from_ip` and `comment`. |
| `cis_ufw_allow_out` | DNS, DHCP, HTTP, NTP, HTTPS | Outgoing ufw rules, used only when `cis_set_ufw_default_outgoing` is on. |
| `cis_ufw_default_incoming` | `deny` | The policy for incoming traffic that no rule matches. `deny` drops it silently. `reject` drops it and sends an error back to the sender. |
| `cis_ufw_default_outgoing` | `deny` | The same, for outgoing traffic. |
| `cis_ntp_daemon` | `systemd-timesyncd` | The time service: `systemd-timesyncd` or `chrony`. The role removes the other one. |
| `cis_ntp_pools` | Debian pools (`0.debian.pool.ntp.org` to `3.debian.pool.ntp.org`) | Time server pools, each with `name` and `options`. `options` is used only by chrony. |
| `cis_ntp_servers` | time.google.com | Time servers, each with `name` and `options`. `options` is used only by chrony. |

## Rule toggles

Every rule has a toggle: a variable that turns that rule on or off. If you do not set it, `cis_level` and `cis_profile` decide. Set it to `true` to always run the rule, or to `false` to never run it.

In the tables, the Server and Workstation columns give the CIS level of the rule for that profile: `1` or `2`. A dash means the rule is not part of that profile. Rules that were in the CIS Debian Linux 12 Benchmark and are not in v1.1.0 have been removed.

Sections: [1.1](#11-filesystem-kernel-modules-and-partitions), [1.2](#12-package-management-apt), [1.3](#13-apparmor), [1.4](#14-bootloader-grub), [1.5](#15-process-hardening), [1.6](#16-login-banners), [1.7](#17-gdm-the-graphical-login-screen), [2.1](#21-server-services), [2.2](#22-client-programs), [2.3](#23-time-synchronization), [2.4](#24-job-schedulers-cron-and-at), [3.1](#31-network-devices), [3.2](#32-network-kernel-modules), [3.3](#33-network-kernel-parameters), [4.1](#41-ufw-firewall), [5.1](#51-ssh-server), [5.2](#52-sudo), [5.3](#53-pam), [5.4](#54-user-accounts-and-password-aging), [6.1](#61-logging-journald-and-rsyslog), [6.2](#62-auditd), [6.3](#63-aide), [7.1](#71-system-file-permissions), [7.2](#72-local-users-and-groups)

### 1.1 Filesystem kernel modules and partitions

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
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

### 1.2 Package management (APT)

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_check_apt_signed_by` | 1.2.1.1 | Ensure the source.list and .source files use the Signed-By option | 1 | 1 |
| `cis_disable_apt_weak_dependencies` | 1.2.1.2 | Ensure weak dependencies are configured | 2 | 2 |
| `cis_set_apt_key_permissions` | 1.2.1.3 | Ensure access to gpg key files are configured | 1 | 1 |
| `cis_set_apt_trusted_gpg_dir_permissions` | 1.2.1.4 | Ensure access to /etc/apt/trusted.gpg.d directory is configured | 1 | 1 |
| `cis_set_apt_auth_conf_dir_permissions` | 1.2.1.5 | Ensure access to /etc/apt/auth.conf.d directory is configured | 1 | 1 |
| `cis_set_apt_auth_conf_permissions` | 1.2.1.6 | Ensure access to files in the /etc/apt/auth.conf.d/ directory is configured | 1 | 1 |
| `cis_set_keyrings_dir_permissions` | 1.2.1.7 | Ensure access to /usr/share/keyrings directory is configured | 1 | 1 |
| `cis_set_apt_sources_dir_permissions` | 1.2.1.8 | Ensure access to /etc/apt/sources.list.d directory is configured | 1 | 1 |
| `cis_set_apt_sources_permissions` | 1.2.1.9 | Ensure access to files in /etc/apt/sources.list.d are configured | 1 | 1 |
| `cis_use_https_apt_sources` | 1.2.1.10 | Ensure repositories are set to https in /etc/apt/sources.list | 1 | 1 |
| `cis_use_https_apt_sources_d` | 1.2.1.11 | Ensure repositories are set to https in /etc/apt/sources.list.d directory | 1 | 1 |
| `cis_disable_apt_insecure_repositories` | 1.2.1.12 | Ensure AllowInsecureRepositories is configured | 1 | 1 |
| `cis_disable_apt_weak_repositories` | 1.2.1.13 | Ensure AllowWeakRepositories is configured | 1 | 1 |
| `cis_disable_apt_insecure_downgrade` | 1.2.1.14 | Ensure AllowDowngradeToInsecureRepositories is configured | 1 | 1 |
| `cis_enable_apt_check_date` | 1.2.1.15 | Ensure Acquire::Check-Date is configured | 1 | 1 |
| `cis_check_package_updates` | 1.2.2.1 | Ensure updates, patches, and additional security software are installed | 1 | 1 |

### 1.3 AppArmor

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_install_apparmor` | 1.3.1.1 | Ensure apparmor packages are installed | 1 | 1 |
| `cis_enable_apparmor_bootloader` | 1.3.1.2 | Ensure AppArmor is enabled | 1 | 1 |
| `cis_enforce_apparmor_profiles` | 1.3.1.3 | Ensure all AppArmor Profiles are enforcing | 2 | 2 |
| `cis_restrict_unprivileged_unconfined` | 1.3.1.4 | Ensure kernel.apparmor_restrict_unprivileged_unconfined is enabled | 1 | 1 |

### 1.4 Bootloader (GRUB)

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_set_grub_password` | 1.4.1 | Ensure bootloader password is set | 1 | 1 |
| `cis_set_grub_cfg_permissions` | 1.4.2 | Ensure access to bootloader config is configured | 1 | 1 |

### 1.5 Process hardening

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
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

### 1.6 Login banners

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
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
| `cis_disable_update_notifier_motd_service` | 1.6.11 | Ensure update-notifier-motd.service is not in use | 1 | 1 |
| `cis_disable_update_notifier_motd_timer` | 1.6.12 | Ensure update-notifier-motd.timer is not in use | 1 | - |

### 1.7 GDM, the graphical login screen

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_configure_gdm_banner` | 1.7.1 | Ensure GDM login banner is configured | 1 | 1 |
| `cis_lock_gdm_banner` | 1.7.1 | Ensure GDM login banner is configured | 1 | 1 |
| `cis_disable_gdm_user_list` | 1.7.2 | Ensure GDM disable-user-list is configured | 1 | 1 |
| `cis_lock_gdm_user_list` | 1.7.2 | Ensure GDM disable-user-list is configured | 1 | 1 |
| `cis_configure_gdm_screen_lock` | 1.7.3 | Ensure GDM screen lock is configured | 1 | 1 |
| `cis_lock_gdm_screen_lock` | 1.7.3 | Ensure GDM screen lock is configured | 1 | 1 |
| `cis_disable_gdm_automount` | 1.7.4 | Ensure GDM automount is configured | 1 | 2 |
| `cis_lock_gdm_automount` | 1.7.4 | Ensure GDM automount is configured | 1 | 2 |
| `cis_enable_gdm_autorun_never` | 1.7.5 | Ensure GDM autorun-never is configured | 1 | 1 |
| `cis_lock_gdm_autorun_never` | 1.7.5 | Ensure GDM autorun-never is configured | 1 | 1 |
| `cis_disable_xdmcp` | 1.7.6 | Ensure XDMCP is not enabled | 1 | 1 |
| `cis_disable_xwayland` | 1.7.7 | Ensure Xwayland is configured | 2 | 2 |

### 2.1 Server services

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_disable_autofs` | 2.1.1 | Ensure autofs services are not in use | 1 | 2 |
| `cis_disable_avahi` | 2.1.2 | Ensure avahi daemon services are not in use | 1 | 2 |
| `cis_disable_dhcp_server` | 2.1.3 | Ensure dhcp server services are not in use | 1 | 1 |
| `cis_disable_dns_server` | 2.1.4 | Ensure dns server services are not in use | 1 | 1 |
| `cis_disable_dnsmasq` | 2.1.5 | Ensure dnsmasq services are not in use | 1 | 1 |
| `cis_disable_ftp_server` | 2.1.6 | Ensure ftp server services are not in use | 1 | 1 |
| `cis_disable_ldap_server` | 2.1.7 | Ensure ldap server services are not in use | 1 | 1 |
| `cis_disable_mail_access_server` | 2.1.8 | Ensure message access server services are not in use | 1 | 1 |
| `cis_disable_nfs_server` | 2.1.9 | Ensure network file system services are not in use | 1 | 1 |
| `cis_disable_nis_server` | 2.1.10 | Ensure nis server services are not in use | 1 | 1 |
| `cis_disable_print_server` | 2.1.11 | Ensure print server services are not in use | 1 | 2 |
| `cis_disable_rpcbind` | 2.1.12 | Ensure rpcbind services are not in use | 1 | 1 |
| `cis_disable_rsync` | 2.1.13 | Ensure rsync services are not in use | 1 | 1 |
| `cis_disable_samba` | 2.1.14 | Ensure samba file server services are not in use | 1 | 1 |
| `cis_disable_snmp` | 2.1.15 | Ensure snmp services are not in use | 1 | 1 |
| `cis_disable_telnet_server` | 2.1.16 | Ensure telnet server services are not in use | 1 | 1 |
| `cis_disable_tftp_server` | 2.1.17 | Ensure tftp server services are not in use | 1 | 1 |
| `cis_disable_web_proxy` | 2.1.18 | Ensure web proxy server services are not in use | 1 | 1 |
| `cis_disable_web_server` | 2.1.19 | Ensure web server services are not in use | 1 | 1 |
| `cis_disable_xinetd` | 2.1.20 | Ensure xinetd services are not in use | 1 | 1 |
| `cis_remove_xserver` | 2.1.21 | Ensure X window server services are not in use | 2 | - |
| `cis_configure_mta_local_only` | 2.1.22 | Ensure mail transfer agents are configured for local-only mode | 1 | 1 |
| `cis_check_listening_services` | 2.1.23 | Ensure only approved services are listening on a network interface | 1 | 1 |

### 2.2 Client programs

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_remove_nis_client` | 2.2.1 | Ensure nis client is not installed | 1 | 1 |
| `cis_remove_rsh_client` | 2.2.2 | Ensure rsh client is not installed | 1 | 1 |
| `cis_remove_talk_client` | 2.2.3 | Ensure talk client is not installed | 1 | 1 |
| `cis_remove_telnet_client` | 2.2.4 | Ensure telnet client is not installed | 1 | 1 |
| `cis_remove_ldap_client` | 2.2.5 | Ensure ldap client is not installed | 1 | 1 |
| `cis_remove_ftp_client` | 2.2.6 | Ensure ftp client is not installed | 1 | 1 |

### 2.3 Time synchronization

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_use_single_time_daemon` | 2.3.1.1 | Ensure a single time synchronization daemon is in use | 1 | 1 |
| `cis_configure_timesyncd` | 2.3.2.1 | Ensure systemd-timesyncd configured with authorized timeserver | 1 | 1 |
| `cis_enable_timesyncd` | 2.3.2.2 | Ensure systemd-timesyncd is enabled and running | 1 | 1 |
| `cis_configure_chrony` | 2.3.3.1 | Ensure chrony is configured | 1 | 1 |
| `cis_run_chrony_as_chrony_user` | 2.3.3.2 | Ensure chrony is running as user _chrony | 1 | 1 |
| `cis_enable_chrony` | 2.3.3.3 | Ensure chrony is enabled and running | 1 | 1 |

### 2.4 Job schedulers (cron and at)

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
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

### 3.1 Network devices

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_check_ipv6_status` | 3.1.1 | Ensure IPv6 status is identified | 1 | 1 |
| `cis_disable_wireless` | 3.1.2 | Ensure wireless interfaces are not available | 1 | - |
| `cis_disable_bluetooth` | 3.1.3 | Ensure bluetooth services are not in use | 1 | 2 |

### 3.2 Network kernel modules

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_disable_atm` | 3.2.1 | Ensure atm kernel module is not available | 1 | 1 |
| `cis_disable_can` | 3.2.2 | Ensure can kernel module is not available | 1 | 1 |
| `cis_disable_dccp` | 3.2.3 | Ensure dccp kernel module is not available | 1 | 1 |
| `cis_disable_rds` | 3.2.4 | Ensure rds kernel module is not available | 1 | 1 |
| `cis_disable_sctp` | 3.2.5 | Ensure sctp kernel module is not available | 1 | 1 |
| `cis_disable_tipc` | 3.2.6 | Ensure tipc kernel module is not available | 1 | 1 |
| `cis_disable_unneeded_network_modules` | 3.2.7 | Ensure unneeded network protocol kernel modules are not available | 1 | 1 |

### 3.3 Network kernel parameters

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_disable_ip_forward` | 3.3.1.1 | Ensure net.ipv4.ip_forward is configured | 1 | 1 |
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
| `cis_disable_ipv4_route_localnet` | 3.3.1.19 | Ensure net.ipv4.conf.all.route_localnet is configured | 1 | 1 |
| `cis_disable_ipv6_all_forwarding` | 3.3.2.1 | Ensure net.ipv6.conf.all.forwarding is configured | 1 | 1 |
| `cis_disable_ipv6_default_forwarding` | 3.3.2.2 | Ensure net.ipv6.conf.default.forwarding is configured | 1 | 1 |
| `cis_disable_ipv6_all_accept_redirects` | 3.3.2.3 | Ensure net.ipv6.conf.all.accept_redirects is configured | 1 | 1 |
| `cis_disable_ipv6_default_accept_redirects` | 3.3.2.4 | Ensure net.ipv6.conf.default.accept_redirects is configured | 1 | 1 |
| `cis_disable_ipv6_all_source_route` | 3.3.2.5 | Ensure net.ipv6.conf.all.accept_source_route is configured | 1 | 1 |
| `cis_disable_ipv6_default_source_route` | 3.3.2.6 | Ensure net.ipv6.conf.default.accept_source_route is configured | 1 | 1 |
| `cis_disable_ipv6_all_accept_ra` | 3.3.2.7 | Ensure net.ipv6.conf.all.accept_ra is configured | 1 | 1 |
| `cis_disable_ipv6_default_accept_ra` | 3.3.2.8 | Ensure net.ipv6.conf.default.accept_ra is configured | 1 | 1 |

### 4.1 ufw firewall

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_install_ufw` | 4.1.1 | Ensure ufw is installed | 1 | 1 |
| `cis_enable_ufw` | 4.1.2 | Ensure ufw service is configured | 1 | 1 |
| `cis_set_ufw_default_incoming` | 4.1.3 | Ensure ufw incoming default is configured | 1 | 1 |
| `cis_set_ufw_default_outgoing` | 4.1.4 | Ensure ufw outgoing default is configured | 2 | 2 |
| `cis_set_ufw_default_routed` | 4.1.5 | Ensure ufw routed default is configured | 1 | 1 |

### 5.1 SSH server

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_set_sshd_config_permissions` | 5.1.1 | Ensure access to /etc/ssh/sshd_config is configured | 1 | 1 |
| `cis_set_sshd_config_d_access` | 5.1.2 | Ensure access to /etc/ssh/sshd_config.d/ directory is configured | 1 | 1 |
| `cis_set_ssh_private_key_permissions` | 5.1.3 | Ensure access to SSH private host key files is configured | 1 | 1 |
| `cis_set_ssh_public_key_permissions` | 5.1.4 | Ensure access to SSH public host key files is configured | 1 | 1 |
| `cis_configure_sshd_access` | 5.1.5 | Ensure sshd access is configured | 1 | 1 |
| `cis_set_sshd_banner` | 5.1.6 | Ensure sshd Banner is configured | 1 | 1 |
| `cis_set_sshd_ciphers` | 5.1.7 | Ensure sshd Ciphers are configured | 1 | 1 |
| `cis_set_sshd_client_alive` | 5.1.8 | Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured | 1 | 1 |
| `cis_set_sshd_disable_forwarding` | 5.1.9 | Ensure sshd DisableForwarding is enabled | 1 | 1 |
| `cis_disable_sshd_gssapi` | 5.1.10 | Ensure sshd GSSAPIAuthentication is disabled | 1 | 1 |
| `cis_disable_sshd_hostbased_auth` | 5.1.11 | Ensure sshd HostbasedAuthentication is disabled | 1 | 1 |
| `cis_set_sshd_ignore_rhosts` | 5.1.12 | Ensure sshd IgnoreRhosts is enabled | 1 | 1 |
| `cis_set_sshd_kex_algorithms` | 5.1.13 | Ensure sshd KexAlgorithms is configured | 1 | 1 |
| `cis_check_sshd_pq_kex` | 5.1.14 | Ensure sshd post-quantum cryptography key exchange algorithms are configured | 1 | 1 |
| `cis_set_sshd_login_grace_time` | 5.1.15 | Ensure sshd LoginGraceTime is configured | 1 | 1 |
| `cis_set_sshd_log_level` | 5.1.16 | Ensure sshd LogLevel is configured | 1 | 1 |
| `cis_set_sshd_macs` | 5.1.17 | Ensure sshd MACs are configured | 1 | 1 |
| `cis_set_sshd_max_auth_tries` | 5.1.18 | Ensure sshd MaxAuthTries is configured | 1 | 1 |
| `cis_set_sshd_max_sessions` | 5.1.19 | Ensure sshd MaxSessions is configured | 1 | 1 |
| `cis_set_sshd_max_startups` | 5.1.20 | Ensure sshd MaxStartups is configured | 1 | 1 |
| `cis_disable_sshd_empty_passwords` | 5.1.21 | Ensure sshd PermitEmptyPasswords is disabled | 1 | 1 |
| `cis_disable_sshd_root_login` | 5.1.22 | Ensure sshd PermitRootLogin is disabled | 1 | 1 |
| `cis_disable_sshd_user_environment` | 5.1.23 | Ensure sshd PermitUserEnvironment is disabled | 1 | 1 |
| `cis_enable_sshd_use_pam` | 5.1.24 | Ensure sshd UsePAM is enabled | 1 | 1 |

### 5.2 sudo

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_install_sudo` | 5.2.1 | Ensure sudo is installed | 1 | 1 |
| `cis_set_sudo_use_pty` | 5.2.2 | Ensure sudo commands use pty | 1 | 1 |
| `cis_set_sudo_logfile` | 5.2.3 | Ensure sudo log file exists | 1 | 1 |
| `cis_check_sudo_nopasswd` | 5.2.4 | Ensure users must provide password for escalation | 2 | 2 |
| `cis_check_sudo_authenticate` | 5.2.5 | Ensure re-authentication for privilege escalation is not disabled globally | 1 | 1 |
| `cis_set_sudo_timestamp_timeout` | 5.2.6 | Ensure sudo timestamp_timeout is configured | 1 | 1 |
| `cis_restrict_su` | 5.2.7 | Ensure access to the su command is restricted | 1 | 1 |

### 5.3 PAM

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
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

### 5.4 User accounts and password aging

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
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

### 6.1 Logging (journald and rsyslog)

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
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

### 6.2 auditd

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_install_auditd` | 6.2.1.1 | Ensure auditd packages are installed | 2 | 2 |
| `cis_enable_auditd` | 6.2.1.2 | Ensure auditd service is enabled and active | 2 | 2 |
| `cis_enable_audit_at_boot` | 6.2.1.3 | Ensure auditing for processes that start prior to auditd is enabled | 2 | 2 |
| `cis_set_audit_backlog_limit` | 6.2.1.4 | Ensure audit_backlog_limit is configured | 2 | 2 |
| `cis_set_auditd_max_log_file` | 6.2.2.1 | Ensure audit log storage size is configured | 2 | 2 |
| `cis_set_auditd_keep_logs` | 6.2.2.2 | Ensure audit logs are not automatically deleted | 2 | 2 |
| `cis_set_auditd_disk_full_action` | 6.2.2.3 | Ensure system is disabled when audit logs are full | 2 | 2 |
| `cis_set_auditd_space_left_action` | 6.2.2.4 | Ensure system warns when audit logs are low on space | 2 | 2 |
| `cis_audit_sudoers` | 6.2.3.1 | Ensure modification of the /etc/sudoers file is collected | 2 | 2 |
| `cis_audit_user_emulation` | 6.2.3.2 | Ensure actions as another user are always logged | 2 | 2 |
| `cis_audit_sudo_log` | 6.2.3.3 | Ensure events that modify the sudo log file are collected | 2 | 2 |
| `cis_audit_time_change` | 6.2.3.4 | Ensure events that modify date and time information are collected | 2 | 2 |
| `cis_audit_hostname` | 6.2.3.5 | Ensure events that modify sethostname and setdomainname are collected | 2 | 2 |
| `cis_audit_issue` | 6.2.3.6 | Ensure events that modify /etc/issue and /etc/issue.net are collected | 2 | 2 |
| `cis_audit_hosts` | 6.2.3.7 | Ensure events that modify /etc/hosts and /etc/hostname are collected | 2 | 2 |
| `cis_audit_network` | 6.2.3.8 | Ensure events that modify the system's network environment are collected | 2 | 2 |
| `cis_audit_networkmanager` | 6.2.3.9 | Ensure events that modify /etc/NetworkManager directory are collected | 2 | 2 |
| `cis_audit_privileged` | 6.2.3.10 | Ensure use of privileged commands are collected | 2 | 2 |
| `cis_audit_access` | 6.2.3.11 | Ensure unsuccessful file access attempts are collected | 2 | 2 |
| `cis_audit_group` | 6.2.3.12 | Ensure events that modify /etc/group information are collected | 2 | 2 |
| `cis_audit_passwd` | 6.2.3.13 | Ensure events that modify /etc/passwd information are collected | 2 | 2 |
| `cis_audit_shadow` | 6.2.3.14 | Ensure events that modify /etc/shadow and /etc/gshadow are collected | 2 | 2 |
| `cis_audit_opasswd` | 6.2.3.15 | Ensure events that modify /etc/security/opasswd are collected | 2 | 2 |
| `cis_audit_nsswitch` | 6.2.3.16 | Ensure events that modify /etc/nsswitch.conf file are collected | 2 | 2 |
| `cis_audit_pam` | 6.2.3.17 | Ensure events that modify /etc/pam.conf and /etc/pam.d/ information are collected | 2 | 2 |
| `cis_audit_chmod` | 6.2.3.18 | Ensure discretionary access control permission modification events chmod,fchmod,fchmodat,fchmodat2 are collected | 2 | 2 |
| `cis_audit_chown` | 6.2.3.19 | Ensure discretionary access control permission modification events chown,fchown,lchown,fchownat are collected | 2 | 2 |
| `cis_audit_xattr` | 6.2.3.20 | Ensure discretionary access control permission modification events setxattr,lsetxattr,fsetxattr,removexattr,lremovexattr,fremovexattr collected | 2 | 2 |
| `cis_audit_mounts` | 6.2.3.21 | Ensure successful file system mounts are collected | 2 | 2 |
| `cis_audit_session` | 6.2.3.22 | Ensure session initiation information is collected | 2 | 2 |
| `cis_audit_logins` | 6.2.3.23 | Ensure login and logout events are collected | 2 | 2 |
| `cis_audit_unlink` | 6.2.3.24 | Ensure unlink file deletion events by users are collected | 2 | 2 |
| `cis_audit_rename` | 6.2.3.25 | Ensure rename file deletion events by users are collected | 2 | 2 |
| `cis_audit_mac_policy` | 6.2.3.26 | Ensure events that modify the system's Mandatory Access Controls are collected | 2 | 2 |
| `cis_audit_chcon` | 6.2.3.27 | Ensure successful and unsuccessful attempts to use the chcon command are collected | 2 | 2 |
| `cis_audit_setfacl` | 6.2.3.28 | Ensure successful and unsuccessful attempts to use the setfacl command are collected | 2 | 2 |
| `cis_audit_chacl` | 6.2.3.29 | Ensure successful and unsuccessful attempts to use the chacl command are collected | 2 | 2 |
| `cis_audit_usermod` | 6.2.3.30 | Ensure successful and unsuccessful attempts to use the usermod command are collected | 2 | 2 |
| `cis_audit_kernel_modules` | 6.2.3.31 | Ensure kernel module loading unloading and modification is collected | 2 | 2 |
| `cis_audit_init_module` | 6.2.3.32 | Ensure kernel "init_module" and "finit_module" loading unloading and modification is collected | 2 | 2 |
| `cis_audit_delete_module` | 6.2.3.33 | Ensure kernel "delete_module" loading unloading and modification is collected | 2 | 2 |
| `cis_set_audit_continue_on_errors` | 6.2.3.34 | Ensure the audit configuration is loaded regardless of errors | 2 | 2 |
| `cis_set_audit_immutable` | 6.2.3.35 | Ensure the audit configuration is immutable | 2 | 2 |
| `cis_check_audit_rules_loaded` | 6.2.3.36 | Ensure the running and on disk configuration is the same | 2 | 2 |
| `cis_set_audit_log_mode` | 6.2.4.1 | Ensure audit log files mode is configured | 2 | 2 |
| `cis_set_audit_log_owner` | 6.2.4.2 | Ensure audit log files owner is configured | 2 | 2 |
| `cis_set_audit_log_group` | 6.2.4.3 | Ensure audit log files group owner is configured | 2 | 2 |
| `cis_set_audit_log_dir_mode` | 6.2.4.4 | Ensure the audit log file directory mode is configured | 2 | 2 |
| `cis_set_audit_conf_mode` | 6.2.4.5 | Ensure audit configuration files mode is configured | 2 | 2 |
| `cis_set_audit_conf_owner` | 6.2.4.6 | Ensure audit configuration files owner is configured | 2 | 2 |
| `cis_set_audit_conf_group` | 6.2.4.7 | Ensure audit configuration files group owner is configured | 2 | 2 |
| `cis_set_audit_tools_mode` | 6.2.4.8 | Ensure audit tools mode is configured | 2 | 2 |
| `cis_set_audit_tools_owner` | 6.2.4.9 | Ensure audit tools owner is configured | 2 | 2 |
| `cis_set_audit_tools_group` | 6.2.4.10 | Ensure audit tools group owner is configured | 2 | 2 |

### 6.3 AIDE

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
| `cis_install_aide` | 6.3.1 | Ensure AIDE is installed | 1 | 1 |
| `cis_enable_aide_check` | 6.3.2 | Ensure filesystem integrity is regularly checked | 1 | 1 |
| `cis_set_aide_audit_tools` | 6.3.3 | Ensure cryptographic mechanisms are used to protect the integrity of audit tools | 2 | 2 |

### 7.1 System file permissions

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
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

### 7.2 Local users and groups

| Toggle | CIS ID (v1.1.0) | Title | Server | Workstation |
|---|---|---|---|---|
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
| `cis_set_user_dot_dir_access` | 7.2.11 | Ensure local interactive user dot directories access is configured | 1 | 1 |

## What each group of rules changes

### Filesystem and partitions (section 1.1)

- The role does not create partitions. A path that is not a separate partition is reported as manual, and its mount option rules are skipped.
- Kernel modules: blocking a module the host uses, for example `ext4` on `/`, can stop the host booting. By default (`cis_skip_rules_in_use: true`) the role skips a rule when its module is in use, and the report shows the rule as skipped with the module and where it is used, for example squashfs when snapd is installed. With `cis_skip_rules_in_use: false` the role blocks the module anyway and the report shows a warning, so turn the rule off if the host needs the module. The role always skips the `fat` module when the host uses it for the EFI system partition (the small boot partition, mounted at `/boot/efi`, `/efi` or `/boot/firmware`). It also skips it when `/etc/fstab` lists a vfat filesystem that is not mounted.

### Packages, banners and GDM (sections 1.2 to 1.7)

- `cis_disable_apt_weak_dependencies` (1.2.1.2) stops APT installing recommended and suggested packages.
- `cis_check_apt_signed_by` (1.2.1.1) checks every package source in `/etc/apt/sources.list` and in the `.list` and `.sources` files in `/etc/apt/sources.list.d`. Sources without the `Signed-By` option are listed with their file (the first 20, then a count) and the rule shows as manual. When every source has `Signed-By`, the detail gives the number of sources and files checked.
- `cis_check_pam_motd` (1.6.4) writes `cis_pam_motd_text` to `cis_pam_motd_file` and points the `motd=` setting of the PAM `pam_motd` module at that file. pam_motd is the part of PAM that shows a message at login. The default text is the same warning as `cis_banner_text` and has no operating system or version details.
- `cis_configure_sshd_banner` (1.6.5) sets the SSH login banner in the role's SSH drop-in file (see "SSH (rules 5.1)").
- `cis_configure_gdm_banner` (1.7.1) and `cis_disable_gdm_user_list` (1.7.2) write their settings to `/etc/dconf/db/local.d/`, as the benchmark says, and to `/etc/dconf/db/gdm.d/`, which the GDM login screen reads. `cis_lock_gdm_banner` and `cis_lock_gdm_user_list` lock the same keys in `/etc/dconf/db/local.d/locks/`, so users cannot change them.
- For 1.7.1 and 1.7.2 the role writes `/etc/dconf/profile/gdm` with `user-db:user`, `system-db:gdm` and `file-db:/var/lib/gdm3/greeter-dconf-defaults`. The last line is the one Debian's own gdm profile uses. That database is rebuilt by `gdm.service` at every start and includes Debian's `/etc/gdm3/greeter.dconf-defaults` (for example Debian's login screen logo), so the login screen keeps Debian's defaults as well as the CIS settings.
- The GDM rules 1.7.1 to 1.7.5 add `system-db:local` to `/etc/dconf/profile/user`, as the benchmark says, so user sessions read `/etc/dconf/db/local.d/`. Earlier versions wrote `/etc/dconf/profile/local` for 1.7.3 to 1.7.5, which nothing reads. The role leaves that old file in place. You can delete it.
- `cis_disable_xwayland` (1.7.7, Level 2) turns off Wayland in GDM with `WaylandEnable=false` in the GDM configuration file. On Debian 13 the gdm3 package ships and reads `/etc/gdm3/daemon.conf`, so the role writes it there. If `/etc/gdm3/custom.conf` exists, the role writes it there instead. The benchmark text gives `/etc/gdm/custom.conf`. Desktops then use Xorg.

### Services and job schedulers (sections 2.1 to 2.4)

- cron and at: `cis_restrict_crontab` (2.4.1.9) and `cis_restrict_at` (2.4.2.1) create `/etc/cron.allow` and `/etc/at.allow`. After that only root and the users listed in those files can use `crontab` and `at`. Add your users to the files first.

### Network (sections 3.1 to 3.3)

- `cis_disable_wireless` (3.1.2) blocks the driver modules of the wireless interfaces found on the host. A loaded driver is unloaded only when nothing uses it. Otherwise it is blocked from the next boot.
- `cis_disable_bluetooth` (3.1.3) stops and masks `bluetooth.service`, so it cannot start.
- The IPv6 rules (3.3.2) pass with a note when IPv6 is turned off in the kernel. `cis_check_ipv6_status` (3.1.1) always shows as manual.
- If `/etc/ufw/sysctl.conf` sets one of the 3.3 kernel parameters to another value, the role changes that line to the CIS value, because ufw loads that file after `/etc/sysctl.d`.

### SSH (section 5.1)

- SSH drop-in file: the SSH rules write their settings to `/etc/ssh/sshd_config.d/00-cis_hardening.conf`. A drop-in is a small extra file that the service reads along with its main file, so the main `sshd_config` stays as it was.
- The weak ciphers, MACs and key exchange algorithms (5.1.7, 5.1.13, 5.1.17) are removed with `-` lists in that file. Debian does not use crypto-policies for OpenSSH. The result is checked with `sshd -T`, as the benchmark's audit does.

### What the sudo rules change (rules 5.2.4 and 5.2.5)

sudo can be set so that a user never has to type a password. The setting is the `NOPASSWD` tag on a line in `/etc/sudoers` or a file in `/etc/sudoers.d`, for example `alice ALL=(ALL) NOPASSWD: ALL`. A `Defaults` line with `!authenticate` turns the password prompt off for everyone it covers.

- Rule 5.2.4 (Level 2, toggle `cis_check_sudo_nopasswd`) removes `NOPASSWD` tags. The example line becomes `alice ALL=(ALL) ALL`. The rest of the line stays, so alice still has sudo but must type her password. The benchmark's own fix removes the whole line. The role removes only the tag. The benchmark's audit check passes either way, and this keeps the user's access.
- Rule 5.2.5 (Level 1, toggle `cis_check_sudo_authenticate`) removes `!authenticate` from `Defaults` lines. A `Defaults` line with nothing else left is deleted. Because this is a Level 1 rule, the default level runs it.
- The role reads `/etc/sudoers`, every file in `/etc/sudoers.d` and every file they include. This includes files in `/etc/sudoers.d` that sudo itself skips because their name contains a dot.
- Text inside quotes, such as a command argument, is never changed. A user written as a numeric user ID (`#1001`) is matched by its name.
- A line that mentions `NOPASSWD` or `!authenticate` without using it as a tag, for example an alias name or a comment at the end of a line, is left alone. The rule then shows as manual and the report lists the line with its file and line number.
- The report lists what was removed, what was kept because it is exempt, and any line left alone, each with its file and line number.
- These two rules run last in the role, after the handlers (the tasks that restart services), because Ansible itself uses sudo to run the other tasks.

What can go wrong: a user who has no usable password, such as a key-only account whose password is locked (`!` or `*`) or empty, cannot use sudo after the tag is removed. The report names each such user. Give them a password or exempt them.

To keep passwordless sudo for some users or groups, list them:

```yaml
cis_sudo_passwordless_exempt_users:
  - admin
cis_sudo_passwordless_exempt_groups:
  - ops-admins
```

A line is kept only when every user it names is on the list. A line for `ALL`, a netgroup (`+name`, a named list of users kept on a network directory server), a non-Unix group (`%:name`) or a `Defaults` line that covers every user cannot be exempted. A netgroup or non-Unix group line counts as possibly including the account Ansible connects as.

Safety checks: the role checks each changed file with `visudo -cf`, the sudo syntax checker, before it replaces the original, and checks the whole configuration afterwards. If a file cannot be replaced or a check fails, the role restores every file it changed.

### PAM, accounts and the shell (sections 5.3 and 5.4)

- The PAM rules (5.3) add `pam-auth-update` profiles for faillock (locks an account after failed passwords) and pwhistory (remembers old passwords) in `/usr/share/pam-configs`. They remove the `nullok` option (which allows an empty password) and `remember` from the unix profile, and then run `pam-auth-update`. If the files `/etc/pam.d/common-*` were edited by hand, `pam-auth-update` leaves them as they are and the rules are reported as failed.
- `cis_set_system_account_shells` (5.4.2.7) sets `nologin` as the shell of system accounts. `cis_lock_nologin_accounts` (5.4.2.8) locks the password of accounts that have no login shell. Check first for service accounts that need a shell.
- `cis_set_root_path` (5.4.2.5) removes directories that do not exist, empty entries and `.` from `PATH` in `/etc/environment` and from `ENV_SUPATH` and `ENV_PATH` in `/etc/login.defs`. The `PATH` in `/etc/environment` applies to every user, and `ENV_PATH` is the `PATH` for users other than root, so both lose any directory that does not exist. A value that would end up empty is not written. The rule also adds `/etc/profile.d/zz-cis_hardening-root-path.sh`, which removes such entries again at root login when a package script adds one, for example `/snap/bin` before any snap is installed. The `PATH` directories are made owned by root and not writable by the group or others. A `PATH` line in `/root/.profile` or `/root/.bashrc` is not changed. The report lists it.
- `cis_set_shell_timeout` (5.4.3.2) makes `TMOUT` read-only, so users cannot turn off the idle logout.

### Logging (section 6.1)

- By default the host logs with rsyslog, and journald (the systemd journal) forwards its messages to it. To use journald only, set `cis_set_journald_forward_to_syslog` to `false` and turn off the 6.1.2 rsyslog rule toggles.
- `cis_set_journald_storage` keeps the journal on disk, so check that `/var/log` has room.
- `cis_set_logfile_access` (6.1.3.1) removes extra permissions from files in `/var/log`. Where the owner or group is not one the benchmark allows, it changes it to root. A service that writes its own log as another user may need its logging set up again.

### auditd (section 6.2)

All auditd rules are Level 2.

- Two rules, `cis_enable_audit_at_boot` and `cis_set_audit_backlog_limit`, change the kernel command line. They take effect after a reboot, and the report tells you so.
- `cis_set_audit_immutable` (6.2.3.35) adds `-e 2` to the audit rules. After that, audit rules cannot change until the next boot, so later rule changes are reported as needing a reboot. Turn it on last.
- `cis_set_auditd_keep_logs` (6.2.2.2) never deletes old audit logs.
- `cis_audit_privileged` (6.2.3.10) writes an audit rule for each setuid and setgid program it finds on local file systems that are not mounted `nosuid` or `noexec`. Setuid and setgid programs run with the rights of their owner or group instead of the user's. Run the role again after you install software that adds one.
- `cis_check_audit_rules_loaded` (6.2.3.36) shows as manual. The report shows the result of `augenrules --check`.

Audit log disk space: four variables decide what auditd does when the disk for its logs runs low or fills up. The defaults are the least disruptive values the benchmark accepts.

| Variable | Default | What happens |
|---|---|---|
| `cis_auditd_disk_full_action` | `single` | Single-user mode when the audit disk is full. `halt` (shut the host down) is also allowed. |
| `cis_auditd_disk_error_action` | `syslog` | A warning to syslog when the audit disk reports an error. `single` and `halt` are also allowed. |
| `cis_auditd_space_left_action` | `email` | An email to root, and a syslog entry, when space is getting low. Needs a working mail transfer agent (MTA), which sends mail from the host. Without one it only logs. Rule 2.1.22 sets the mail server to accept connections only from the host itself. `exec`, `single` and `halt` are also allowed. |
| `cis_auditd_admin_space_left_action` | `single` | Single-user mode when space is very low. `halt` is also allowed. |

Single-user mode is a minimal maintenance mode with no network login. Because old audit logs are never deleted, a full `/var/log/audit` takes the host to single-user mode, or shuts it down with `halt`. Give `/var/log/audit` its own disk or partition before you keep `single` or choose `halt`. The report warns when `disk_full_action` or `admin_space_left_action` is `single` and `/var/log/audit` is not a separate mount. You can choose another allowed value, or turn the rules off.

### AIDE (section 6.3)

- `cis_install_aide` (6.3.1) builds the AIDE database with `aideinit` when there is none. AIDE records the state of files so that later changes can be found. Building the database reads the whole file system and can take several minutes. Set `cis_aide_init: false` to build it yourself.

### System files, users and groups (sections 7.1 and 7.2)

- Sticky bit: a permission on a directory that stops users deleting each other's files. `cis_secure_world_writable` (7.1.11) removes write access for "others" from files that anyone can write, and adds the sticky bit to directories that anyone can write, on local file systems. The report shows the first 20 paths. The full list is written to `/var/log/cis_hardening_world_writable_<time>.log` on the host, so you can undo a change. The home directories of users who can log in are skipped while `cis_set_home_directories` (7.2.9) is on, because that rule sets their mode, and the report shows them under 7.2.9. Files and directories inside a home are still checked. Paths under `*/docker/*` and `*/lxd/*` are skipped, as are paths that other tools own, such as containerd and snap. An application that relies on a file that anyone can write stops working until it is set up another way.
- `cis_check_unowned_files` (7.1.12) only lists files that have no owner or group. It leaves out the paths in `cis_unowned_files_exclude_paths`, by default `/var/lib/private`, because the owner of the files of DynamicUser services exists only while the service runs. `cis_check_suid_sgid_files` (7.1.13) lists setuid and setgid files and shows as manual. Both read every local file system, so they take a while on large disks.
- `cis_check_empty_passwords` (7.2.2) locks accounts with an empty password. `cis_check_shadow_group` (7.2.4) removes all members from the `shadow` group. The other 7.2 checks only report, apart from 7.2.9 and 7.2.10.
- `cis_set_home_directories` (7.2.9) and `cis_set_dot_files` (7.2.10) set the owner, group and permissions of the home directories and dot files (hidden settings files) of users who can log in. 7.2.9 also clears the sticky bit on a home directory. `.forward` and `.rhost` files are listed for you to remove by hand.
