=====================================
dtvlinux.cis\_hardening Release Notes
=====================================

.. contents:: Topics

v1.1.0
======

Release Summary
---------------

1.1.0 adds roles for Ubuntu 26.04 LTS, Ubuntu 22.04 LTS, Debian 12 and Debian 13, and includes fixes and documentation changes since 1.0.1.

Minor Changes
-------------

- cis_common - shorter runs. A path that several rules check (for example the audit log mode, owner and group rules) is checked and set once, apt only runs for package rules that are not compliant yet or that ask for the latest version, modprobe lines that are already right are not written again, and the group list is read once. Each rule keeps its own report row.
- cis_debian_12 - CIS 1.7.7 (``cis_disable_xwayland``) now sets ``WaylandEnable=false`` in ``/etc/gdm3/daemon.conf``, the GDM configuration file that Debian 12's gdm3 package ships and reads. It looked for ``/etc/gdm3/custom.conf``, which Debian 12 does not have, and reported the rule as manual.
- cis_debian_12 - ``dconf update`` runs with umask 022, and a task sets the compiled dconf databases in ``/etc/dconf/db`` to mode 0644 on every run, so the GDM login screen (user ``Debian-gdm``) and desktop users can read them even when the CIS umask (027) applies.
- cis_debian_12 - new role that audits and applies the CIS Debian Linux 12 Benchmark v2.0.0 on Debian 12 (bookworm) hosts.
- cis_debian_12 - the GDM login screen profile ``/etc/dconf/profile/gdm`` written for CIS 1.7.1 and 1.7.2 now keeps Debian's ``file-db:/var/lib/gdm3/greeter-dconf-defaults`` line. It pointed at ``/usr/share/gdm/greeter-dconf-defaults``, an older compiled copy without Debian's own greeter settings, such as Debian's login screen logo.
- cis_debian_13 - new role that audits and applies the CIS Debian Linux 13 Benchmark v1.1.0 on Debian 13 (trixie) hosts, including hosts that use only sudo-rs.
- cis_ubuntu_2204 - new role that audits and applies the CIS Ubuntu Linux 22.04 LTS Benchmark v3.0.0 on Ubuntu 22.04 LTS hosts.
- cis_ubuntu_2204, cis_ubuntu_2404 - ``cis_skip_rules_in_use`` now defaults to ``true``. A kernel module rule is skipped when the host still uses the module (for example squashfs with snapd, or ext4 on ``/``), and the report shows it as skipped with the reason. Set ``cis_skip_rules_in_use`` to ``false`` to block those modules anyway.
- cis_ubuntu_2204, cis_ubuntu_2404 - the audit log, audit configuration and audit tools mode, owner and group rules now each set only their own setting, so turning one of them off leaves that setting unchanged. Before, each of these rules set the mode, owner and group together.
- cis_ubuntu_2204, cis_ubuntu_2404 - the role now stops at the start, before it runs any rule or changes anything, when the host is a container (for example LXC, LXD, Docker or Podman). Set ``cis_allow_containers`` to ``true`` to run it on a container anyway.
- cis_ubuntu_2604 - new role that audits and applies the CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0 on Ubuntu 26.04 LTS hosts.
- sudoers_passwordless - new ``visudo`` option that sets the sudo syntax checker, for example ``visudo-rs`` on a host that uses sudo-rs.

Bugfixes
--------

- cis_ubuntu_2204, cis_ubuntu_2404 - CIS 5.1.3 (``cis_set_ssh_public_key_permissions``) now sets the SSH public host key files. It acted on the private host key files instead, because both rules use /etc/ssh and the file list was matched by directory only.
- cis_ubuntu_2204, cis_ubuntu_2404 - CIS 6.2.1.3 (``cis_enable_audit_at_boot``) and 6.2.1.4 (``cis_set_audit_backlog_limit``) checked every ``linux`` line in ``grub.cfg``, including the ``linux16`` memtest86+ entry that a desktop install adds. That entry never gets the audit parameters, so both rules reported changed on every run. They now check only the kernel boot entries.
- cis_ubuntu_2204, cis_ubuntu_2404 - ``dconf update`` ran under the hardened umask (027), so the compiled ``/etc/dconf/db/gdm`` and ``/etc/dconf/db/local`` databases were mode 0640. The GDM login screen (user ``gdm``) and desktop users could not read them, so the login banner, the hidden user list and the screen lock and media settings were not applied. The handler now compiles with umask 022 and keeps the databases mode 0644. A task now also sets existing compiled databases to mode 0644 on every run, and reports it for the GDM dconf rules.
- cis_ubuntu_2404 - the check for files without an owner or group (7.1.12) now leaves out ``/var/lib/private`` by default, where systemd keeps the files of DynamicUser services. Set ``cis_unowned_files_exclude_paths`` to change the list.
- cis_ubuntu_2404, cis_ubuntu_2204 - CIS 6.1.3.1 (``cis_set_logfile_access``) now also sets the access of /var/log/aide/aideinit.log and /var/log/aide/aideinit.errors in the same run. aideinit writes them at mode 0644 after the log file access rule has run, so before a second run was needed to fix them.

