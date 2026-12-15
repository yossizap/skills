# SPDX-License-Identifier: Apache-2.0
import json
import os
from pathlib import Path
import runpy
import tempfile
import importlib.util
import unittest
from unittest.mock import patch

try:
    import tomllib
except ImportError:
    tomllib = None

ROOT = Path(__file__).resolve().parents[1]


class PersonalityTests(unittest.TestCase):
    def test_investigation_roles_allow_approval_gated_shell_and_keep_codex_read_only(self):
        for role in ('researcher', 'reviewer'):
            source = (ROOT / 'profiles/current/agents' / (role + '.md')).read_text()
            self.assertIn("- action: bash\n  resource: '*'\n  effect: ask", source)
            self.assertIn('Use read-only shell inspection', source)
            agent = (ROOT / 'profiles/codex/agents' / (role + '.toml')).read_text()
            self.assertIn('Use read-only shell inspection', agent)
            self.assertNotIn('sandbox_mode =', agent)
            primary = (ROOT / 'profiles/codex/primary' / ('engineering-' + role + '.config.toml')).read_text()
            self.assertTrue(primary.startswith('sandbox_mode = "read-only"\n'))

    @unittest.skipIf(tomllib is None, 'TOML validation runs on Python 3.11+')
    def test_native_codex_schema_and_inheritance(self):
        roles = {'orchestrator', 'builder', 'planner', 'designer', 'researcher', 'reviewer', 'reverse-engineer'}
        files = list((ROOT / 'profiles/codex/agents').glob('*.toml'))
        self.assertEqual({p.stem for p in files}, roles)
        for path in files:
            data = tomllib.loads(path.read_text())
            self.assertEqual(data['name'], path.stem)
            self.assertTrue(data['description'])
            self.assertTrue(data['developer_instructions'])
            for field in ['model', 'model_provider', 'sandbox_mode', 'approval_policy', 'mcp_servers']:
                self.assertNotIn(field, data)
        reversing = tomllib.loads((ROOT / 'profiles/codex/primary/engineering-reversing.config.toml').read_text())
        self.assertTrue(reversing['mcp_servers']['rea']['enabled'])
        self.assertTrue(reversing['mcp_servers']['ghidra']['enabled'])

    def test_opencode_launch_preserves_original_and_relative_resources(self):
        spec = importlib.util.spec_from_file_location('launch', ROOT / 'scripts/start-reversing.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory)
            original = '{/* keep me */ "model":"https://existing/provider", "default_agent":"builder", "mcp":{"servers":{"rea":{"command":["node","rea"]},"ghidra":{"disabled":true},"other":{"disabled":true},}},}'
            (source / 'opencode.jsonc').write_text(original)
            (source / 'agents').mkdir()
            captured = []
            def launch(command, env):
                scratch = Path(env['OPENCODE_CONFIG_DIR'])
                data = json.loads((scratch / 'opencode.jsonc').read_text())
                self.assertEqual(data['model'], 'https://existing/provider')
                self.assertEqual(data['default_agent'], 'builder')
                self.assertFalse(data['mcp']['servers']['rea']['disabled'])
                self.assertFalse(data['mcp']['servers']['ghidra']['disabled'])
                self.assertTrue(data['mcp']['servers']['other']['disabled'])
                self.assertEqual((scratch / 'agents').resolve(), source / 'agents')
                captured.append(scratch)
                return 0
            argv = ['start-reversing.py', '--host', 'opencode', '--', '/tmp/project with spaces']
            with patch.dict(os.environ, {'OPENCODE_CONFIG_DIR': str(source)}), patch('sys.argv', argv), patch('subprocess.call', side_effect=launch):
                self.assertEqual(module.main(), 0)
            self.assertEqual((source / 'opencode.jsonc').read_text(), original)
            self.assertFalse(captured[0].exists())

    def test_codex_launch_uses_selected_profile_and_preserves_arguments(self):
        argv = ['start-reversing.py', '--host', 'codex', '--', '-C', '/tmp/project with spaces']
        with patch('sys.argv', argv), patch('os.execvpe') as execute:
            with self.assertRaises(SystemExit) as exit_state:
                runpy.run_path(str(ROOT / 'scripts/start-reversing.py'), run_name='__main__')
            self.assertEqual(exit_state.exception.code, 0)
        self.assertEqual(execute.call_args[0][1], ['codex', '--config', 'mcp_servers.rea.enabled=true', '--config', 'mcp_servers.ghidra.enabled=true', '-C', '/tmp/project with spaces'])

    def test_short_commands_select_host_and_forward_native_flags(self):
        spec = importlib.util.spec_from_file_location('short_launch', ROOT / 'scripts/start-reversing.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for executable, host in [('codex-reverse', 'codex'), ('reverse-engineer', 'codex')]:
            argv = [executable, '-C', '/tmp/project with spaces']
            with patch('sys.argv', argv), patch('shutil.which', return_value='/bin/codex'), patch('os.execvpe') as execute:
                self.assertEqual(module.main(), 0)
            expected = [host]
            if executable == 'reverse-engineer':
                expected += ['-p', 'engineering-reverse-engineer']
            expected += ['--config', 'mcp_servers.rea.enabled=true', '--config', 'mcp_servers.ghidra.enabled=true', '-C', '/tmp/project with spaces']
            self.assertEqual(execute.call_args[0][1], expected)

    def test_tools_command_preserves_selected_codex_personality(self):
        argv = ['reverse-tools', '--host', 'codex', '-p', 'engineering-planner']
        with patch('sys.argv', argv), patch('os.execvpe') as execute:
            with self.assertRaises(SystemExit):
                runpy.run_path(str(ROOT / 'scripts/start-reversing.py'), run_name='__main__')
        command = execute.call_args[0][1]
        self.assertEqual(command[-2:], ['-p', 'engineering-planner'])
        self.assertNotIn('engineering-reverse-engineer', command)
        self.assertIn('mcp_servers.rea.enabled=true', command)
