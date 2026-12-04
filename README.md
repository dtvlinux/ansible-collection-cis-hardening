# dtvlinux.cis_hardening

Ansible roles that apply or audit CIS Benchmark hardening on Linux. This release includes a role for the CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0.

This is a hobby project and comes with no support. You can use the [contact page](https://dtvlinux.com/contact); the maintainer will respond on a best-efforts basis only. Anyone who uses this collection does so at their own risk. See the [GPL no-warranty terms](https://www.gnu.org/licenses/gpl-3.0.txt).

## Supported platforms

- Ubuntu 24.04 LTS (noble), against the CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0

Further OS roles are planned. They are not in this release.

## Requirements

- ansible-core 2.17 or later
- The ``ansible.posix`` (>= 1.5.4) and ``community.general`` (>= 8.0.0) collections. Galaxy installs these as dependencies of this collection.
- Privilege escalation (``become: true``)

## Installation

Install from Ansible Galaxy:

```shell
ansible-galaxy collection install dtvlinux.cis_hardening
```

You can also list it in a ``requirements.yml`` file and run ``ansible-galaxy collection install -r requirements.yml``:

```yaml
collections:
  - name: dtvlinux.cis_hardening
```

A collection installed from Galaxy is not upgraded when you upgrade Ansible. To install the latest version:

```shell
ansible-galaxy collection install dtvlinux.cis_hardening --upgrade
```

To install a specific version, for example 0.17.0:

```shell
ansible-galaxy collection install dtvlinux.cis_hardening:==0.17.0
```

See [Using Ansible collections](https://docs.ansible.com/ansible/latest/user_guide/collections_using.html) for more details.

## Content

- ``cis_ubuntu_2404``: applies or audits the CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0. See the [role documentation](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2404/) for every variable.
- ``cis_common``: shared tasks used by the OS roles. It is not run on its own.
- ``apparmor_mode``: sets every AppArmor profile in ``/etc/apparmor.d/`` to enforce or complain mode. The Ubuntu 24.04 role uses this module. See the [module documentation](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/module/apparmor_mode/).
- ``sudoers_passwordless``: removes NOPASSWD tags and !authenticate settings from the sudoers files, except for exempt users and groups, checks each file with visudo and puts the files back if a change fails. The Ubuntu 24.04 role uses this module for rules 5.2.4 and 5.2.5.

## Usage

```yaml
- name: Harden Ubuntu 24.04 hosts
  hosts: all
  become: true
  tasks:
    - name: Apply CIS Ubuntu 24.04
      ansible.builtin.include_role:
        name: dtvlinux.cis_hardening.cis_ubuntu_2404
      vars:
        cis_level: 1
        cis_report_dir: reports
```

Main settings:

- ``cis_level``: 1 or 2. Level 2 includes level 1.
- ``cis_profile``: ``auto``, ``server`` or ``workstation``. ``auto`` selects workstation when a desktop package is installed, otherwise server.
- ``cis_audit_only``: report only; nothing on the host is changed. Running with ``--check`` does the same.
- ``cis_report_dir``: directory on the controller for the JSON and CSV report files. Empty means the report is only shown in the play output. A relative path is resolved against the directory of the playbook, so ``reports`` in ``playbooks/harden.yml`` writes to ``playbooks/reports``. Use ``"{{ playbook_dir }}/../reports"`` or an absolute path to write somewhere else.
- ``cis_skip_rules_in_use``: skip a kernel module rule when the module is in use (for example squashfs with snapd). When false, the rule is applied and the report shows a warning. The fat module is always skipped when a fat filesystem is used for an EFI system partition (``/boot/efi``, ``/efi`` or ``/boot/firmware``), including a vfat fstab entry that is not mounted.

Each rule has a toggle named after what it does, for example ``cis_disable_cramfs`` or ``cis_remove_telnet_client``. Leave it unset to follow ``cis_level`` and ``cis_profile``, or set it to ``true`` or ``false``.

Some rules restart services. Test on a non-production host before you use this in production. A failed rule is recorded and the other rules continue; the play fails at the end if any rule failed. Before any change, the role stops if a rule that is on would lock out the account Ansible connects as, unless you set ``cis_allow_connection_lockout: true``.

Variable names changed in 0.13.0. Names from 0.12.x and earlier are ignored with a warning. The role documentation has a table of old and new names.

## Release notes

See CHANGELOG.rst in the collection.

## License

GNU General Public License v3.0 or later.

See [LICENSE](https://www.gnu.org/licenses/gpl-3.0.txt) for the full text.

[Donate](https://donate.dtvlinux.com)
