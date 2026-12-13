# cis_el9

This role checks a Rocky Linux 9 host against the CIS Rocky Linux 9 Benchmark v3.0.1. CIS is the Center for Internet Security. A benchmark is its security settings guide for one operating system. Each item in the guide is a rule with an ID such as 5.1.20.

This role is in development. It has the full rule list, the toggles and the report, but no rule tasks yet. A run checks the platform, works out which rules are on and writes the report. Every rule that is on is reported as skipped with the detail `no result, the task did not run`. Nothing on the host is changed. The rule tasks are added section by section.

This is a hobby project. Support is best effort only, through the [contact page](https://dtvlinux.com/contact). You use this role at your own risk. See the [GPL no-warranty terms](https://www.gnu.org/licenses/gpl-3.0.txt).

## Supported distributions

| Distribution | Benchmark | Version |
|---|---|---|
| Rocky Linux 9 | CIS Rocky Linux 9 Benchmark | v3.0.1 |

The role stops at the start on any other system, before it changes anything. To run it on another Enterprise Linux 9 system, such as CentOS Stream 9, set `cis_allow_unsupported_distribution: true`. The role then shows a warning, and the report names the CIS Red Hat Enterprise Linux 9 Benchmark v3.0.1. The results on those systems have not been tested. Systems that are not Enterprise Linux 9 are always refused.

## Requirements

- A control node: the computer you run Ansible from. It needs ansible-core 2.17 or later.
- One or more managed hosts running Rocky Linux 9.
- An SSH login on each managed host for an account that can use sudo. The play sets `become: true`, which makes Ansible run its tasks as root through sudo.

## Example playbook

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

## Settings

The general settings (`cis_level`, `cis_profile`, `cis_audit_only`, `cis_report_dir` and the others) work as in the other roles in this collection. `cis_profile: auto` picks `workstation` when the package `gdm`, `gnome-shell` or `gnome-session` is installed, otherwise `server`.

| Variable | Default | What it does |
|---|---|---|
| `cis_allow_unsupported_distribution` | `false` | Run on an Enterprise Linux 9 system that is not in the table above, with a warning. |

## Rule toggles

Every rule has a toggle: a variable that turns that rule on or off. If you do not set a toggle, `cis_level` and `cis_profile` decide whether the rule runs. Set it to `true` to always run the rule, or to `false` to never run it. Where a rule is the same as one in the Ubuntu and Debian roles, the toggle has the same name, for example `cis_disable_cramfs`.

`defaults/main.yml` and the role documentation list every toggle with its CIS ID and title.