v1.0.1
======

Release Summary
---------------

1.0.1 fixes the home directory rules 7.1.11 and 7.2.9, which could leave a home directory with the sticky bit set (drwxr-x--T). It also points the collection homepage and documentation links to dtvlinux.com.

Bugfixes
--------

- cis_ubuntu_2404 - 7.1.11 (cis_secure_world_writable) no longer adds the sticky bit to the home directory of a user who can log in while 7.2.9 (cis_set_home_directories) is on. Before, a home at 0777 ended at 0750 with the sticky bit set (drwxr-x--T). Files and directories inside a home are still checked, and nothing changes when cis_set_home_directories is off.
- cis_ubuntu_2404 - 7.2.9 (cis_set_home_directories) now also clears the sticky bit on a home directory, so a home at 1777 or 1750 ends at 0750. An audit run reports a home with the sticky bit as not compliant.

v1.0.0
======

Release Summary
---------------

1.0.0 is the first stable release of the collection. The cis_ubuntu_2404 role checks and hardens Ubuntu 24.04 LTS hosts against the CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0. It replaces the earlier 0.x pre-releases, which you should no longer use. There is no migration guide from 0.x.

Removed Features (previously deprecated)
----------------------------------------

- cis_ubuntu_2404 - removed the warning for the variable names from 0.12.x and earlier, which were renamed in 0.15.0. The role has ignored those names since then, so a playbook that still sets one now runs with the default for that setting and shows no warning. Use the current names, for example cis_level. The report no longer has a legacy_vars field.

Bugfixes
--------

- cis_common - when checking file permissions, lists of single files such as /etc/passwd and /etc/shadow for 7.1.1 to 7.1.10 no longer print a skipped line for each file.
- cis_ubuntu_2404 - the 5.2.2, 5.2.3, 5.2.6 and 5.2.7 sudo tasks are no longer printed as skipped near the end of a run, and a host without gdm3 no longer prints the GNOME Display Manager (1.7) apply tasks as skipped. The rules were already applied and reported correctly, only the task output was misleading.
- cis_ubuntu_2404 - the GDM login banner (1.7.1) and user list (1.7.2) settings are now locked so users cannot override them, as the benchmark requires. The settings are also written to the local dconf database, where the benchmark puts them. The new toggles are cis_lock_gdm_banner and cis_lock_gdm_user_list.
- cis_ubuntu_2404 - the screen lock and media automount and autorun settings (1.7.3 to 1.7.5) now use the dconf user profile the benchmark specifies, so they take effect for user sessions. Before, they were written to a profile named local that nothing reads. The old /etc/dconf/profile/local file is no longer written and can be deleted.

v0.17.2
=======

Release Summary
---------------

The collection and role README Quick start examples now start their fenced code blocks at column 0, so Ansible Galaxy renders them as code blocks instead of inline text. For 6.2.4.1 Ensure the audit log file directory mode is configured, the role now sets the adm group on /var/log/audit when that group exists. Package report details for state latest now say "install latest" instead of "remove". File access reports now name the fields that would change.

Minor Changes
-------------

- cis_ubuntu_2404 - a file owner, group or mode rule that is not compliant now names the fields that are wrong, for example "would set group", instead of "would set owner, group and mode".

Bugfixes
--------

