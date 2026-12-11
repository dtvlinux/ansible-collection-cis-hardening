# Copyright: (c) 2026, Michael Lucraft @dtvlinux
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

"""Unit tests for the sudoers_passwordless parser and writer."""

from __future__ import annotations

import os
import pwd

import pytest

from ansible_collections.dtvlinux.cis_hardening.plugins.modules import sudoers_passwordless as sp


class Failed(Exception):
    pass


class Exited(Exception):
    def __init__(self, result):
        super().__init__(result.get('msg'))
        self.result = result


class FakeModule:
    """Enough of AnsibleModule for the class. visudo is a function of the command that returns its exit code."""

    def __init__(self, tmp_path, check_mode=False, visudo=None, **params):
        self.params = dict(remove_nopasswd=True, remove_authenticate=True, exempt_users=[], exempt_groups=[],
                           account=None, path=str(tmp_path / 'sudoers'))
        self.params.update(params)
        self.check_mode = check_mode
        self._diff = False
        self.tmpdir = str(tmp_path)
        self.visudo = visudo or (lambda command: 0)
        self.commands = []

    def get_bin_path(self, name, required=False):
        return '/usr/sbin/' + name

    def run_command(self, command):
        self.commands.append(command)
        rc = self.visudo(command)
        return rc, '', '' if rc == 0 else 'syntax error'

    def fail_json(self, **kwargs):
        raise Failed(kwargs['msg'])

    def exit_json(self, **kwargs):
        raise Exited(kwargs)


try:
    ME = pwd.getpwuid(os.getuid()).pw_name
    HAVE_PASSWD = True
except KeyError:
    HAVE_PASSWD = False
    ME = os.environ.get('USER')
    if not ME:
        pytest.skip('no passwd entry for this uid', allow_module_level=True)


@pytest.fixture(autouse=True)
def shadow(tmp_path, monkeypatch):
    path = tmp_path / 'shadow'
    path.write_text('alice:!:19000:0:99999:7:::\nbob:$6$salt$hash:19000:0:99999:7:::\ncarol:*:19000::::::\ndave::19000::::::\n')
    monkeypatch.setattr(sp.SudoersPasswordless, 'shadow_path', str(path))
    return path


def plan(tmp_path, text, **params):
    """Plan one file and return (new text, entries, other)."""
    obj = sp.SudoersPasswordless(FakeModule(tmp_path, **params))
    obj.read_aliases({'f': text})
    return obj.plan_file('/f', text)


def run(tmp_path, files, **params):
    """Write files under tmp_path, run the module and return its result."""
    for name, text in files.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text)
    module = FakeModule(tmp_path, **params)
    with pytest.raises(Exited) as exited:
        sp.SudoersPasswordless(module).run()
    return exited.value.result, module


def summary(entries):
    return [(e['tag'], e['who'], e['action']) for e in entries]


# NOPASSWD in user specifications.
@pytest.mark.parametrize('text, expected', [
    ('ubuntu ALL=(ALL) NOPASSWD:ALL\n', 'ubuntu ALL=(ALL) ALL\n'),
    ('%sudo ALL=(ALL:ALL) NOPASSWD: ALL\n', '%sudo ALL=(ALL:ALL) ALL\n'),
    ('bob ALL=(ALL) NOPASSWD:SETENV: /bin/ls\n', 'bob ALL=(ALL) SETENV: /bin/ls\n'),
    ('bob ALL=(ALL) NOPASSWD: /bin/ls, PASSWD: /bin/cat\n', 'bob ALL=(ALL) /bin/ls, PASSWD: /bin/cat\n'),
    ('bob ALL=(root) NOPASSWD: /bin/a : ALL=(ALL) NOPASSWD: /bin/b\n', 'bob ALL=(root) /bin/a : ALL=(ALL) /bin/b\n'),
    ('bob web1, web2 = (ALL) NOPASSWD: ALL\n', 'bob web1, web2 = (ALL) ALL\n'),
    ('bob ALL=(ALL)NOPASSWD:ALL\n', 'bob ALL=(ALL)ALL\n'),
    ('bob ALL=NOPASSWD: ALL', 'bob ALL=ALL'),
    ('bob ALL=(ALL) NOPASSWD: ALL\r\n', 'bob ALL=(ALL) ALL\r\n'),
    ('bob ALL=(ALL) \\\n   NOPASSWD: /bin/ls, \\\n  /bin/cat\n', 'bob ALL=(ALL) /bin/ls, /bin/cat\n'),
])
def test_nopasswd_tag_is_removed_and_the_rest_kept(tmp_path, text, expected):
    new, entries, other = plan(tmp_path, text)
    assert new == expected
    assert [e['action'] for e in entries] == ['removed']
    assert other == []


