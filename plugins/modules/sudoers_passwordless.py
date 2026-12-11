#!/usr/bin/python

# Copyright: (c) 2026, Michael Lucraft @dtvlinux
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

from __future__ import annotations

DOCUMENTATION = r'''
---
module: sudoers_passwordless
short_description: Remove NOPASSWD tags and !authenticate settings from sudoers files
author:
  - Michael Lucraft (@dtvlinux)
version_added: "0.17.0"
description:
  - Removes the C(NOPASSWD) tag and the C(!authenticate) option from the sudo configuration. sudo reads its configuration from
    C(/etc/sudoers) and the files in C(/etc/sudoers.d). These settings let a user run commands without typing a password.
  - Users and groups listed in I(exempt_users) and I(exempt_groups) are skipped.
  - Reads I(path), every other file or directory whose name starts with I(path) such as C(/etc/sudoers.d), and every file they
    include with C(@include), C(#include), C(@includedir) and C(#includedir). This is the same set of files that the CIS audit
    command C(grep -r "^[^#].*NOPASSWD" /etc/sudoers*) reads, plus the included files.
  - Checks every changed file with C(visudo -cf), the sudo syntax checker, before it replaces the original. Checks the whole
    configuration with C(visudo -c) afterwards. If a check or a replacement fails, the module restores the files it already changed.
  - The Ubuntu 24.04 role uses this module for CIS rules 5.2.4 and 5.2.5.
  - For rule 5.2.4 the benchmark's own fix removes every line that has a C(NOPASSWD) tag. This module removes only the tag.
    The CIS audit command passes either way. An account with a password keeps sudo. An account with no usable password loses it.
options:
  remove_nopasswd:
    description:
      - Remove C(NOPASSWD:) tags from user specifications. The rest of the line is kept, so a user with a password still has sudo and must give it.
      - An account without a usable password, for example a key-only account with a locked password, cannot use sudo after this.
        Such users are listed in C(users_without_password).
    type: bool
    default: false
  remove_authenticate:
    description:
      - Remove C(!authenticate) from C(Defaults) lines. A C(Defaults) line with nothing else on it is removed.
    type: bool
    default: false
  exempt_users:
    description:
      - Users whose entries keep their tags. A line is exempt only when every user it names is exempt.
    type: list
    elements: str
    default: []
  exempt_groups:
    description:
      - Groups, without the C(%), whose entries keep their tags.
    type: list
    elements: str
    default: []
  account:
    description:
      - Account to check against the entries, for example the one Ansible connects as.
      - Entries that would be removed and apply to it, because they name the user, its numeric user ID (uid), one of its groups
        or C(ALL), are marked in the result.
      - Entries for a NIS netgroup (a named list of users and hosts kept on a network server) or a C(%:) non-Unix group might include it,
        so they are marked as a possible match.
    type: str
  path:
    description:
      - The main sudoers file.
    type: path
    default: /etc/sudoers
  visudo:
    description:
      - The sudo syntax checker to run, as a command name found on the PATH or a full path.
      - Use C(visudo-rs) or C(/usr/lib/cargo/bin/visudo) on a host that uses sudo-rs, which has no C(visudo).
    type: str
    default: visudo
    version_added: "1.1.0"
attributes:
  check_mode:
    support: full
    description: Returns the entries that would be removed without changing any file or needing visudo.
  diff_mode:
    support: full
    description: Shows each changed file.
notes:
  - A user specification that names a user alias is exempt only when every member of the alias is exempt.
  - Entries for netgroups and C(%:) non-Unix groups are never exempt. They count as a possible match for I(account).
  - A user given by uid (C(#1001)) or a group given by numeric group ID (gid, C(%#100)) is resolved to its name for the exemptions and for I(account).
    A line starting with C(#) and a digit is such a user specification, not a comment.
  - A line that mentions NOPASSWD or !authenticate without being a tag, for example in an alias name or a trailing comment, is listed in C(other)
    and not changed.
  - Other lines whose first character after any spaces is C(#) are comments and are skipped.
  - Text inside double quotes, such as a quoted command argument, is never changed.
  - C(visudo -cf) on one file warns about an alias that is defined in another file but does not reject it,
    so a drop-in that uses an alias from the main file passes the per-file check. The whole configuration check catches real errors.
  - A user specification or Defaults line that was split with a trailing backslash becomes one line when it is edited.
  - Requires the syntax checker in I(visudo) when files are changed.
'''