- Documentation - the collection and role README Quick start examples now start their fenced code blocks at column 0, so Ansible Galaxy renders them as code blocks instead of inline text.
- cis_common - package report details now say "install" for state present, "install latest" for state latest, and "remove" for state absent. Before, any state other than present was reported as "remove", so rules such as 5.3.1.3 (libpam-pwquality) said they would remove the package when they upgraded it.
- cis_ubuntu_2404 - the audit log folder /var/log/audit now gets the adm group, which auditd applies at start, so 6.2.4.1 stays compliant after a reboot. Before, the role set the group to root and the audit failed after the next boot.

v0.17.1
=======

Release Summary
---------------

Audit statuses and details are corrected for several Ubuntu 24.04 rules. 1.6.9 no longer stops the run when the pam_motd rules are off, and 4.1.4 turns ufw on before setting the default outgoing policy to deny. The documentation is rewritten for beginners. Molecule adds Level 2 Workstation and all-off scenarios.

Minor Changes
-------------

- Documentation - the collection README, the role READMEs, the role argument specs, the defaults comments and the module documentation are rewritten for readers new to CIS and Ansible. The READMEs now have a quick start that audits before it applies, a "Before you run it" section on the rules that can lock you out, a guide to reading the report and a glossary.
- Molecule SSH connections send keepalives (ServerAliveInterval=30, ServerAliveCountMax=4) so a hung session fails instead of waiting.
- cis_ubuntu_2404 - Add Molecule scenarios for Level 2 Workstation with every rule at that level on, and for every rule turned off.
- cis_ubuntu_2404 - the lockout check stop message now explains UID_MIN.

Bugfixes
--------

- cis_common - an audit on a host that has no APT package lists now reports a missing package as "would install" and includes the apt error, instead of showing only the apt error.
- cis_common - when a rule must enable a systemd service that is not installed, the rule now fails with a clear detail, for example 6.2.1.2 "auditd is not installed" and 6.3.2 "aide is not installed". Rules that disable a service are unchanged.
- cis_ubuntu_2404 - 1.2.1.1 no longer treats a file that holds only comments, such as the placeholder ``/etc/apt/sources.list``, as a file with package source entries.
- cis_ubuntu_2404 - 1.6.9 no longer stops the run with an error when all of the pam_motd rules (1.6.4 and 1.6.9) are turned off.
- cis_ubuntu_2404 - 2.3.3.3 says "chrony is not installed" when chrony is missing.
- cis_ubuntu_2404 - 4.1.4 now turns ufw on before it sets the default outgoing policy to deny. Before, a Level 2 run could cut the SSH connection to the host part way through the run.
- cis_ubuntu_2404 - 5.3.3.2 no longer warns when /etc/security/pwquality.conf.d does not exist.
- cis_ubuntu_2404 - 5.3.3.2.6 and 5.3.3.2.7 now report passed when the password quality files do not set ``dictcheck=0`` or ``enforcing=0``, including when there are no such files. Before, they reported no result.
- cis_ubuntu_2404 - 6.2.3.30 is reported as manual with "auditd is not installed" when auditd is missing, instead of being skipped.
- cis_ubuntu_2404 - 6.2.4.1 to 6.2.4.3 fail with "auditd is not installed" when auditd is not installed. The benchmark's audit fails in the same case. 6.2.4.4 to 6.2.4.10 are skipped with the same detail.
- cis_ubuntu_2404 - the 6.1.1.1.5 detail names the rotation keys and values, and the 4.1.3 to 4.1.5 details name the ufw default policy.
- cis_ubuntu_2404 - the chrony rules (2.3.3) install chrony when cis_ntp_daemon is chrony and it is missing, also when 2.3.1.1 is off. The report detail now names the package, for example "would install chrony".

v0.17.0
=======

Release Summary
---------------

5.2.4 and 5.2.5 now change sudoers instead of only reporting, and the new sudoers_passwordless module is included. Report details for several rules are more specific, and a few Ubuntu 24.04 rules and settings are improved.

Minor Changes
-------------

