#!/usr/bin/python

# Copyright: (c) 2026, Michael Lucraft @dtvlinux
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

from __future__ import annotations

DOCUMENTATION = r'''
---
module: apparmor_mode
short_description: Set all AppArmor profiles to enforce or complain mode
author:
  - Michael Lucraft (@dtvlinux)
version_added: "0.6.0"
description:
  - AppArmor limits what each program can do, using a profile for each program.
  - This module sets every profile in C(/etc/apparmor.d/) to enforce mode (rules are applied) or complain mode (rule breaks are
    only logged), with C(aa-enforce) or C(aa-complain).
  - It fails if a program that has a profile is running without it (unconfined).
  - The Ubuntu 24.04 and 22.04 roles use this module for CIS rule 1.3.1.3.
options:
  mode:
    description:
      - Mode to apply to every profile in C(/etc/apparmor.d/).
    required: true
    type: str
    choices:
      - enforce
      - complain
attributes:
  check_mode:
    support: full
    description: Reports whether profiles would change, without running C(aa-enforce) or C(aa-complain).
  diff_mode:
    support: none
    description: This module does not support diff mode.
notes:
  - Requires C(apparmor_status) and either C(aa-enforce) or C(aa-complain), usually from the C(apparmor-utils) package.
'''

EXAMPLES = r'''
- name: Set all AppArmor profiles to enforce mode
  dtvlinux.cis_hardening.apparmor_mode:
    mode: enforce

- name: Set all AppArmor profiles to complain mode
  dtvlinux.cis_hardening.apparmor_mode:
    mode: complain
'''

RETURN = r'''
changed:
  description: Whether any profiles were, or would be, moved to a different mode.
  type: bool
  returned: always
  sample: false
msg:
  description: Summary of the current state, or of the change made.
  type: str
  returned: always
  sample: All AppArmor profiles are in enforce mode
validation_results:
  description: Status of loaded AppArmor profiles and confinement after validation.
  type: dict
  returned: always
  contains:
    profiles_correct:
      description: Whether every loaded profile is already in the requested mode.
      type: bool
      sample: true
    unconfined_ok:
      description: Whether there are no unconfined processes that have a profile defined. The module fails when this is V(false).
      type: bool
      sample: true
    status:
      description: Counts parsed from C(apparmor_status).
      type: dict
      contains:
        profiles_loaded:
          description: Number of loaded AppArmor profiles.
          type: int
          sample: 20
        enforce_profiles:
          description: Number of profiles in enforce mode.
          type: int
          sample: 20
        complain_profiles:
          description: Number of profiles in complain mode.
          type: int
          sample: 0
        unconfined_with_profile:
          description: Number of unconfined processes that have a profile defined.
          type: int
          sample: 0
'''

from ansible.module_utils.basic import AnsibleModule
import glob


class apparmor_mode:
    def __init__(self, module):
        self.module = module
        self.mode = module.params['mode']

    def get_apparmor_status(self):
        apparmor_status_bin = self.module.get_bin_path('apparmor_status', True)
        rc, stdout, stderr = self.module.run_command([apparmor_status_bin], check_rc=True)

        profiles_loaded = 0
        enforce_profiles = 0
        complain_profiles = 0
        unconfined_with_profile = 0

        for line in stdout.splitlines():
            line = line.strip()
            lower_line = line.lower()
            if 'profiles are loaded' in lower_line:
                try:
                    profiles_loaded = int(line.split()[0])
                except (ValueError, IndexError):
                    pass
            elif 'profiles are in enforce mode' in lower_line:
                try:
                    enforce_profiles = int(line.split()[0])
                except (ValueError, IndexError):
                    pass
            elif 'profiles are in complain mode' in lower_line:
                try:
                    complain_profiles = int(line.split()[0])
                except (ValueError, IndexError):
                    pass
            elif 'unconfined but have a profile defined' in lower_line or 'unconfined' in lower_line and 'profile' in lower_line:
                try:
                    unconfined_with_profile = int(line.split()[0])
                except (ValueError, IndexError):
                    pass

        return {
            'profiles_loaded': profiles_loaded,
            'enforce_profiles': enforce_profiles,
            'complain_profiles': complain_profiles,
            'unconfined_with_profile': unconfined_with_profile,
        }

    def validate_current_state(self):
        status = self.get_apparmor_status()

        if self.mode == 'enforce':
            profiles_correct = (
                status['enforce_profiles'] == status['profiles_loaded'] and
                status['complain_profiles'] == 0
            )
        else:
            profiles_correct = (
                status['complain_profiles'] == status['profiles_loaded'] and
                status['enforce_profiles'] == 0
            )

        unconfined_ok = status['unconfined_with_profile'] == 0

        return {
            'profiles_correct': profiles_correct,
            'unconfined_ok': unconfined_ok,
            'status': status,
        }

    def update_modes(self):
        aa_bin = self.module.get_bin_path(f'aa-{self.mode}', True)
        profile_files = glob.glob('/etc/apparmor.d/*')

        if not profile_files:
            self.module.fail_json(msg="No AppArmor profiles found in /etc/apparmor.d/")

        cmd = [aa_bin] + profile_files
        rc, stdout, stderr = self.module.run_command(cmd)

        if rc != 0:
            self.module.fail_json(
                msg=f"Failed to set AppArmor profiles to {self.mode} mode: {stderr}"
            )


def main():
    module = AnsibleModule(
        argument_spec=dict(
            mode=dict(type='str', required=True, choices=['enforce', 'complain']),
        ),
        supports_check_mode=True,
    )

    manager = apparmor_mode(module)
    results = manager.validate_current_state()

    if not results['unconfined_ok']:
        module.fail_json(
            msg=(
                "Unconfined processes detected (processes with AppArmor profiles "
                "that are running unconfined). Please create or activate profiles "
                "for affected processes and restart them."
            ),
            validation_results=results
        )

    changed = False
    change_msg = []

    if not results['profiles_correct']:
        changed = True
        change_msg.append(f"set all AppArmor profiles to {manager.mode} mode")

        if not module.check_mode:
            manager.update_modes()
            results = manager.validate_current_state()

    module.exit_json(
        changed=changed,
        msg="; ".join(change_msg) if changed else f"All AppArmor profiles are in {manager.mode} mode",
        validation_results=results
    )


if __name__ == "__main__":
    main()