EXAMPLES = r'''
- name: Remove NOPASSWD and !authenticate, except for the ansible user
  dtvlinux.cis_hardening.sudoers_passwordless:
    remove_nopasswd: true
    remove_authenticate: true
    exempt_users:
      - ansible

- name: Check what would be removed for the account Ansible connects as
  dtvlinux.cis_hardening.sudoers_passwordless:
    remove_nopasswd: true
    account: ansible
  check_mode: true
  register: result
'''

RETURN = r'''
changed:
  description: Whether any entry was, or would be, removed.
  type: bool
  returned: always
  sample: true
entries:
  description: Every NOPASSWD and !authenticate entry found, for the tags that were asked for.
  type: list
  elements: dict
  returned: always
  contains:
    file:
      description: File the entry is in.
      type: str
      sample: /etc/sudoers.d/90-cloud-init-users
    line:
      description: Line number where the entry starts.
      type: int
      sample: 3
    location:
      description: File and line number.
      type: str
      sample: /etc/sudoers.d/90-cloud-init-users:3
    tag:
      description: V(NOPASSWD) or V(!authenticate).
      type: str
      sample: NOPASSWD
    who:
      description: Users and groups the entry is for, as written, or V(all users) for a C(Defaults) line without a user.
      type: str
      sample: molecule
    action:
      description: V(removed) when the tag was, or in check mode would be, removed. V(exempt) when it was kept because of the exemptions.
      type: str
      sample: removed
    applies_to_account:
      description: Whether the entry names I(account), its uid, one of its groups or C(ALL), or might include it. Always V(false) without I(account).
      type: bool
      sample: true
    possible_match:
      description: Whether the entry only matches I(account) through a netgroup or non-Unix group that might include it.
      type: bool
      sample: false
    exemptable:
      description: Whether the exemption lists could keep the entry. V(false) for a C(Defaults) line for all users, C(ALL), a netgroup or a non-Unix group.
      type: bool
      sample: true
    users_without_password:
      description:
        - For a removed entry, the users it names, directly or through a group, whose password is empty, locked (C(!)) or disabled (C(*)).
          They cannot use sudo once the entry is removed. C(ALL) is not expanded.
        - Not returned when the shadow file cannot be read.
      type: list
      elements: str
      returned: when the entry is removed and the shadow file can be read
      sample: ["ubuntu"]
other:
  description: Lines that mention a tag the module asked for but that it could not treat as a tag, so they were not changed.
  type: list
  elements: dict
  returned: always
  contains:
    file:
      description: File the line is in.
      type: str
    line:
      description: Line number.
      type: int
    location:
      description: File and line number.
      type: str
    tag:
      description: V(NOPASSWD) or V(!authenticate).
      type: str
files:
  description: The files that were read.
  type: list
  elements: str
  returned: always
  sample: ["/etc/sudoers", "/etc/sudoers.d/90-cloud-init-users"]
files_changed:
  description: The files that were, or in check mode would be, changed.
  type: list
  elements: str
  returned: always
  sample: ["/etc/sudoers.d/90-cloud-init-users"]
msg:
  description: Summary.
  type: str
  returned: always
  sample: removed 2 entries from 1 file
'''

import glob
import grp
import os
import pwd
import re
import socket
import stat
import tempfile

from ansible.module_utils.basic import AnsibleModule

TAGS = ('NOPASSWD', '!authenticate')
ALIAS_KEYWORDS = ('User_Alias', 'Runas_Alias', 'Host_Alias', 'Cmnd_Alias', 'Cmd_Alias')