- cis_common - a relative ``cis_report_dir`` is now resolved against ``playbook_dir``, so report files land in the same place whichever directory ``ansible-playbook`` is run from. ``~`` is expanded and absolute paths are unchanged.
- cis_ubuntu_2404 - 1.2.1.1 lists each APT source entry without Signed-By with its file, the first 20 and a count, for both one-line ``.list`` entries and deb822 ``.sources`` stanzas. When all entries are signed the detail gives the number of entries and files checked.
- cis_ubuntu_2404 - 1.6.4 writes ``cis_pam_motd_text`` to ``cis_pam_motd_file`` and points pam_motd at that file.
- cis_ubuntu_2404 - 5.2.4 and 5.2.5 now change the sudo configuration instead of only reporting. The role removes the NOPASSWD tag (a setting that lets a user skip the password prompt) and the !authenticate option from /etc/sudoers, from every file in /etc/sudoers.d and from the files they include. Users and groups you list in the new cis_sudo_passwordless_exempt_users and cis_sudo_passwordless_exempt_groups variables keep their settings. 5.2.5 is a Level 1 rule, so the default level now applies it. For 5.2.4 (Level 2) the role removes only the tag, not the whole line as the benchmark's own fix does. A user with a password keeps sudo. A user with no usable password, such as a key-only account, loses it, and the report names each one.
- cis_ubuntu_2404 - add ``cis_journald_rotation`` (6.1.1.1.5). When set, the given rotation values are written to the journald drop-in after the keys and journald.conf value formats are checked. While empty the rule stays manual and the report shows the current values.
- cis_ubuntu_2404 - manual report details now say what to check and name the setting that applies the change, for 5.1.4, 5.1.24, 5.3.3.2.3, 5.4.1.2 and the 6.1 logging rules.
- cis_ubuntu_2404 - the lockout check now also covers 5.2.4 and 5.2.5. Before any change, the run stops if those rules would remove passwordless sudo from the account Ansible connects as and the account is not exempt. A sudo line for a netgroup (``+name``) or a non-Unix group (``%:name``) counts as a possible match. The stop message names each sudo line and says whether an exemption can keep it. ``cis_allow_connection_lockout`` still overrides the stop, and audit runs only warn. The sudo rules run last in the role, after the handlers, so a run that is allowed to remove that access does not lose it part way through.
- cis_ubuntu_2404 - the role documentation has a section on the settings to decide before running, with each one's CIS ID, default and what happens if it is left as it is, and explains the difference between the report ``type`` and ``status`` fields.

Bugfixes
--------

- cis_ubuntu_2404 - 1.2.1.1 no longer flags a deb822 stanza as missing Signed-By when a comment line sits inside the stanza, and skips stanzas with Enabled set to no, false, 0 or off. A source file that cannot be read makes the rule manual instead of being ignored.

New Modules
-----------

- dtvlinux.cis_hardening.sudoers_passwordless - Remove NOPASSWD tags and !authenticate settings from sudoers files.

v0.16.0
=======

Release Summary
---------------

Documentation rewrite for Galaxy. Unused plugins that were still listed on the Docs tab have been removed. The repository became public in this release.

Minor Changes
-------------

- Collection and role documentation rewritten so the Galaxy Docs tab covers only the roles and the ``apparmor_mode`` module.
- The ``apparmor_mode`` module documentation now records ``version_added`` as 0.6.0 and documents check mode and return values.
- galaxy.yml points ``repository`` and ``issues`` at the public GitHub repository. Support remains best-effort through https://dtvlinux.com/contact.

Removed Features (previously deprecated)
----------------------------------------

- The unused ``disable_modules`` and ``dedicated_disk_partition`` modules, and the ``current_mount_options`` and ``dedicated_disk_size`` filters, have been removed. They were deprecated in 0.15.0.

v0.15.0
=======

Release Summary
---------------

This is the first Galaxy release since 0.11.0. Versions 0.12.0 through 0.14.0 were never published to Galaxy, so their changes are included here. The collection now covers the CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0, with audit mode and a per-rule report.

Major Changes
-------------

- New cis_common role with the shared tasks. The OS roles import it, so new OS roles can reuse the rule, report and audit logic.
- cis_ubuntu_2404 - audit mode. Set cis_audit_only (or run with --check) to report without changing the host.
- cis_ubuntu_2404 - end of run report with the status of every rule (passed, changed, failed, manual, skipped). Set cis_report_dir to also write JSON and CSV files on the controller.
- cis_ubuntu_2404 - rules aligned to CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0 for the sections already covered. Each rule keeps its CIS ID and title as metadata.

Minor Changes
-------------