def test_quoted_argument_is_not_changed(tmp_path):
    new, entries, other = plan(tmp_path, 'bob ALL=(ALL) NOPASSWD: "/bin/echo NOPASSWD: x"\n')
    assert new == 'bob ALL=(ALL) "/bin/echo NOPASSWD: x"\n'
    assert summary(entries) == [('NOPASSWD', 'bob', 'removed')]
    assert [o['tag'] for o in other] == ['NOPASSWD']


def test_only_a_quoted_mention_is_not_a_tag(tmp_path):
    text = 'bob ALL=(ALL) "/bin/echo NOPASSWD: x"\n'
    new, entries, other = plan(tmp_path, text)
    assert new == text
    assert entries == []
    assert [o['tag'] for o in other] == ['NOPASSWD']


def test_comments_are_skipped_and_mentions_listed(tmp_path):
    text = '# bob ALL=NOPASSWD: ALL\n   # indented NOPASSWD\nbob ALL=(ALL) ALL # was NOPASSWD: ALL\n'
    new, entries, other = plan(tmp_path, text)
    assert new == text
    assert entries == []
    assert [(o['line'], o['tag']) for o in other] == [(3, 'NOPASSWD')]


def test_alias_names_are_not_tags(tmp_path):
    text = 'Cmnd_Alias NOPASSWD_X = /bin/ls\nbob ALL=(ALL) NOPASSWD: NOPASSWD_X\n'
    new, entries, other = plan(tmp_path, text)
    assert new == 'Cmnd_Alias NOPASSWD_X = /bin/ls\nbob ALL=(ALL) NOPASSWD_X\n'
    assert summary(entries) == [('NOPASSWD', 'bob', 'removed')]
    assert [o['line'] for o in other] == [1, 2]


def test_lowercase_is_not_a_tag(tmp_path):
    text = 'bob ALL=(ALL) nopasswd: ALL\n'
    assert plan(tmp_path, text) == (text, [], [])


@pytest.mark.skipif(not HAVE_PASSWD, reason='the #uid spec needs a passwd entry for this uid')
def test_uid_user_spec_is_not_a_comment(tmp_path):
    new, entries, dummy = plan(tmp_path, '#%d ALL=(ALL) NOPASSWD: ALL\n' % os.getuid(), account=ME)
    assert new == '#%d ALL=(ALL) ALL\n' % os.getuid()
    assert entries[0]['applies_to_account'] and entries[0]['exemptable']


@pytest.mark.skipif(not HAVE_PASSWD, reason='the #uid spec needs a passwd entry for this uid')
def test_uid_user_spec_is_exempt_by_name(tmp_path):
    text = '#%d ALL=(ALL) NOPASSWD: ALL\n' % os.getuid()
    new, entries, dummy = plan(tmp_path, text, exempt_users=[ME])
    assert new == text
    assert entries[0]['action'] == 'exempt'


# Exemptions.
def test_line_is_exempt_only_when_every_user_is(tmp_path):
    text = 'alice, bob ALL=(ALL) NOPASSWD: ALL\n'
    assert plan(tmp_path, text, exempt_users=['bob'])[1][0]['action'] == 'removed'
    assert plan(tmp_path, text, exempt_users=['alice', 'bob'])[0] == text


def test_user_alias_is_expanded(tmp_path):
    text = 'User_Alias ADM = alice, bob\nADM ALL=(ALL) NOPASSWD: ALL\n'
    assert plan(tmp_path, text, exempt_users=['bob'])[1][0]['action'] == 'removed'
    assert plan(tmp_path, text, exempt_users=['alice', 'bob'])[1][0]['action'] == 'exempt'


def test_group_exemption(tmp_path):
    text = '%ops ALL=(ALL) NOPASSWD: ALL\n'
    new, entries, dummy = plan(tmp_path, text, exempt_groups=['ops'])
    assert new == text and entries[0]['action'] == 'exempt'


def test_negated_user_does_not_make_a_line_exempt(tmp_path):
    entries = plan(tmp_path, '%sudo, !bob ALL=(ALL) NOPASSWD: ALL\n', exempt_users=['bob'])[1]
    assert entries[0]['action'] == 'removed'


@pytest.mark.parametrize('who', ['ALL', '+admins', '%:Domain_Admins'])
def test_all_netgroup_and_non_unix_group_cannot_be_exempt(tmp_path, who):
    entries = plan(tmp_path, '%s ALL=(ALL) NOPASSWD: ALL\n' % who, exempt_users=[who], exempt_groups=[who.lstrip('%')])[1]
    assert entries[0]['action'] == 'removed'
    assert not entries[0]['exemptable']


# The connecting account.
def test_account_match(tmp_path):
    text = '%s ALL=(ALL) NOPASSWD: ALL\nALL ALL=(ALL) NOPASSWD: ALL\nnobodyelse ALL=(ALL) NOPASSWD: ALL\n' % ME
    entries = plan(tmp_path, text, account=ME)[1]
    assert [(e['applies_to_account'], e['possible_match']) for e in entries] == [(True, False), (True, False), (False, False)]


