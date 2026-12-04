# cis_common

Shared helper tasks used by the OS roles in this collection. Do not apply this role on its own; running it directly fails with a message to use an OS role such as ``cis_ubuntu_2404``.

The OS roles import task files from this role for:

- Pre-flight, which works out whether each rule is on from ``cis_level``, ``cis_profile`` and the rule toggle
- Recording each result and writing the end-of-run report (play output, and optional JSON and CSV files)
- Reusable work on kernel modules, mount options, packages, services, sysctl and file access

The general settings live in this role's defaults: ``cis_level``, ``cis_profile``, ``cis_audit_only``, ``cis_continue_on_error``, ``cis_fail_on_error``, ``cis_audit_fail_on_noncompliance``, ``cis_allow_connection_lockout``, ``cis_skip_rules_in_use``, ``cis_report_dir`` and ``cis_report_formats``. Set them when you apply an OS role. They are documented in the [cis_ubuntu_2404 role documentation](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2404/).

## Requirements

- ansible-core 2.17 or later

This is a hobby project and comes with no support. You can use the [contact page](https://dtvlinux.com/contact); the maintainer will respond on a best-efforts basis only. Anyone who uses this collection does so at their own risk. See the [GPL no-warranty terms](https://www.gnu.org/licenses/gpl-3.0.txt).
