#!/usr/bin/python

# Copyright: (c) 2026, Michael Lucraft @dtvlinux
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

from __future__ import annotations

DOCUMENTATION = r'''
---
module: check_listening_services
short_description: Gather listening network services information using ss -plntu for CIS auditing
author:
  - Michael Lucraft (@dtvlinux)
version_added: "1.0.0"
deprecated:
  removed_in: 1.0.0
  removed_from_collection: dtvlinux.cis_hardening
  why: This module is no longer used by the roles.
  alternative: Use community.general.listen_ports_facts.
description:
  - This module runs `ss -plntu` to list all listening TCP and UDP services
    (LISTEN and UNCONN states) along with their associated processes, PIDs,
    local and peer addresses.
  - It returns the results in a structured list of dictionaries for auditing
    purposes, such as CIS Ubuntu benchmarks (for example rule 2.1.22,
    "Ensure only approved services are listening on a network interface").
  - Optionally, if services are found and update_manual_actions is true, it
    appends a formatted message to the cis_manual_actions fact.
  - No changes are made to the system; this is a read-only audit module.
options:
  update_manual_actions:
    description:
      - Whether to append a detailed message to the cis_manual_actions fact if listening services are found.
    type: bool
    default: true
  current_manual_actions:
    description:
      - The current value of cis_manual_actions to append to (pass via playbook variable).
    type: list
    elements: str
    default: []
  rule_id:
    description:
      - CIS rule identifier to use in the manual actions message.
    type: str
    default: 2.1.22
'''

EXAMPLES = r'''
- name: Gather listening services information
  dtvlinux.cis_hardening.check_listening_services:
  register: listening_info

- name: Gather and update manual actions fact with custom rule ID
  dtvlinux.cis_hardening.check_listening_services:
    update_manual_actions: true
    current_manual_actions: "{{ ansible_facts['cis_manual_actions'] | default([]) }}"
    rule_id: 2.1.22
  changed_when: false
'''
RETURN = r'''
services:
  description: A list of dictionaries containing details of each listening service (netid, state, local/peer address, process name and PID).
  returned: always
  type: list
  elements: dict
  sample: [
    {
      "netid": "tcp",
      "state": "LISTEN",
      "local_address": "0.0.0.0:22",
      "peer_address": "0.0.0.0:*",
      "process": "sshd",
      "pid": "1234"
    },
    {
      "netid": "udp",
      "state": "UNCONN",
      "local_address": "127.0.0.53%lo:53",
      "peer_address": "0.0.0.0:*",
      "process": "systemd-resolved",
      "pid": "272"
    }
  ]
msg:
  description: A message indicating the status of the operation.
  returned: always
  type: str
  sample: "Manual actions updated with listening services details."
ansible_facts:
  description: Updated facts if update_manual_actions is true and services are found (includes cis_manual_actions).
  returned: when update_manual_actions is true
  type: dict
'''

import subprocess
import re
from ansible.module_utils.basic import AnsibleModule


def run_command(cmd):
    try:
        result = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT)
        return result.decode('utf-8').strip()
    except subprocess.CalledProcessError as e:
        return e.output.decode('utf-8').strip()


def parse_ss_listening(output):
    if not output:
        return []
    lines = output.strip().split('\n')
    if len(lines) < 2:
        return []
    services = []
    for line in lines[1:]:
        line = line.strip()
        if not line:
            continue
        parts = line.split(maxsplit=6)
        if len(parts) < 6:
            continue
        netid = parts[0].lower()
        state = parts[1]
        if state not in ('LISTEN', 'UNCONN'):
            continue
        local_address = parts[4]
        peer_address = parts[5]
        process_part = parts[6] if len(parts) > 6 else ''
        process_matches = re.findall(r'\("([^"]+)",pid=(\d+),fd=\d+\)', process_part)
        if process_matches:
            process_name = process_matches[0][0]
            pid = process_matches[0][1]
            if len(process_matches) > 1:
                process_name = f"{process_name} (+{len(process_matches) - 1} more)"
        else:
            process_name = 'unknown'
            pid = 'unknown'
        services.append({
            'netid': netid,
            'state': state,
            'local_address': local_address,
            'peer_address': peer_address,
            'process': process_name,
            'pid': pid
        })
    return services


def main():
    module = AnsibleModule(
        argument_spec=dict(
            update_manual_actions=dict(type='bool', default=True),
            current_manual_actions=dict(type='list', default=[], elements='str'),
            rule_id=dict(type='str', default='2.1.22'),
        ),
        supports_check_mode=True
    )
    update_manual_actions = module.params['update_manual_actions']
    current_manual_actions = module.params['current_manual_actions']
    rule_id = module.params['rule_id']
    services = []
    msg = "Listening services information gathered successfully."
    ansible_facts = {}
    cmd = 'ss -plntu 2>/dev/null'
    output = run_command(cmd)
    if output and 'command not found' not in output.lower() and 'ss: ' not in output.lower():
        services = parse_ss_listening(output)
    else:
        msg = "ss command not available or failed to execute."
    if not services:
        msg = "No listening services found or unable to parse output."
    if update_manual_actions and services:
        detailed_msg = (
            f"- {rule_id} Ensure only approved services are listening on a network interface:\n"
            "      Listening services:\n"
        )
        for svc in services:
            detailed_msg += (
                f"        - Protocol: {svc['netid'].upper()}\n"
                f"          Local Address: {svc['local_address']}\n"
                f"          Peer Address: {svc['peer_address']}\n"
                f"          Process: {svc['process']} (pid {svc['pid']})\n"
            )
        updated_actions = current_manual_actions + [detailed_msg.strip()]
        ansible_facts['cis_manual_actions'] = updated_actions
        msg = "Manual actions updated with listening services details."
    module.exit_json(changed=False, services=services, msg=msg, ansible_facts=ansible_facts)


if __name__ == '__main__':
    main()
