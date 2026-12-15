"""Optional official validator integration stays local and opt-in."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts' / 'validate-skills.py'


class SkillsRefTests(unittest.TestCase):
    def test_default_does_not_need_official_cli(self):
        result = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Validated ', result.stdout)
        self.assertNotIn('skills-ref validated', result.stdout)

    def test_opt_in_calls_official_cli_shape_for_each_skill(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            log = root / 'calls.txt'
            fake = root / 'skills-ref'
            fake.write_text('#!/usr/bin/env python3\nimport os,sys\nfrom pathlib import Path\nPath(os.environ["SKILLS_REF_LOG"]).open("a").write(" ".join(sys.argv[1:])+"\\n")\n')
            fake.chmod(0o755)
            result = subprocess.run([sys.executable, str(SCRIPT), '--skills-ref', '--skills-ref-bin', str(fake)],
                                    env={**os.environ, 'SKILLS_REF_LOG': str(log)}, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            lines = log.read_text().splitlines()
            self.assertTrue(lines)
            self.assertTrue(all(line.startswith('validate ') and line.endswith('SKILL.md') is False for line in lines))
            self.assertIn(f'validate {ROOT / "plugins/knowledge-retention/skills/create-agent-skill"}', lines)
            self.assertIn('skills-ref validated', result.stdout)

    def test_missing_cli_is_an_explicit_error(self):
        result = subprocess.run([sys.executable, str(SCRIPT), '--skills-ref', '--skills-ref-bin',
                                 '/definitely/missing/skills-ref'], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('skills-ref executable not found', result.stderr)


if __name__ == '__main__':
    unittest.main()