@pytest.mark.parametrize('who', ['+admins', '%:Domain_Admins'])
def test_netgroup_and_non_unix_group_are_possible_matches(tmp_path, who):
    entry = plan(tmp_path, '%s ALL=(ALL) NOPASSWD: ALL\n' % who, account=ME)[1][0]
    assert entry['applies_to_account'] and entry['possible_match']


def test_negated_account_does_not_match(tmp_path):
    entry = plan(tmp_path, 'ALL, !%s ALL=(ALL) NOPASSWD: ALL\n' % ME, account=ME)[1][0]
    assert not entry['applies_to_account']


# Accounts without a usable password.
def test_users_without_password_are_listed(tmp_path):
    entries = plan(tmp_path, 'alice, bob, carol, dave ALL=(ALL) NOPASSWD: ALL\n')[1]
    assert entries[0]['users_without_password'] == ['alice', 'carol', 'dave']


def test_exempt_entries_have_no_password_check(tmp_path):
    entry = plan(tmp_path, 'alice ALL=(ALL) NOPASSWD: ALL\n', exempt_users=['alice'])[1][0]
    assert 'users_without_password' not in entry


def test_unreadable_shadow_skips_the_password_check(tmp_path, monkeypatch):
    monkeypatch.setattr(sp.SudoersPasswordless, 'shadow_path', str(tmp_path / 'missing'))
    entry = plan(tmp_path, 'alice ALL=(ALL) NOPASSWD: ALL\n')[1][0]
    assert 'users_without_password' not in entry


# !authenticate in Defaults.
@pytest.mark.parametrize('text, expected, who', [
    ('Defaults !authenticate\n', '', 'all users'),
    ('Defaults\t!authenticate\n', '', 'all users'),
    ('Defaults !  authenticate\n', '', 'all users'),
    ('Defaults env_reset, !authenticate  # c\n', 'Defaults env_reset # c\n', 'all users'),
    ('Defaults !authenticate, !lecture\n', 'Defaults !lecture\n', 'all users'),
    ('Defaults secure_path="/a:/b", !authenticate\n', 'Defaults secure_path="/a:/b"\n', 'all users'),
    ('Defaults:alice !authenticate\n', '', 'alice'),
    ('Defaults:bob,alice !authenticate\n', '', 'bob,alice'),
    ('Defaults!/bin/ls !authenticate\n', '', 'all users'),
    ('Defaults@host !authenticate\n', '', 'all users'),
])
def test_authenticate_is_removed(tmp_path, text, expected, who):
    new, entries, other = plan(tmp_path, text)
    assert new == expected
    assert summary(entries) == [('!authenticate', who, 'removed')]
    assert other == []


def test_authenticate_flag_is_not_changed(tmp_path):
    assert plan(tmp_path, 'Defaults authenticate\n') == ('Defaults authenticate\n', [], [])


def test_scoped_defaults_can_be_exempt_but_global_cannot(tmp_path):
    text = 'Defaults:alice !authenticate\nDefaults !authenticate\n'
    new, entries, dummy = plan(tmp_path, text, exempt_users=['alice'])
    assert new == 'Defaults:alice !authenticate\n'
    assert [(e['action'], e['exemptable']) for e in entries] == [('exempt', True), ('removed', False)]


def test_only_the_asked_tags_are_handled(tmp_path):
    text = 'bob ALL=(ALL) NOPASSWD: ALL\nDefaults !authenticate\n'
    new, entries, dummy = plan(tmp_path, text, remove_authenticate=False)
    assert new == 'bob ALL=(ALL) ALL\nDefaults !authenticate\n'
    assert summary(entries) == [('NOPASSWD', 'bob', 'removed')]


def test_include_lines_are_left_alone(tmp_path):
    text = '@includedir /etc/sudoers.d\n#includedir /etc/sudoers.d\n'
    assert plan(tmp_path, text) == (text, [], [])


