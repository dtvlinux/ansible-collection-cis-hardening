# cis_el9

This role checks a Rocky Linux 9 host against the CIS Rocky Linux 9 Benchmark v3.0.1. CIS is the Center for Internet Security. A benchmark is its security settings guide for one operating system. Each item in the guide is a rule with an ID such as 5.1.20.

The role has the rule list for the whole benchmark: 352 rules, with one toggle for each (367 toggles, because a few rules cover several items). It has no tasks that check or change a rule. A run checks that the host is Rocky Linux 9, works out which rules are on, and writes the report. Every rule that is on is reported as `skipped` with the detail `no result, the task did not run`. Nothing on the host is changed.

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

At the moment no rule has a task, so a run reports every rule that is on as `skipped` and the rest as `skipped` with the reason they are off.

The `type` field in the JSON and CSV files is the assessment type the benchmark gives the rule, `automated` or `manual`. The `status` field is the result of this run.

## Audit mode

Audit mode reads the host and reports. It changes nothing. Start it with `cis_audit_only: true`, or run `ansible-playbook` with `--check`. The default is apply mode, which is meant to change the host to match the rules.

Because this role has no rule tasks, both modes report the same way and neither changes anything. Two settings behave differently from what you might expect:

- With `cis_audit_only: true` and `cis_audit_fail_on_noncompliance: true` the play ends as failed. The role checked no rule, so it cannot say the host is compliant.
- In any other run the role shows a warning that no rule was checked.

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
| `cis_skip_rules_in_use` | `true` | Rules that block a kernel module (a driver or filesystem type) skip a module that the host still uses. `false` applies them and shows a warning. |
| `cis_allow_containers` | `false` | The role stops at the start when the host is a container, because a container shares the kernel of the host that runs it. `true` runs the role anyway and shows a warning. |
| `cis_report_dir` | `""` (empty) | A folder on the control node for the report files. Empty means no files. A relative path starts from the folder that holds the playbook. An absolute path is used as written. |
| `cis_report_formats` | `[json, csv]` | The file formats written to `cis_report_dir`. |

## Rule toggles

Every rule has a toggle: a variable that turns that rule on or off. If you do not set a toggle, `cis_level` and `cis_profile` decide whether the rule is on. Set it to `true` to always turn the rule on, or to `false` to turn it off.

The name says what the rule is about, for example `cis_disable_cramfs` for rule 1.1.1.1. A rule that is the same in the Ubuntu and Debian roles has the same toggle name there.

`defaults/main.yml` in this role lists every toggle with its CIS ID and title, one per rule. The same list, with each toggle's description, is in the role's `meta/argument_specs.yml` and in the role documentation on Galaxy.