- Added Molecule testing for the ``cis_ubuntu_2404`` role on a local Ubuntu 24.04 QEMU/KVM cloud image (BIOS boot). The scenario lives in ``molecule/default``.
- Documentation and Galaxy metadata now point users at the Galaxy page and https://dtvlinux.com/contact, because the source repository is private.
- Documentation cleanup in the README files. Donation link remains ``https://donate.dtvlinux.com``.
- Molecule scenario runs an audit before converge and checks the report files.
- Removed generated ``MANIFEST.json`` and ``FILES.json`` from the source tree. ``galaxy.yml`` is the collection metadata source of truth.
- The Molecule verifier runs the udf/squashfs and AllowUsers audit checks in one role pass. SSH connections use ControlPersist=300s. The profile_tasks callback is on so a run shows where the time goes.
- The minimum supported ansible-core version is now 2.17.
- ansible-test sanity fixes for module documentation, argument specifications, and Python style. Module behaviour is unchanged.
- cis_common - build the report by grouping rows by toggle once, instead of scanning every row for each rule.
- cis_common - file_access.yml takes patterns to pick files in a directory.
- cis_common - new file_access.yml tasks set owner, group and mode from rule data.
- cis_ubuntu_2404 - 1.2.1.3, 1.2.1.4, 1.2.1.5, 1.2.1.7, 1.2.1.8 and 1.2.1.9 are Level 1 Server and Level 2 Workstation. v2.0.0 lists Level 1 - Server and Level 2 - Server for these rules. The role uses Level 2 for Workstation.
- cis_ubuntu_2404 - 5.4.2.5 is now fixed, not only reported. The toggle is cis_set_root_path. Missing directories, empty entries and "." are removed from PATH in /etc/environment and ENV_SUPATH and ENV_PATH in /etc/login.defs, a profile.d script drops them at root login, and the PATH directories are made root owned and not group or other writable.
- cis_ubuntu_2404 - 7.1.11 writes the full list of changed paths to /var/log/cis_hardening_world_writable_<time>.log and skips Docker and LXD paths.
- cis_ubuntu_2404 - a check before any change stops the run when a rule that is on would lock out the account Ansible connects as (5.4.2.7 nologin, 5.1.20 PermitRootLogin when connecting as root, AllowUsers and AllowGroups that do not cover it). New variable cis_allow_connection_lockout (default false) applies the rules anyway with a warning. Audit runs only warn.
- cis_ubuntu_2404 - a failed rule no longer stops the run. Later rules still run and the play fails at the end (cis_continue_on_error, cis_fail_on_error).
- cis_ubuntu_2404 - argument_specs now has the default for cis_banner_text, cis_gdm_banner_text, cis_sshd_ciphers, cis_sshd_macs, cis_sshd_kex_algorithms, cis_ufw_allow_out, cis_ntp_pools and cis_ntp_servers.
- cis_ubuntu_2404 - cis_auditd_disk_full_action, cis_auditd_disk_error_action, cis_auditd_space_left_action and cis_auditd_admin_space_left_action default to the least disruptive values CIS accepts (single, syslog, email, single). email needs a working MTA or it only logs, single drops the host to single-user mode, and halt is also valid. The values can be overridden, or the rules turned off.
- cis_ubuntu_2404 - cis_sshd_banner_file sets the file for the SSH Banner option.
- cis_ubuntu_2404 - kernel module rules check if the module is in use (for example squashfs with snapd). The report warns, and cis_skip_rules_in_use skips those rules. The fat module is always skipped when a fat filesystem is used for an EFI system partition (/boot/efi, /efi or /boot/firmware), including a vfat fstab entry that is not mounted.
- cis_ubuntu_2404 - manual rules now list what to review (pending updates, listening ports) using built-in modules.
- cis_ubuntu_2404 - new IPv4 and IPv6 kernel parameter rules (3.3.1.1 - 3.3.2.8). Conflicting lines in /etc/ufw/sysctl.conf are set to the CIS value.
- cis_ubuntu_2404 - new cron and at rules (2.4.1.1 - 2.4.2.1).
- cis_ubuntu_2404 - new list cis_password_aging_exclude_users (default empty). Those accounts, the connecting account and root are left out of every 5.4.1 chage change and are reported as a warning, not a failure. The 5.4.1.x rules fail only when other users still need a change.
- cis_ubuntu_2404 - new rule 1.3.1.4 sets kernel.apparmor_restrict_unprivileged_unconfined.
- cis_ubuntu_2404 - new rule 1.7.7 turns off Wayland in GDM so Xwayland is not used.
- cis_ubuntu_2404 - new rules block the atm, can, dccp, rds, sctp and tipc kernel modules (3.2.1 - 3.2.6).
- cis_ubuntu_2404 - new rules for pam_motd, the SSH banner and their file access (1.6.4, 1.6.5, 1.6.9, 1.6.10).
- cis_ubuntu_2404 - new v2.0.0 AIDE rules (6.3.1 - 6.3.3). The AIDE database is built when there is none (cis_aide_init).
- cis_ubuntu_2404 - new v2.0.0 PAM rules (5.3.1.1 - 5.3.3.4.4) using pam-auth-update profiles, faillock.conf and pwquality.conf.d.
- cis_ubuntu_2404 - new v2.0.0 SSH server rules (5.1.1 - 5.1.24) in /etc/ssh/sshd_config.d/00-cis_hardening.conf, with new cis_sshd_* variables.
- cis_ubuntu_2404 - new v2.0.0 auditd rules (6.2.1.1 - 6.2.4.10), including the audit rules in /etc/audit/rules.d and the immutable mode toggle. Kernel parameter changes and rule changes while immutable are reported as needing a reboot.
- cis_ubuntu_2404 - new v2.0.0 local user and group rules (7.2.1 - 7.2.10), including home directories and dot files of users who can log in.
- cis_ubuntu_2404 - new v2.0.0 logging rules (6.1.1.1.1 - 6.1.3.1) for journald, rsyslog and log file access in /var/log.
- cis_ubuntu_2404 - new v2.0.0 password aging, account and user environment rules (5.4.1.1 - 5.4.3.3).
- cis_ubuntu_2404 - new v2.0.0 rules added (1.1.1.9, 1.5.1, 1.5.2, 1.5.5, 1.5.8, 2.1.19).
- cis_ubuntu_2404 - new v2.0.0 rules for APT sources, weak dependencies and APT file access (1.2.1.1 - 1.2.1.9).
- cis_ubuntu_2404 - new v2.0.0 rules for IPv6 status, wireless interfaces and bluetooth (3.1.1 - 3.1.3).
- cis_ubuntu_2404 - new v2.0.0 sudo and su rules (5.2.1 - 5.2.7), with cis_sudo_logfile, cis_sudo_timestamp_timeout and cis_su_group.
- cis_ubuntu_2404 - new v2.0.0 system file rules (7.1.1 - 7.1.13), including world writable files, files without an owner and a setuid and setgid list.
- cis_ubuntu_2404 - new v2.0.0 ufw rules (4.1.1 - 4.1.5). SSH ports from sshd -T are allowed before ufw is enabled.
- cis_ubuntu_2404 - new variables cis_ufw_allow_ssh, cis_ufw_allow_in, cis_ufw_allow_out, cis_ufw_default_incoming and cis_ufw_default_outgoing.
- cis_ubuntu_2404 - new variables for PAM, password aging, TMOUT and umask, and cis_password_aging_existing_users (off by default) to run chage on existing users.
- cis_ubuntu_2404 - role argument specs added.
- cis_ubuntu_2404 - rule IDs, titles and profile levels checked against CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0.
- cis_ubuntu_2404 - the report warns when disk_full_action or admin_space_left_action is single and /var/log/audit is not a separate mount. The rule result is unchanged.
- cis_ubuntu_2404 - the report warns when firewalld, nftables or iptables-persistent is found next to ufw.
- cis_ubuntu_2404 - the sshd drop-in is put back when sshd -t rejects it after a change.
- cis_ubuntu_2404 - with cis_password_aging_existing_users, a user the inactive lock would hit at once gets chage -d 0 (a password change at next login) instead of being locked. The account Ansible connects as and root are left unchanged.