# Finding files, writing and rolling back.
def test_files_and_includes_are_read_and_changed(tmp_path):
    extra = tmp_path / 'extra'
    files = {
        'sudoers': 'root ALL=(ALL) ALL\n@includedir %s\n@include %s\n' % (tmp_path / 'inc', extra),
        'sudoers.d/a': 'alice ALL=(ALL) NOPASSWD: ALL\n',
        'sudoers.d/b.bak': 'bob ALL=(ALL) NOPASSWD: ALL\n',
        'inc/c': 'carol ALL=(ALL) NOPASSWD: ALL\n',
        'inc/skip.me': 'dave ALL=(ALL) NOPASSWD: ALL\n',
        'extra': 'Defaults !authenticate\n',
    }
    result, module = run(tmp_path, files)
    assert result['changed']
    assert (tmp_path / 'sudoers.d/a').read_text() == 'alice ALL=(ALL) ALL\n'
    assert (tmp_path / 'sudoers.d/b.bak').read_text() == 'bob ALL=(ALL) ALL\n'
    assert (tmp_path / 'inc/c').read_text() == 'carol ALL=(ALL) ALL\n'
    assert (tmp_path / 'inc/skip.me').read_text() == 'dave ALL=(ALL) NOPASSWD: ALL\n'
    assert extra.read_text() == ''
    assert ['/usr/sbin/visudo', '-c', '-f', str(tmp_path / 'sudoers')] in module.commands
    assert not [name for name in os.listdir(tmp_path / 'sudoers.d') if name.startswith('.cis_sudoers')]
    second, dummy = run(tmp_path, {})
    assert not second['changed']


def test_mode_is_kept(tmp_path):
    (tmp_path / 'sudoers').write_text('alice ALL=(ALL) NOPASSWD: ALL\n')
    os.chmod(tmp_path / 'sudoers', 0o440)
    run(tmp_path, {})
    assert oct(os.stat(tmp_path / 'sudoers').st_mode & 0o777) == '0o440'


def test_check_mode_changes_nothing(tmp_path):
    result, module = run(tmp_path, {'sudoers': 'alice ALL=(ALL) NOPASSWD: ALL\n'}, check_mode=True)
    assert result['changed'] and module.commands == []
    assert (tmp_path / 'sudoers').read_text() == 'alice ALL=(ALL) NOPASSWD: ALL\n'


FILES = {'sudoers': 'alice ALL=(ALL) NOPASSWD: ALL\n@includedir sudoers.d\n', 'sudoers.d/b': 'bob ALL=(ALL) NOPASSWD: ALL\n'}


def write_files(tmp_path):
    for name, text in FILES.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text)


def contents(tmp_path):
    return {name: (tmp_path / name).read_text() for name in FILES}


def test_rejected_file_changes_nothing(tmp_path):
    write_files(tmp_path)
    module = FakeModule(tmp_path, visudo=lambda command: 1 if command[1] == '-cf' and 'sudoers.d' in command[2] else 0)
    with pytest.raises(Failed, match='visudo rejected'):
        sp.SudoersPasswordless(module).run()
    assert contents(tmp_path) == FILES
    assert not [n for n in os.listdir(tmp_path / 'sudoers.d') if n.startswith('.')]


def test_whole_config_failure_puts_files_back(tmp_path):
    write_files(tmp_path)
    module = FakeModule(tmp_path, visudo=lambda command: 1 if command[1] == '-c' else 0)
    with pytest.raises(Failed, match='were put back'):
        sp.SudoersPasswordless(module).run()
    assert contents(tmp_path) == FILES


def test_failed_replace_puts_files_back(tmp_path, monkeypatch):
    write_files(tmp_path)
    real_replace = os.replace
    calls = []

    def replace(src, dst):
        calls.append(dst)
        if len(calls) == 2:
            raise OSError('disk full')
        real_replace(src, dst)

    monkeypatch.setattr(sp.os, 'replace', replace)
    with pytest.raises(Failed, match='disk full'):
        sp.SudoersPasswordless(FakeModule(tmp_path)).run()
    monkeypatch.setattr(sp.os, 'replace', real_replace)
    assert contents(tmp_path) == FILES
    assert not [n for n in os.listdir(tmp_path / 'sudoers.d') if n.startswith('.')]


def test_users_without_password_through_a_user_alias(tmp_path):
    entries = plan(tmp_path, 'User_Alias ADM = alice, bob\nADM ALL=(ALL) NOPASSWD: ALL\n')[1]
    assert entries[0]['users_without_password'] == ['alice']


def test_visudo_option_name(tmp_path):
    (tmp_path / 'sudoers').write_text('alice ALL=(ALL) NOPASSWD: ALL\n')
    module = FakeModule(tmp_path)
    module.params['visudo'] = 'visudo-rs'
    with pytest.raises(Exited):
        sp.SudoersPasswordless(module).run()
    assert ['/usr/sbin/visudo-rs', '-c', '-f', str(tmp_path / 'sudoers')] in module.commands


def test_visudo_option_missing_full_path(tmp_path):
    (tmp_path / 'sudoers').write_text('alice ALL=(ALL) NOPASSWD: ALL\n')
    module = FakeModule(tmp_path)
    module.params['visudo'] = str(tmp_path / 'no-such-visudo')
    with pytest.raises(Failed, match='cannot be run'):
        sp.SudoersPasswordless(module).run()
    assert (tmp_path / 'sudoers').read_text() == 'alice ALL=(ALL) NOPASSWD: ALL\n'
