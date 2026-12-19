# SPDX-License-Identifier: Apache-2.0
"""Offline checks for the standalone project-index skill query helper."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugins/engineering-methods/skills/build-project-index"


class ProjectIndexSkillTests(unittest.TestCase):
    def test_catalog_counts_follow_manifest(self):
        manifest = json.loads((ROOT / "skills-manifest.json").read_text())
        skills = manifest["skills"]
        bundle_count = sum(row["plugin"] == "engineering-methods" for row in skills)
        total_bundles = len({row["plugin"] for row in skills})
        readme = (ROOT / "README.md").read_text()
        self.assertIn(f"**{len(skills)} skills in {total_bundles} topic bundles**", readme)
        self.assertRegex(readme, rf"\[engineering-methods\].*\| {bundle_count} \|")

    def test_standalone_scip_queries_are_bounded_and_classified(self):
        with tempfile.TemporaryDirectory() as temporary:
            installed = Path(temporary) / "build-project-index"
            shutil.copytree(SKILL, installed)
            payload = {
                "documents": [
                    {
                        "relative_path": "src/work.py",
                        "occurrences": [
                            {
                                "symbol": "scip python pkg 1.0 work().",
                                "range": [4, 0, 4, 4],
                                "symbol_roles": 1,
                            },
                            {
                                "symbol": "scip python pkg 1.0 work().",
                                "range": [12, 2, 12, 6],
                                "symbol_roles": 0,
                            },
                        ],
                        "symbols": [
                            {
                                "symbol": "scip python pkg 1.0 work().",
                                "relationships": [
                                    {
                                        "symbol": "scip python pkg 1.0 base().",
                                        "is_reference": True,
                                    }
                                ],
                            }
                        ],
                    },
                    {
                        "relative_path": "src/other.py",
                        "occurrences": [
                            {
                                "symbol": "local 0",
                                "range": [0, 0, 0, 1],
                                "symbol_roles": 1,
                            },
                            {
                                "symbol": "local 0",
                                "multi_line_range": {"start_character": 2},
                                "symbol_roles": 0,
                            },
                        ],
                    },
                ],
            }
            index = Path(temporary) / "fixture.json"
            index.write_text(json.dumps(payload))
            script = installed / "scripts/query_scip.py"
            listed = subprocess.run(
                [sys.executable, str(script), str(index), "--contains", "work"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(listed.returncode, 0, listed.stderr)
            self.assertEqual(listed.stdout.strip(), "scip python pkg 1.0 work().")
            exact = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    str(index),
                    "--symbol",
                    "scip python pkg 1.0 work().",
                    "--limit",
                    "2",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(exact.returncode, 0, exact.stderr)
            self.assertIn("src/work.py:5 definition", exact.stdout)
            self.assertIn("src/work.py:13 reference", exact.stdout)
            self.assertIn("TRUNCATED: 1 more matches", exact.stdout)
            ambiguous = subprocess.run(
                [sys.executable, str(script), str(index), "--symbol", "local 0"],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(ambiguous.returncode, 0)
            self.assertIn("require --path", ambiguous.stderr)
            local = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    str(index),
                    "--symbol",
                    "local 0",
                    "--path",
                    "src/other.py",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(local.returncode, 0, local.stderr)
            self.assertIn("src/other.py:1 definition", local.stdout)
            self.assertIn("src/other.py:1 reference", local.stdout)


if __name__ == "__main__":
    unittest.main()
