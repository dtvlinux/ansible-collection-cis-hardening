# DTV Linux CIS Hardening

> This collection is under development as a side project for some fun.

## Description

An Ansible collection that provides automated security hardening for Linux systems, based on official CIS Benchmarks.

## Requirements

- Python:
  - The Python interpreter version must meet Ansible Core's requirements.
- Ansible Core:
  - ansible-core 2.17 or later

## Installation

Before using this collection, you need to install it with the Ansible Galaxy command-line tool:

```shell
ansible-galaxy collection install dtvlinux.cis_hardening
```

You can also include it in a requirements.yml file and install it with ansible-galaxy collection install -r requirements.yml, using the format:

```yaml
collections:
  - name: dtvlinux.cis_hardening
```

If you install any collections from Ansible Galaxy, they will not be upgraded automatically when you upgrade the Ansible package.
To upgrade the collection to the latest available version, run the following command:

```shell
ansible-galaxy collection install dtvlinux.cis_hardening --upgrade
```

You can also install a specific version of the collection, for example, if you need to downgrade when something is broken in the latest version. Use the following syntax to install version 0.11.0:

```shell
ansible-galaxy collection install dtvlinux.cis_hardening:==0.11.0
```

See [using Ansible collections](https://docs.ansible.com/ansible/devel/user_guide/collections_using.html) for more details.

## Use Cases

This collection should be used for anyone wishing to harden systems to improve security posture.

Ideally hardening is performed during the provisioning stage of a system, where there would be no impact to end users. Following the initial run, the systems desired state can then be enforced on your chosen schedule.

The roles and modules in this collection can be used on systems that are in use, but keep in mind that you should:

1. Never deploy this collection to production systems without prior testing against non-production systems.
2. Ensure that multiple teams are involved in said testing to provide feedback on any issues in their areas of responsibility.
3. The above two points apply even when updating individual variable values. You must confirm the impact of a change.
4. Always have a working backup, restore and disaster recovery process in place and confirmed as working.

Certain hardening tasks restart services and will affect availability. Every rule can be turned on or off with its own variable. Run in audit mode first to see what would change.

## Roles

- ``cis_ubuntu_2404``: CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0. See the [role README](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2404/) for every variable.
- ``cis_common``: shared tasks used by the OS roles. It is not run on its own.

## Usage

```yaml
- name: Harden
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

- ``cis_level``: 1 or 2.
- ``cis_profile``: ``auto``, ``server`` or ``workstation``.
- ``cis_audit_only``: report only, nothing is changed. Running with ``--check`` does the same.
- ``cis_report_dir``: directory on the controller for the JSON and CSV report files.
- ``cis_skip_rules_in_use``: skip a kernel module rule when the module is in use (for example squashfs with snapd). By default the rule is applied and the report shows a warning. The fat module is always skipped when a fat filesystem is used for an EFI system partition (/boot/efi, /efi or /boot/firmware), including a vfat fstab entry that is not mounted.

Each rule has a toggle named after what it does, for example ``cis_disable_cramfs`` or ``cis_remove_telnet_client``. Leave it unset to follow ``cis_level`` and ``cis_profile``, or set it to ``true`` or ``false``.

At the end of a run the role shows a report with the status of each rule: passed, changed, failed, manual or skipped. A failed rule does not stop the other rules. The play fails at the end if any rule failed.

Version 0.13.0 renamed all variables. Variables from 0.12.x and older are ignored with a warning. The [role README](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2404/) has a table of old and new names.

## Testing

ansible-core versions tested:

- ansible-core 2.17
- ansible-core 2.18
- ansible-core 2.19
- ansible-core 2.20
- ansible-core 2.21
- ansible-core 2.22

Molecule tests the ``cis_ubuntu_2404`` role on a local Ubuntu 24.04 QEMU/KVM cloud image (BIOS boot). It audits the fresh VM, converges, checks idempotence, then checks the host, the report files and a second audit:

```shell
molecule test
```

``molecule/scripts/run-molecule-vm.sh`` starts the VM with KVM via ``sudo -n``. Without working KVM, set ``MOLECULE_QEMU_ACCEL=tcg``; the VM then runs in software emulation, which is several times slower. SSH is on ``127.0.0.1``, port 2230 or higher. Set ``MOLECULE_SSH_PORT`` (default 2230) and ``MOLECULE_VM_NAME`` (default ``ubuntu-2404``) to run a second test at the same time, for example ``MOLECULE_SSH_PORT=2240 MOLECULE_VM_NAME=ubuntu-2404-qa``. Start is refused when a VM with the same name runs or the port is in use. Images and overlays are stored under ``${MOLECULE_VMS_DIR:-/workspace/molecule-vms}``. Set ``MOLECULE_VMS_DIR`` to change the work directory. Set ``ANSIBLE_COLLECTIONS_PATH`` so it includes this collection, ``ansible.posix`` and ``community.general``. The VM is not started unless ``MemAvailable`` is at least the VM memory plus 700 MiB.

The scenario is Ubuntu 24.04, BIOS only. Last run: 1 December 2026, idempotent on the second converge (``changed=0``). The fat module is skipped when a fat filesystem is used for an EFI system partition.

## Support

This is a hobby project and comes with no support. You can use the [contact page](https://dtvlinux.com/contact); the maintainer will respond on a best-efforts basis only. Anyone who uses this collection does so at their own risk. See the [GPL no-warranty terms](https://www.gnu.org/licenses/gpl-3.0.txt).

[Donate](https://donate.dtvlinux.com)

## Release Notes and Roadmap

See CHANGELOG.rst in the collection for more details.

## Related Information

This document was written using the following [template](https://access.redhat.com/articles/7068606).

- [Ansible user guide](https://docs.ansible.com/projects/ansible/devel/user_guide/index.html)
- [Ansible developer guide](https://docs.ansible.com/projects/ansible/devel/dev_guide/index.html)
- [Ansible collections requirements](https://docs.ansible.com/projects/ansible/devel/community/collection_contributors/collection_requirements.html)
- [Ansible community Code of Conduct](https://docs.ansible.com/projects/ansible/devel/community/code_of_conduct.html)
- [The Bullhorn (the Ansible contributor newsletter)](https://docs.ansible.com/projects/ansible/devel/community/communication.html#the-bullhorn)
- [Important announcements for maintainers](https://github.com/ansible-collections/news-for-maintainers)

## License Information

GNU General Public License v3.0 or later.

See [COPYING](https://www.gnu.org/licenses/gpl-3.0.txt) to see the full text.