Breaking Changes / Porting Guide
--------------------------------

- cis_common - the JSON and CSV reports no longer have the v1_id field or column. Every rule has a v2.0.0 ID, so the v1.0.0 ID is no longer kept.
- cis_ubuntu_2404 - all variables renamed. Rule toggles are now named after what they do, for example cis_disable_cramfs instead of cis_ubuntu_2404_rule_1_1_1_1_enabled. Old names are ignored with a warning. See the migration table in the `role documentation <https://galaxy.ansible.com/ui/repo/published/dtvlinux/cis_hardening/content/role/cis_ubuntu_2404/>`__.
- cis_ubuntu_2404 - cis_grub_password_hash is empty by default. The bootloader password rule is reported as manual until it is set.
- cis_ubuntu_2404 - cis_ubuntu_2404_level and cis_ubuntu_2404_profile are now cis_level and cis_profile.
- cis_ubuntu_2404 - the role no longer creates partitions on a dedicated disk, and the reboot option is gone. A missing partition is reported as manual.
- cis_ubuntu_2404 - the role now fails on hosts that are not Ubuntu 24.04 instead of skipping them.

Deprecated Features
-------------------

- The check_gpg_keys, check_repositories, check_package_updates, check_listening_services, disable_modules and dedicated_disk_partition modules, and the current_mount_options and dedicated_disk_size filters, are no longer used by the roles. They are deprecated in meta/runtime.yml and will be removed in 1.0.0.