INCLUDE_RE = re.compile(r'^\s*[#@]include(dir)?\s+(?:"([^"]+)"|(\S+))')
NOPASSWD_RE = re.compile(r'(?P<before>[ \t]*)\bNOPASSWD[ \t]*:[ \t]*')
AUTHENTICATE_RE = re.compile(r'!\s*authenticate')
DEFAULTS_RE = re.compile(r'^(?P<head>Defaults)(?P<scope>[:@!>]\s*[^\s,]+(?:\s*,\s*[^\s,]+)*)?\s+(?P<body>.*)$', re.S)
# user_list host_list = ...: the user list ends at the last whitespace before the host list.
USERSPEC_RE = re.compile(r'^(?P<users>[^=]*?)\s+(?P<hosts>[^\s=,]+(?:\s*,\s*[^\s=,]+)*)\s*=')
# A comment starts at a # after a blank and not followed by a digit, which would be a numeric user or group id.
COMMENT_RE = re.compile(r'(?<=\s)#(?!\d)')
CONTINUATION_RE = re.compile(r'[ \t]*\\\r?\n[ \t]*')


def split_logical_lines(text):
    """Return (first line number, raw text) for each logical line, joining backslash continuations."""
    lines = []
    current = []
    start = 1
    for number, physical in enumerate(text.splitlines(True), 1):
        if not current:
            start = number
        current.append(physical)
        if not physical.rstrip('\r\n').endswith('\\'):
            lines.append((start, ''.join(current)))
            current = []
    if current:
        lines.append((start, ''.join(current)))
    return lines


def logical_texts(text):
    return [raw for _number, raw in split_logical_lines(text)]


def split_unquoted(text, separator):
    """Split on a separator outside double quotes."""
    parts = []
    current = []
    quoted = False
    for char in text:
        if char == '"':
            quoted = not quoted
        if char == separator and not quoted:
            parts.append(''.join(current))
            current = []
        else:
            current.append(char)
    parts.append(''.join(current))
    return parts


QUOTED_RE = re.compile(r'("(?:[^"\\]|\\.)*")')


def sub_unquoted(pattern, replacement, text):
    """Apply a regex substitution only outside double-quoted strings."""
    parts = QUOTED_RE.split(text)
    return ''.join(part if index % 2 else pattern.sub(replacement, part) for index, part in enumerate(parts))


def search_unquoted(pattern, text):
    return any(pattern.search(part) for index, part in enumerate(QUOTED_RE.split(text)) if not index % 2)


def unusable_password(field):
    """A shadow password field that cannot be used to log in or answer sudo: empty, locked (!) or disabled (*)."""
    return field == '' or field.startswith(('!', '*'))


def split_comment(text):
    """Split a Defaults body into settings text and a trailing comment."""
    quoted = False
    for index, char in enumerate(text):
        if char == '"':
            quoted = not quoted
        elif char == '#' and not quoted:
            return text[:index], text[index:].strip()
    return text, ''


