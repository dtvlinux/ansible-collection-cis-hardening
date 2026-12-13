# cis_common

You do not run this role yourself. It holds the code that every operating system role in this collection shares. Use an operating system role instead, such as `cis_ubuntu_2404`. If you run `cis_common` directly, it stops with a message that tells you to do that.

The operating system roles use it to:

- Decide which rules run. It reads `cis_level`, `cis_profile` and each rule's toggle (the variable that turns one rule on or off).
- Record the result of every rule and print the report at the end of the run. It can also write the report to JSON and CSV files.
- Do common jobs: block kernel modules, set mount options, install or remove packages (with apt on Debian and Ubuntu, with dnf on Enterprise Linux), enable or disable services, set kernel parameters (sysctl) and set file owners and permissions.

## Settings

These settings apply to every rule. You set them in your playbook or inventory when you use an operating system role. Each one is described, with its default, in the "General settings" table of the [cis_ubuntu_2404 role documentation](https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2404/).

`cis_level`, `cis_profile`, `cis_audit_only`, `cis_continue_on_error`, `cis_fail_on_error`, `cis_audit_fail_on_noncompliance`, `cis_allow_connection_lockout`, `cis_skip_rules_in_use`, `cis_allow_containers`, `cis_report_dir` and `cis_report_formats`.

## Requirements

- ansible-core 2.17 or later

This is a hobby project. Support is best effort only, through the [contact page](https://dtvlinux.com/contact). You use this collection at your own risk. See the [GPL no-warranty terms](https://www.gnu.org/licenses/gpl-3.0.txt).