Removed Features (previously deprecated)
----------------------------------------

- check_gpg_keys, check_listening_services, check_package_updates and check_repositories modules - removed. The roles stopped using them in 0.13.0 and they were deprecated for removal in 1.0.0. They failed ansible-test sanity on ansible-core 2.21 and 2.22. Anyone calling them directly needs another way to read this data.
- cis_ubuntu_2404 - removed cis_check_apt_repositories (v1 1.2.1.2). Not in v2.0.0.
- cis_ubuntu_2404 - removed cis_check_gpg_keys (v1 1.2.1.1). Not in v2.0.0.
- cis_ubuntu_2404 - removed cis_remove_gdm (v1 1.7.1). Not in v2.0.0. v2 1.7.1 remains as cis_configure_gdm_banner.
- cis_ubuntu_2404 - removed cis_set_apparmor_profile_mode (v1 1.3.1.3) and cis_apparmor_profile_mode. Not in v2.0.0; v2 1.3.1.3 is cis_enforce_apparmor_profiles.

Bugfixes
--------

- CIS rule 1.1.1.10 (ext) now uses the kernel module name ``ext4`` rather than ``ext``. The existing toggle variable and default are unchanged.
- CIS rule 1.1.1.6 now uses the kernel module name ``overlay`` rather than ``overlayfs``.
- CIS rule 2.1.8 now masks ``dovecot.socket`` rather than the invalid unit name ``dovecot-socket``.
- CIS rule 2.2.3 now removes the talk client package ``talk`` rather than ``rsh-client``.
- check_repositories - removed an unused exception name.
- cis_ubuntu_2404 - DHCP server rule also covers the kea services.
- cis_ubuntu_2404 - GDM rules now set disable-user-list, and the dconf lock files list the locked keys.
- cis_ubuntu_2404 - mount option tasks keep the existing fstab device (UUID or LABEL) and the dump and passno fields.
- cis_ubuntu_2404 - no leading space is added when GRUB_CMDLINE_LINUX is empty.
- cis_ubuntu_2404 - package facts are gathered again after packages are removed, so later rules see the current state.
- cis_ubuntu_2404 - the XDMCP task only edits the installed GDM config files.
- disable_modules - final message shows the changes made.

v0.11.0
=======

Release Summary
---------------

This release now covers CIS sections 2.2 and 2.3.

Major Changes
-------------

- CIS section 2.2 (Configure Client Services) now covered.
- CIS section 2.3 (Configure Time Synchronization) now covered.

Bugfixes
--------

- Added missing "when" clause to mta tasks.

v0.10.0
=======

Release Summary
---------------

This release now covers CIS section 2.1 (Configure Server Services)

Minor Changes
-------------

- Added tasks for CIS section 2.1 (Configure Server Services)

New Modules
-----------

- dtvlinux.cis_hardening.check_listening_services - Gather listening network services information using ss -plntu for CIS auditing

v0.9.0
======

Release Summary
---------------

All of section 1 of the benchmark are now covered.

Major Changes
-------------

- Re-written to focus on task reusability across rules.
- Role renamed to cis_ubuntu_2404.

v0.8.0
======

Release Summary
---------------

