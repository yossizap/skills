# SPDX-License-Identifier: Apache-2.0
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / 'scripts/install.py'


class InstallationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='engineering skills ')
        self.home = Path(self.temp.name)
        self.env = {k: v for k, v in os.environ.items() if k not in ['CODEX_HOME', 'XDG_CONFIG_HOME', 'CLAUDE_CONFIG_DIR', 'PI_CODING_AGENT_DIR']}

    def tearDown(self):
        self.temp.cleanup()

    def run_install(self, *args, success=True):
        result = subprocess.run([sys.executable, str(INSTALL), '--home', str(self.home), *args], env=self.env, text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        return result

    def test_all_hosts_and_idempotency(self):
        args = ['--host', 'all', '--skill', 'modern-cpp']
        first = json.loads(self.run_install(*args, '--json').stdout)
        self.assertEqual(len(first), 4)
        for item in first:
            dest = Path(item['destination'])
            self.assertTrue(dest.is_symlink())
            self.assertTrue((dest / 'SKILL.md').is_file())
            self.assertTrue((dest / 'UPSTREAM-LICENSE').is_file())
        again = json.loads(self.run_install(*args, '--json').stdout)
        self.assertEqual({e['action'] for e in again}, {'unchanged'})

    def test_claude_controls_and_resources(self):
        names = ['cpu-kernels', 'cuda-kernels', 'design-critique', 'ce-compound', 'property-based-testing']
        args = ['--host', 'claude', '--host', 'codex']
        for name in names:
            args.extend(['--skill', name])
        self.run_install(*args, '--dry-run')
        self.assertFalse((self.home / '.local').exists())
        self.run_install(*args)
        for name in names:
            native = self.home / '.claude/skills' / name
            portable = self.home / '.codex/skills' / name
            header, body = (native / 'SKILL.md').read_text().split('\n---\n', 1)
            original, expected = (portable / 'SKILL.md').read_text().split('\n---\n', 1)
            self.assertEqual(body, expected)
            self.assertEqual((native / 'references').resolve(), (portable / 'references').resolve())
            self.assertIn('\neffort: low' if name == 'property-based-testing' else '\nargument-hint:', header)
            self.assertNotIn('\nargument-hint:', original)
            if name.endswith('-kernels'):
                self.assertIn('\nuser-invocable: true', header)
                self.assertIn('\ndisable-model-invocation: false', header)
        again = json.loads(self.run_install(*args, '--json').stdout)
        self.assertEqual({e['action'] for e in again}, {'unchanged'})

    def test_skip_replace_and_restore(self):
        target = self.home / '.omp/agent/skills/modern-cpp'
        target.mkdir(parents=True)
        (target / 'SKILL.md').write_text('personal version')
        self.run_install('--host', 'omp', '--skill', 'modern-cpp')
        self.assertEqual((target / 'SKILL.md').read_text(), 'personal version')
        self.run_install('--host', 'omp', '--skill', 'modern-cpp', '--conflict', 'replace')
        self.assertTrue(target.is_symlink())
        records = list(self.home.glob('.local/state/engineering-skills/backups/*/install.json'))
        self.assertEqual(len(records), 1)
        subprocess.run([sys.executable, str(ROOT / 'scripts/restore-install.py'), str(records[0])], check=True, capture_output=True)
        self.assertFalse(target.is_symlink())
        self.assertEqual((target / 'SKILL.md').read_text(), 'personal version')

    def test_error_preflights_entire_request(self):
        target = self.home / '.codex/skills/modern-python'
        target.mkdir(parents=True)
        self.run_install('--host', 'codex', '--skill', 'modern-cpp', '--skill', 'modern-python', '--conflict', 'error', success=False)
        self.assertFalse((target.parent / 'modern-cpp').exists())

    def test_dry_run_has_no_side_effects(self):
        self.run_install('--host', 'all', '--bundle', 'fuzz-testing', '--dry-run')
        self.assertEqual(list(self.home.iterdir()), [])

    def test_runtime_boundary_and_profiles(self):
        plan = json.loads(self.run_install('--host', 'all', '--skill', 'spec-to-code-compliance', '--dry-run', '--json').stdout)
        self.assertEqual([e['host'] for e in plan], ['claude'])
        self.run_install('--host', 'opencode', '--skill', 'modern-cpp', '--profiles')
        self.assertEqual(len(list((self.home / '.config/opencode/agents').glob('*.md'))), 7)
        self.run_install('--host', 'omp', '--profiles', success=False)

    def test_codex_native_personalities(self):
        self.run_install('--host', 'codex', '--skill', 'modern-cpp', '--profiles')
        root = self.home / '.codex'
        agents = list((root / 'agents').glob('*.toml'))
        profiles = list(root.glob('engineering-*.config.toml'))
        self.assertEqual(len(agents), 7)
        self.assertEqual(len(profiles), 8)
        for command in ['reverse-engineer', 'reverse-tools', 'codex-reverse']:
            self.assertTrue((self.home / '.local/bin' / command).is_symlink())
        self.assertFalse((root / 'config.toml').exists())
        for path in agents + profiles:
            self.assertTrue(path.is_symlink())
        self.assertIn('sandbox_mode = "read-only"', (root / 'engineering-reviewer.config.toml').read_text())
        self.assertNotIn('sandbox_mode', (root / 'agents/reviewer.toml').read_text())

    def test_forge_selection_filters_only_platform_workflows(self):
        for forge, expected, absent in [('github', 'gh-fix-ci', 'glab'), ('gitlab', 'glab', 'gh-fix-ci')]:
            result = self.run_install('--host', 'codex', '--forge', forge, '--dry-run', '--json')
            names = {e['name'] for e in json.loads(result.stdout)}
            self.assertIn(expected, names)
            self.assertNotIn(absent, names)
            self.assertIn('modern-cpp', names)
        plan = json.loads(self.run_install('--host', 'codex', '--forge', 'none', '--dry-run', '--json').stdout)
        self.assertFalse({'glab', 'gh-fix-ci', 'gh-address-comments'} & {e['name'] for e in plan})
        self.assertEqual(list(self.home.iterdir()), [])

    def test_explicit_forge_conflict_fails_before_writing(self):
        self.run_install('--host', 'codex', '--forge', 'gitlab', '--skill', 'gh-fix-ci', success=False)
        self.assertEqual(list(self.home.iterdir()), [])

    def test_forge_filter_preserves_existing_other_platform(self):
        self.run_install('--host', 'codex', '--skill', 'gh-fix-ci')
        previous = self.home / '.codex/skills/gh-fix-ci'
        self.run_install('--host', 'codex', '--forge', 'gitlab', '--bundle', 'gitlab-workflows')
        self.assertTrue(previous.is_symlink())
        self.assertTrue((self.home / '.codex/skills/glab/SKILL.md').is_file())

    def test_unknown_selection_rejected(self):
        self.run_install('--host', 'codex', '--skill', 'does-not-exist', success=False)
        self.assertEqual(list(self.home.iterdir()), [])

    def test_restore_preserves_later_user_change(self):
        self.run_install('--host', 'codex', '--skill', 'modern-cpp')
        target = self.home / '.codex/skills/modern-cpp'
        target.unlink()
        target.mkdir()
        (target / 'SKILL.md').write_text('later change')
        record = next(self.home.glob('.local/state/engineering-skills/backups/*/install.json'))
        subprocess.run([sys.executable, str(ROOT / 'scripts/restore-install.py'), str(record)], check=True, capture_output=True)
        self.assertEqual((target / 'SKILL.md').read_text(), 'later change')

    def test_bootstrap_from_git_via_stdin(self):
        origin = self.home / 'test origin'
        subprocess.run(['git', 'clone', '--quiet', '--', str(ROOT), str(origin)], check=True, capture_output=True)
        subprocess.run(['git', '-C', str(origin), 'checkout', '--quiet', '-B', 'main'], check=True, capture_output=True)
        checkout = self.home / 'downloaded checkout'
        result = subprocess.run(
            ['sh', '-s', '--', '--repo', origin.as_uri(), '--install-dir', str(checkout),
             '--host', 'codex', '--home', str(self.home), '--skill', 'modern-cpp'],
            input=(ROOT / 'install.sh').read_text(), env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        target = self.home / '.codex/skills/modern-cpp'
        self.assertTrue(target.is_symlink())
        self.assertTrue(str(target.resolve()).startswith(str(checkout)))

    def test_workstation_installs_and_refreshes_four_hosts(self):
        env = dict(self.env, HOME=str(self.home))
        for _ in range(2):
            subprocess.run(['sh', str(ROOT / 'install.sh'), '--checkout', str(ROOT),
                            '--workstation'], env=env, check=True, capture_output=True)
        for host, guide in [('.codex', 'AGENTS.md'), ('.config/opencode', 'AGENTS.md'),
                            ('.omp/agent', 'AGENTS.md'), ('.claude', 'CLAUDE.md')]:
            folder = self.home / host
            self.assertTrue((folder / 'skills/build-project-index/SKILL.md').is_file())
            self.assertEqual((folder / guide).read_text().count('<!-- engineering-skills:routing -->'), 1)

    def test_bootstrap_offline_checkout(self):
        result = subprocess.run(['sh', str(ROOT / 'install.sh'), '--checkout', str(ROOT), '--host', 'omp', '--home', str(self.home), '--skill', 'modern-cpp'], env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.home / '.omp/agent/skills/modern-cpp/SKILL.md').is_file())


if __name__ == '__main__':
    unittest.main()