class SudoersPasswordless:
    shadow_path = '/etc/shadow'

    def __init__(self, module):
        self.module = module
        self.path = module.params['path']
        self.tags = [tag for tag, wanted in (('NOPASSWD', module.params['remove_nopasswd']),
                                             ('!authenticate', module.params['remove_authenticate'])) if wanted]
        self.exempt_users = set(module.params['exempt_users'])
        self.exempt_groups = set(module.params['exempt_groups'])
        self.account = module.params['account']
        self.account_names, self.account_ids = self.read_account()
        self.files = []
        self.aliases = {}
        self.shadow = self.read_shadow()

    def read_shadow(self):
        """User name to password field, or None when the shadow file cannot be read (not root)."""
        try:
            with open(self.shadow_path, 'r', encoding='utf-8', errors='replace') as handle:
                return dict((line.split(':')[0], line.split(':')[1]) for line in handle if line.count(':') >= 2)
        except OSError:
            return None

    def read_account(self):
        """Names and ids that stand for the account in a sudoers principal."""
        if not self.account:
            return set(), set()
        try:
            user = pwd.getpwnam(self.account)
        except KeyError:
            return {self.account}, set()
        names = {user.pw_name}
        ids = {'#%d' % user.pw_uid}
        for gid in os.getgrouplist(user.pw_name, user.pw_gid):
            ids.add('%%#%d' % gid)
            try:
                names.add('%' + grp.getgrgid(gid).gr_name)
            except KeyError:
                pass
        return names, ids

    # Which files to read.
    def find_files(self):
        found = []
        for candidate in sorted(glob.glob(self.path + '*')):
            self.add_path(candidate, found, sudo_filter=False)
        return found

    def add_path(self, path, found, sudo_filter):
        if os.path.isdir(path):
            for root, dirs, names in os.walk(path):
                dirs.sort()
                for name in sorted(names):
                    if sudo_filter and ('.' in name or name.endswith('~')):
                        continue
                    self.add_file(os.path.join(root, name), found)
        elif os.path.isfile(path):
            self.add_file(path, found)

    def add_file(self, path, found):
        real = os.path.realpath(path)
        if real in found or not os.path.isfile(real):
            return
        found.append(real)
        for raw in logical_texts(self.read(real)):
            match = INCLUDE_RE.match(raw)
            if match:
                target = (match.group(2) or match.group(3)).replace('%h', socket.gethostname().split('.')[0])
                target = os.path.join(os.path.dirname(real), target)
                self.add_path(target, found, sudo_filter=bool(match.group(1)))

    def read(self, path):
        try:
            with open(path, 'rb') as handle:
                return handle.read().decode('utf-8', 'surrogateescape')
        except OSError as error:
            self.module.fail_json(msg='Cannot read %s: %s' % (path, error))

    # Aliases, so a user alias can be matched.
    def read_aliases(self, texts):
        for text in texts.values():
            for raw in logical_texts(text):
                logical = CONTINUATION_RE.sub(' ', raw).strip()
                match = re.match(r'User_Alias\s+(.*)$', logical)
                if match:
                    for definition in split_unquoted(split_comment(match.group(1))[0], ':'):
                        name, equals, members = definition.partition('=')
                        if equals and members:
                            self.aliases[name.strip()] = [m.strip() for m in members.split(',') if m.strip()]

    def expand(self, principal, depth=0):
        name = principal.lstrip('!')
        if name in self.aliases and depth < 5:
            members = []
            for member in self.aliases[name]:
                members.extend(self.expand(member, depth + 1))
            return members
        return [principal]

    def principals(self, text):
        found = []
        for item in text.split(','):
            item = item.strip()
            if item:
                found.extend(self.expand(item))
        return found

    @staticmethod
    def normalise(principal):
        """Turn #uid into the user name and %#gid into %group when they resolve."""
        try:
            if re.match(r'^#\d+$', principal):
                return pwd.getpwuid(int(principal[1:])).pw_name
            if re.match(r'^%#\d+$', principal):
                return '%' + grp.getgrgid(int(principal[2:])).gr_name
        except KeyError:
            pass
        return principal

    @staticmethod
    def is_name(principal):
        """A plain user name or %group that an exemption list can name."""
        return principal != 'ALL' and not principal.startswith(('+', '#', '%:', '%#'))

    def is_exemptable(self, principals):
        positive = [self.normalise(p) for p in principals if not p.startswith('!')]
        return bool(positive) and all(self.is_name(p) for p in positive)

    def is_exempt(self, principals):
        if not self.is_exemptable(principals):
            return False
        positive = [self.normalise(p) for p in principals if not p.startswith('!')]
        return all((p[1:] in self.exempt_groups) if p.startswith('%') else (p in self.exempt_users) for p in positive)

    def account_match(self, principals):
        """'yes' when the entry names the account, one of its groups or ALL, 'possible' when only a netgroup
        or non-Unix group could include it, else 'no'."""
        if not self.account:
            return 'no'
        mine = self.account_names | self.account_ids
        if any(p.startswith('!') and (p[1:] in mine or self.normalise(p[1:]) in mine) for p in principals):
            return 'no'
        positive = [p for p in principals if not p.startswith('!')]
        if any(p == 'ALL' or p in mine or self.normalise(p) in mine for p in positive):
            return 'yes'
        if any(p.startswith(('+', '%:')) for p in positive):
            return 'possible'
        return 'no'

    def users_without_password(self, principals):
        """Users named by the entry, directly or through a group, whose password cannot be used. ALL is not listed."""
        if self.shadow is None:
            return None
        users = set()
        for principal in (self.normalise(p) for p in principals if not p.startswith('!')):
            if principal.startswith('%') and self.is_name(principal):
                try:
                    group = grp.getgrnam(principal[1:])
                except KeyError:
                    continue
                users.update(group.gr_mem)
                users.update(u.pw_name for u in pwd.getpwall() if u.pw_gid == group.gr_gid)
            elif self.is_name(principal) and not principal.startswith('%'):
                users.add(principal)
        return sorted(u for u in users if u in self.shadow and unusable_password(self.shadow[u]))

    # Work out the edits for one file.
    def plan_file(self, path, text):
        entries = []
        other = []
        output = []
        for number, raw in split_logical_lines(text):
            logical = CONTINUATION_RE.sub(' ', raw).strip()
            new_raw = raw
            if logical and not logical.startswith('@') and (not logical.startswith('#') or re.match(r'#\d', logical)):
                new_raw, line_entries = self.plan_line(path, number, raw, logical)
                entries.extend(line_entries)
                exempt_tags = {e['tag'] for e in line_entries if e['action'] == 'exempt'}
                other.extend(self.item(path, number, tag) for tag in self.tags
                             if tag not in exempt_tags and self.mentions(tag, new_raw))
            output.append(new_raw)
        return ''.join(output), entries, other

    @staticmethod
    def mentions(tag, text):
        return 'NOPASSWD' in text if tag == 'NOPASSWD' else bool(AUTHENTICATE_RE.search(text))

    @staticmethod
    def item(path, number, tag):
        return {'file': path, 'line': number, 'location': '%s:%d' % (path, number), 'tag': tag}

    def entry(self, path, number, tag, who, principals, exempt):
        result = self.item(path, number, tag)
        match = self.account_match(principals)
        result.update({'who': who, 'action': 'exempt' if exempt else 'removed',
                       'applies_to_account': match != 'no', 'possible_match': match == 'possible',
                       'exemptable': self.is_exemptable(principals)})
        if not exempt:
            no_password = self.users_without_password(principals)
            if no_password is not None:
                result['users_without_password'] = no_password
        return result

    def plan_line(self, path, number, raw, logical):
        keyword = re.match(r'\w+', logical)
        if keyword and keyword.group(0) in ALIAS_KEYWORDS:
            return raw, []
        defaults = DEFAULTS_RE.match(logical)
        if defaults:
            return self.plan_defaults(path, number, raw, defaults)
        spec = USERSPEC_RE.match(logical)
        if not spec or 'NOPASSWD' not in self.tags:
            return raw, []
        comment_at = COMMENT_RE.search(logical)
        body = logical[:comment_at.start()] if comment_at else logical
        end = spec.end('users')
        if not search_unquoted(NOPASSWD_RE, body[end:]):
            return raw, []
        who = spec.group('users').strip()
        principals = self.principals(who)
        exempt = self.is_exempt(principals)
        entry = self.entry(path, number, 'NOPASSWD', who, principals, exempt)
        if exempt:
            return raw, [entry]
        new = body[:end] + sub_unquoted(NOPASSWD_RE, lambda match: match.group('before'), body[end:]) + (logical[len(body):] if comment_at else '')
        return new + self.line_ending(raw), [entry]

    @staticmethod
    def line_ending(raw):
        return raw[len(raw.rstrip('\r\n')):]

    def plan_defaults(self, path, number, raw, match):
        if '!authenticate' not in self.tags:
            return raw, []
        settings, comment = split_comment(match.group('body'))
        items = [item.strip() for item in split_unquoted(settings, ',') if item.strip()]
        kept = [item for item in items if not AUTHENTICATE_RE.fullmatch(item)]
        if len(kept) == len(items):
            return raw, []
        scope = match.group('scope') or ''
        if scope.startswith(':'):
            who = scope[1:].strip()
            principals = self.principals(who)
        else:
            who = 'all users'
            principals = ['ALL']
        exempt = scope.startswith(':') and self.is_exempt(principals)
        entry = self.entry(path, number, '!authenticate', who, principals, exempt)
        if exempt:
            return raw, [entry]
        if not kept:
            return '', [entry]
        new = match.group('head') + scope + ' ' + ', '.join(kept) + ((' ' + comment) if comment else '')
        return new + self.line_ending(raw), [entry]

    # Write the changes.
    @staticmethod
    def stage(path, text):
        """Write text to a temporary file next to path, with the same owner and mode. The name has a dot, so sudo skips it."""
        info = os.stat(path)
        handle, temp = tempfile.mkstemp(dir=os.path.dirname(path), prefix='.cis_sudoers.')
        with os.fdopen(handle, 'wb') as out:
            out.write(text.encode('utf-8', 'surrogateescape'))
        os.chmod(temp, stat.S_IMODE(info.st_mode))
        if (info.st_uid, info.st_gid) != (os.stat(temp).st_uid, os.stat(temp).st_gid):
            os.chown(temp, info.st_uid, info.st_gid)
        return temp

    @staticmethod
    def discard(temps):
        for temp in temps:
            try:
                os.unlink(temp)
            except OSError:
                pass

    def restore(self, written, originals):
        """Put the original text back in every file already replaced. Returns the files that could not be restored."""
        failed = []
        for path in written:
            try:
                os.replace(self.stage(path, originals[path]), path)
            except OSError as error:
                failed.append('%s (%s)' % (path, error))
        return failed

    def fail_restored(self, message, written, originals):
        failed = self.restore(written, originals)
        if failed:
            message += '. These could not be put back: ' + ', '.join(failed)
        self.module.fail_json(msg=message)

    def visudo_path(self):
        """The syntax checker from the visudo option: a full path is used as it is, a name is looked up on the PATH."""
        name = self.module.params.get('visudo') or 'visudo'
        if os.path.isabs(name):
            if not os.access(name, os.X_OK):
                self.module.fail_json(msg='The sudo syntax checker %s does not exist or cannot be run, nothing was changed' % name)
            return name
        return self.module.get_bin_path(name, True)

    def write_changes(self, changes, originals):
        visudo = self.visudo_path()
        staged = {}
        try:
            for path, new_text in changes.items():
                staged[path] = self.stage(path, new_text)
                rc, stdout, stderr = self.module.run_command([visudo, '-cf', staged[path]])
                if rc != 0:
                    self.discard(staged.values())
                    self.module.fail_json(msg='visudo rejected the new %s, nothing was changed: %s' % (path, (stdout + stderr).strip()))
        except OSError as error:
            self.discard(staged.values())
            self.module.fail_json(msg='Could not stage the sudoers changes, nothing was changed: %s' % error)
        written = []
        try:
            for path, temp in staged.items():
                os.replace(temp, path)
                written.append(path)
        except OSError as error:
            self.discard(temp for path, temp in staged.items() if path not in written)
            self.fail_restored('Could not replace a sudoers file (%s), the files changed so far were put back' % error, written, originals)
        rc, stdout, stderr = self.module.run_command([visudo, '-c', '-f', self.path])
        if rc != 0:
            self.fail_restored('visudo -c failed after the change, the files were put back: %s' % (stdout + stderr).strip(), written, originals)

    def run(self):
        files = self.find_files()
        originals = {path: self.read(path) for path in files}
        self.read_aliases(originals)
        entries = []
        other = []
        changes = {}
        for path in files:
            new_text, file_entries, file_other = self.plan_file(path, originals[path])
            entries.extend(file_entries)
            other.extend(file_other)
            if new_text != originals[path]:
                changes[path] = new_text
        removed = [e for e in entries if e['action'] == 'removed']
        if changes and not self.module.check_mode:
            self.write_changes(changes, originals)
        result = {
            'changed': bool(changes),
            'entries': entries,
            'other': other,
            'files': files,
            'files_changed': sorted(changes),
            'msg': 'removed %d entries from %d files' % (len(removed), len(changes)) if changes else 'nothing to remove',
        }
        if self.module._diff and changes:
            result['diff'] = [{'before_header': path, 'after_header': path, 'before': originals[path], 'after': changes[path]}
                              for path in sorted(changes)]
        self.module.exit_json(**result)


def main():
    module = AnsibleModule(
        argument_spec=dict(
            remove_nopasswd=dict(type='bool', default=False),
            remove_authenticate=dict(type='bool', default=False),
            exempt_users=dict(type='list', elements='str', default=[]),
            exempt_groups=dict(type='list', elements='str', default=[]),
            account=dict(type='str'),
            path=dict(type='path', default='/etc/sudoers'),
            visudo=dict(type='str', default='visudo'),
        ),
        supports_check_mode=True,
    )
    SudoersPasswordless(module).run()


if __name__ == '__main__':
    main()