This release now covers CIS section 1.5 (Configure Additional Process Hardening). Changes throughout following Ansible Lint recommendations.

Minor Changes
-------------

- Added tasks for CIS section 1.5 (Configure Additional Process Hardening).
- Ansible linting recommendation updates throughout.
- Renamed role ubuntu2404 to cis_ubuntu2404 to match variable prefixes.

v0.7.0
======

Release Summary
---------------

This release now covers CIS section 1.4 (Configure Bootloader)

Minor Changes
-------------

- Added task for CIS section 1.4.2 (Ensure access to bootloader config is configured)
- Added tasks for CIS section 1.4.1 (Ensure bootloader password is set)

v0.6.0
======

Release Summary
---------------

This release now covers CIS section 1.3.1 (Configure AppArmor).

Minor Changes
-------------

- Added tasks for CIS section 1.3.1 (Configure AppArmor).

Bugfixes
--------

- Added bool filter where missing.
- Ensured all module examples used the FQCN.

New Modules
-----------

- dtvlinux.cis_hardening.apparmor_mode - Set AppArmor policies to either complain or enforce mode.

v0.5.0
======

Release Summary
---------------

This release now covers CIS rule 1.2.2.1 (Ensure updates, patches, and additional security software are installed).

Minor Changes
-------------

- Added task for CIS rule 1.2.2.1 (Ensure updates, patches, and additional security software are installed).

New Modules
-----------

- dtvlinux.cis_hardening.check_package_updates - Check for upgradable packages using apt for CIS auditing.

v0.4.0
======

Release Summary
---------------

This release now covers CIS rule 1.2.1.2 (Ensure package manager repositories are configured).

Minor Changes
-------------

- Added task for CIS rule 1.2.1.2 (Ensure package manager repositories are configured).

New Modules
-----------

- dtvlinux.cis_hardening.check_repositories - Gather APT repositories and metadata for CIS auditing.

v0.3.0
======

Release Summary
---------------

This release now covers CIS rule 1.2.1.1 (ensure GPG keys are configured).

Major Changes
-------------

- Added debug task to report on CIS rules that require manual actions.
- Added task for CIS rule 1.2.1.1 (ensure GPG keys are configured).

Minor Changes
-------------

- Moved unattended-upgrades service stop task to handlers so it only stops for reboots. Service no longer set to disabled.

New Modules
-----------

- dtvlinux.cis_hardening.check_gpg_keys - Gather GPG key information from APT trusted directories for CIS auditing.

v0.2.1
======

Release Summary
---------------

Added tagging and amended when clause logic for section 1.1. Filesystem section.

Minor Changes
-------------

- Accommodate check mode better.
- Add tagging to 1.1.2 tasks.
- Remount handlers no longer run after reboot.
- Updated when clause logics to ensure tagged tasks run only when prerequisite task output defined.

v0.2.0
======

Release Summary
---------------

Code refactor to simplify and improve readability of tasks.

Major Changes
-------------

- Code refactoring, better directory layout and file names.
- Filesystem sync module replaced with a module that does all but ensure nodev, nosuid & noexec are present.
- Reboot handler now using a listener and results checks to ensure rebooting only when required.
- Two new filters (current_mount_options and dedicated_disk_size) created to save on repetition or multiple tasks.
- Will now resize lvm online.

New Plugins
-----------

Filter
~~~~~~

- dtvlinux.cis_hardening.current_mount_options - Get current mount options from facts or task results.
- dtvlinux.cis_hardening.dedicated_disk_size - Get the size of a specific disk from ansible_devices.

New Modules
-----------

- dtvlinux.cis_hardening.dedicated_disk_partition - Manage LVM partitions and migrate filesystem data.
- dtvlinux.cis_hardening.disable_modules - Disable filesystem kernel modules.

v0.1.1
======

Release Summary
---------------

Initial deployment covering CIS Ubuntu 24.04 benchmarking topic 1.1 Filesystem.

Major Changes
-------------

- Initial deployment covering CIS Ubuntu 24.04 benchmarking topic 1.1 Filesystem.

New Modules
-----------

- dtvlinux.cis_hardening.disable_modules - Disable filesystem kernel modules.
- dtvlinux.cis_hardening.filesystem_sync - Synchronize filesystem data to a new device or partition.
