# dtvlinux.cis_hardening

This collection checks Ubuntu, Debian and Rocky Linux hosts against the CIS Benchmark and, if you choose, changes them to match it.

CIS is the Center for Internet Security, a non-profit that publishes security settings guides. A benchmark is one of those guides, written for one operating system. Each item in it is a rule with an ID such as 5.1.20. Hardening means changing a system's settings to make it harder to attack.

This release includes a role for the CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0, a role for the CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0, a role for the CIS Ubuntu Linux 22.04 LTS Benchmark v3.0.0, a role for the CIS Debian Linux 12 Benchmark v2.0.0, a role for the CIS Debian Linux 13 Benchmark v1.1.0 and a role for the CIS Rocky Linux 9 Benchmark v3.0.1. The Rocky Linux 9 role checks and applies the rules in sections 1 to 4 and reports the rules in sections 5 to 7 as skipped.

A guide to this collection is on [dtvlinux.com](https://dtvlinux.com/automation/ansible/cis-hardening/).

This is a hobby project. Support is best effort only, through the [contact page](https://dtvlinux.com/contact). You use this collection at your own risk. See the [GPL no-warranty terms](https://www.gnu.org/licenses/gpl-3.0.txt).

## Supported platforms

| Platform | Benchmark | Role |
|---|---|---|
| Ubuntu 26.04 LTS (resolute) | CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0 | `cis_ubuntu_2604` |
| Ubuntu 24.04 LTS (noble) | CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0 | `cis_ubuntu_2404` |
| Ubuntu 22.04 LTS (jammy) | CIS Ubuntu Linux 22.04 LTS Benchmark v3.0.0 | `cis_ubuntu_2204` |
| Debian 12 (bookworm) | CIS Debian Linux 12 Benchmark v2.0.0 | `cis_debian_12` |
| Debian 13 (trixie) | CIS Debian Linux 13 Benchmark v1.1.0 | `cis_debian_13` |
| Rocky Linux 9 | CIS Rocky Linux 9 Benchmark v3.0.1 | `cis_el9` |

## What it does and why

The CIS Benchmark lists settings that make a host harder to attack, for example stricter SSH, password and firewall settings. This collection checks a host against that list and, if you choose, changes the host to match.

You can use the collection in two ways:

- Audit mode checks the host and reports which rules it meets. Nothing on the host changes.
- Apply mode changes the host so that it meets the rules, then reports what it changed.

You can run apply mode again at any time. A rule the host already meets is not changed again. This property is called idempotence.

The benchmark has two levels. Level 1 is the baseline that most hosts can use. Level 2 adds stricter rules that can reduce functionality, such as blocking all outgoing network traffic that is not on an allow list. Level 2 includes everything in Level 1. The benchmark also has two profiles, Server and Workstation, because a desktop needs some things that a server does not.

Some rules change how you log in to the host, for example SSH, sudo, the firewall and password rules. Read "Before you run it" before you apply them.

## Requirements

- A control node: the computer you run Ansible from. It needs ansible-core 2.17 or later.
- One or more managed hosts running Ubuntu 26.04 LTS, Ubuntu 24.04 LTS, Ubuntu 22.04 LTS, Debian 12, Debian 13 or Rocky Linux 9. Each role stops at the start on any other system.
- An SSH login on each managed host for an account that can use sudo. The play sets `become: true`, which makes Ansible run its tasks as root through sudo.
- The `ansible.posix` (1.5.4 or later) and `community.general` (8.0.0 or later) collections. `ansible-galaxy` installs them with this collection.

## Quick start

This example audits one host first and then applies the rules. You need an Ubuntu 24.04 LTS host that you can log in to over SSH with an account that can use sudo. Use a test host the first time. For an Ubuntu 26.04 LTS host, use the role `dtvlinux.cis_hardening.cis_ubuntu_2604` in step 3, for an Ubuntu 22.04 LTS host use the role `dtvlinux.cis_hardening.cis_ubuntu_2204` in step 3, for a Debian 12 host use `dtvlinux.cis_hardening.cis_debian_12`, and for a Debian 13 host use `dtvlinux.cis_hardening.cis_debian_13`.

### 1. Install the collection on your control node

```shell
ansible-galaxy collection install dtvlinux.cis_hardening
```

### 2. Create `inventory.ini`

It lists the hosts to harden. Replace the address and user name with your own:

```ini
[ubuntu]
192.0.2.10 ansible_user=admin
```

### 3. Create `harden.yml`

```yaml
- name: Harden Ubuntu 24.04 hosts
  hosts: ubuntu
  become: true
  tasks:
    - name: Apply CIS Ubuntu 24.04
      ansible.builtin.include_role:
        name: dtvlinux.cis_hardening.cis_ubuntu_2404
      vars:
        cis_level: 1
        cis_report_dir: reports
```

`cis_level: 1` selects the Level 1 rules. `cis_report_dir: reports` writes the report files to a `reports` folder next to `harden.yml`.

### 4. Check that Ansible can reach the host

```shell
ansible -i inventory.ini ubuntu -m ansible.builtin.ping
```

Add `--ask-become-pass` to the `ansible-playbook` commands if sudo on the host asks for a password.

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

## Before you run it

Some rules change how you can log in. Applied to the wrong host, they can lock you out. Run audit mode first, and before you apply:

- Use a test host first.
- Make sure you can reach the host's console without the network, for example through your cloud provider's console or your hypervisor. If SSH stops working, the console is how you get back in.
- Keep one SSH session open while you test. A change that affects new logins does not end a session that is already open.

The rules that need the most care:

- Lockout check: before it changes anything, the role stops if a rule that is turned on would lock out the account Ansible connects as. The rules are 5.4.2.7, 5.1.20, 5.1.4, 5.2.4 and 5.2.5.
- sudo: rule 5.2.5 is Level 1, so the default level removes `!authenticate` from the sudo configuration. Rule 5.2.4 (Level 2) removes `NOPASSWD` tags. A key-only account with no usable password loses sudo.
- Firewall: the ufw rules allow only the SSH ports in. At Level 2 they also block outgoing traffic that is not on the allow list.
- Password aging and account locks: an account is locked for 15 minutes after 5 failed password attempts.
- auditd (Level 2): with the defaults, a full audit log disk puts the host into single-user mode.

The role documentation has the full text, with what to do for each, under [Before you run it](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2404/).

## Reading the report

At the end of every run the role prints a summary and one line for each rule that failed, changed or needs a manual check, followed by any warnings. If you set `cis_report_dir`, the full report for every rule is also written to `cis_report_<host>.json` and `cis_report_<host>.csv`.

Each rule has one status: `passed`, `changed`, `failed`, `manual` or `skipped`. In audit mode, `failed` means the host does not meet the rule. `manual` means the role needs a value from you or asks you to review something.

The role documentation explains each status and what to do under [Reading the report](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2404/).

## Installation

Install from Ansible Galaxy:

```shell
ansible-galaxy collection install dtvlinux.cis_hardening
```

You can also list it in a `requirements.yml` file and run `ansible-galaxy collection install -r requirements.yml`:

```yaml
collections:
  - name: dtvlinux.cis_hardening
```

A collection installed from Galaxy is not upgraded when you upgrade Ansible. To install the latest version:

```shell
ansible-galaxy collection install dtvlinux.cis_hardening --upgrade
```

To install a specific version, for example 1.1.0:

```shell
ansible-galaxy collection install dtvlinux.cis_hardening:==1.1.0
```

See [Using Ansible collections](https://docs.ansible.com/ansible/latest/user_guide/collections_using.html) for more details.

## Content

- `cis_ubuntu_2404`: the role that checks and hardens Ubuntu 24.04 LTS hosts against the CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0. The [role documentation](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2404/) lists every variable.
- `cis_ubuntu_2604`: the role that checks and hardens Ubuntu 26.04 LTS hosts against the CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0. Most toggles have the same names as the `cis_ubuntu_2404` toggles. The [role documentation](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2604/) lists every variable.
- `cis_ubuntu_2204`: the role that checks and hardens Ubuntu 22.04 LTS hosts against the CIS Ubuntu Linux 22.04 LTS Benchmark v3.0.0. The [role documentation](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2204/) lists every variable.
- `cis_debian_12`: the role that checks and hardens Debian 12 hosts against the CIS Debian Linux 12 Benchmark v2.0.0. Its toggles have the same names as the `cis_ubuntu_2404` toggles, because the two benchmarks have the same rules. The [role documentation](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_debian_12/) lists every variable.
- `cis_debian_13`: the role that checks and hardens Debian 13 hosts against the CIS Debian Linux 13 Benchmark v1.1.0. Rules that are the same as in the Debian 12 benchmark keep the `cis_debian_12` toggle names, so your variables carry over. The [role documentation](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_debian_13/) lists every variable.
- `cis_el9`: the role for Rocky Linux 9 and the CIS Rocky Linux 9 Benchmark v3.0.1. It checks and applies the rules in section 1 (initial setup), section 2 (services), section 3 (network) and section 4 (host based firewall). The rules in sections 5 to 7 have no tasks in this version and are reported as skipped. It stops on any system other than Rocky Linux 9.
- `cis_common`: code that the operating system roles share. You do not run it yourself.
- `apparmor_mode`: a module that sets every AppArmor profile in `/etc/apparmor.d/` to enforce mode or complain mode. The Ubuntu and Debian roles use it. See the [module documentation](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/module/apparmor_mode/).
- `sudoers_passwordless`: a module that finds sudo settings which let a user run commands without typing a password (the `NOPASSWD` tag and the `!authenticate` option) and removes them. Users and groups you list are skipped. The module checks each changed file with `visudo`, the sudo syntax checker, and restores the files if a change fails. The Ubuntu and Debian roles use it for rules 5.2.4 and 5.2.5.

## Main settings

- `cis_level` (default `1`): `1` or `2`. Level 1 is the baseline. Level 2 adds stricter rules that can reduce functionality, and includes every Level 1 rule. Set `2` when your security policy asks for it.
- `cis_profile` (default `auto`): `auto`, `server` or `workstation`. Some rules differ for servers and desktops. `auto` picks `workstation` when a desktop package is installed (on Ubuntu `ubuntu-desktop`, `gdm3` or `ubuntu-session`, on Debian `task-desktop`, `gdm3` or `gnome-session`), otherwise `server`. Set it yourself if `auto` picks the wrong one.
- `cis_audit_only` (default `false`): when `true`, the role only checks and reports. Nothing on the host changes. Running `ansible-playbook` with `--check` does the same.
- `cis_report_dir` (default empty): a folder on the control node where the role writes the report as JSON and CSV files, one pair per host. When empty, the report appears only in the play output. A relative path starts from the folder that holds the playbook. For example `reports` in `playbooks/harden.yml` writes to `playbooks/reports`. Use an absolute path to write somewhere else.
- `cis_skip_rules_in_use` (default `true`): some rules block a kernel module (a driver or filesystem type). Blocking a module that the host still uses can break software or stop the host booting. For example, snapd uses squashfs. When `true`, the role skips those rules and the report shows them as skipped with the reason. When `false`, the role applies them and the report shows a warning. The role always skips the `fat` module when the host uses it for its boot partition, because blocking it can stop the host booting.

Every rule has a toggle: a variable that turns that rule on or off. The name says what the rule does, for example `cis_disable_cramfs` or `cis_remove_telnet_client`. If you do not set a toggle, `cis_level` and `cis_profile` decide whether the rule runs. Set it to `true` to always run the rule, or to `false` to never run it. The role documentation for [cis_ubuntu_2604](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2604/), [cis_ubuntu_2404](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2404/), [cis_debian_12](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_debian_12/), [cis_debian_13](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_debian_13/) and [cis_ubuntu_2204](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2204/) lists every toggle with its CIS ID and level.

## Glossary

| Term | Meaning |
|---|---|
| CIS | Center for Internet Security, the non-profit that publishes the benchmark. |
| Benchmark | A CIS security settings guide for one operating system. This collection follows the CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0, the CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0, the CIS Ubuntu Linux 22.04 LTS Benchmark v3.0.0, the CIS Debian Linux 12 Benchmark v2.0.0 and the CIS Debian Linux 13 Benchmark v1.1.0. |
| Rule | One item in the benchmark, with an ID such as 5.1.20. |
| Level 1 and Level 2 | Level 1 is the baseline. Level 2 adds stricter rules that can reduce functionality and includes all of Level 1. |
| Profile | Server or Workstation. Some rules differ for each. |
| Toggle | A variable that turns one rule on or off, such as `cis_disable_cramfs`. |
| Audit mode | The role checks and reports. It changes nothing. |
| Apply mode | The role changes the host to meet the rules, then reports. The report calls this an "enforce" run. |
| Idempotent | Safe to run again. A second run changes nothing if the host already meets the rules. |
| Control node | The computer you run Ansible from. |
| Managed host | A host that Ansible logs in to and changes. |
| Drop-in file | A small extra settings file in a `.d` directory, such as `/etc/ssh/sshd_config.d/`. The service reads it together with its main file, so the main file stays unchanged. |
| PAM | Pluggable Authentication Modules, the Linux system that checks logins and passwords. |
| ufw | Uncomplicated Firewall, the Ubuntu firewall tool. |
| AppArmor | A Linux system that limits what each program is allowed to do. |
| auditd | The Linux audit service. It records security events to a log. |
| AIDE | A tool that records the state of files so that later changes can be found. |
| sudo | A command that runs another command with administrator rights. |
| NOPASSWD | A sudo setting that lets a user run commands without typing a password. |
| chage | The command that sets password aging for an account. |
| Single-user mode | A minimal maintenance mode with no network login. |
| Kernel module | A driver or filesystem type that the Linux kernel can load. |
| Console | A way to log in to a host without the network, such as a cloud provider's console. |
| sshd | The SSH server program on a host. It accepts SSH logins. |
| nologin | A shell setting that stops an account from logging in. |
| GRUB | The bootloader that starts Ubuntu. |
| journald | The systemd journal, the service that collects system logs. |
| rsyslog | A log service that writes system logs to files and can send them to another host. |

## Release notes

The [changelog](https://github.com/dtvlinux/ansible-collection-cis-hardening/blob/main/CHANGELOG.rst) lists what changed in each release.

## Trademarks

CIS® and CIS Benchmarks™ are registered trademarks of the Center for Internet Security, Inc. This project is an independent implementation and is not affiliated with, endorsed by, or certified by the Center for Internet Security.

## License

GNU General Public License v3.0 or later. The [full license text](https://www.gnu.org/licenses/gpl-3.0.txt) is on gnu.org.

## Support the project

If this collection is useful to you, you can [donate](https://donate.dtvlinux.com).

Voluntary donations help cover general hobby maintenance costs and do not constitute commercial licensing, paid features, or commercial support.
