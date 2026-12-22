# SPDX-License-Identifier: Apache-2.0
import json
from pathlib import Path
import runpy
import sqlite3
import subprocess
import sys
import tempfile
import unittest

SKILLS = Path(__file__).resolve().parents[1] / "skills"
FAT = SKILLS / "maintain-acceptance-tests"


class Examples(unittest.TestCase):
    def test_revision_and_retest(self):
        data = json.loads((FAT / "example.json").read_text())
        render = runpy.run_path(str(FAT / "acceptance.py"))["render"]
        original, status = render(**data)
        self.assertEqual(status, 1)
        for item in [
            "t2: interrupted, t3: fail",
            "outside scope",
            "| C | 10 | missing |",
        ]:
            self.assertIn(item, original)
        data["attempts"].append(["t5", data["scope"], "B", 10])
        self.assertIn("t3: fail, t5: pass", render(**data)[0])
        data["scope"] = ["R2", "build2", "device"]
        self.assertEqual(render(**data)[0].count("missing"), 3)
        data["cases"][1][-1] = 11
        data["attempts"] = [[c, data["scope"], c, n] for c, _, n in data["cases"]]
        self.assertEqual(render(**data)[1], 0)
        data["attempts"][1][-1] = 10
        self.assertEqual(render(**data)[1], 1)
        data["attempts"].append(data["attempts"][0])
        with self.assertRaises(ValueError):
            render(**data)
        self.assertEqual(
            render(**json.loads((FAT / "example.json").read_text()))[0], original
        )

    def test_boundary(self):
        check = runpy.run_path(
            str(SKILLS / "organize-agent-ready-repository/boundary.py")
        )["violations"]
        with tempfile.TemporaryDirectory() as root:
            pkg = Path(root) / "product"
            core = pkg / "core"
            core.mkdir(parents=True)
            source = core / "compute.py"
            source.write_text("from .. import views\nimport product.cli as cli\n")
            self.assertEqual(len(list(check(pkg))), 2)
            source.write_text("from .. import types\n")
            self.assertEqual(list(check(pkg)), [])

    def test_installed_example(self):
        with tempfile.TemporaryDirectory() as root:
            run = subprocess.run(
                [sys.executable, "-I", str(SKILLS / "author-api-examples/versions.py")],
                cwd=root,
                capture_output=True,
                text=True,
            )
            if "No module named 'packaging'" in run.stderr:
                self.skipTest("optional packaging dependency")
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertIn("Versions: ['1.9', '1.10rc1', '1.10']", run.stdout)
            self.assertIn("Invalid version: 'next'", run.stdout)
            self.assertIn("Corrected: ['1.9', '1.10rc1', '1.10', '2.0']", run.stdout)

    def test_guides(self):
        try:
            results = runpy.run_path(
                str(SKILLS / "build-project-index/scripts/guide_trial.py")
            )["trial"]()
        except sqlite3.OperationalError as exc:
            if "no such module: fts5" in str(exc):
                self.skipTest("SQLite without FTS5")
            raise
        self.assertEqual(results["stale align"], (["current"], []))
        for key, (direct, indexed) in results.items():
            if key.startswith("rebuilt"):
                self.assertCountEqual(direct, indexed)

    def test_acceptance_cli_status_does_not_imply_approval(self):
        with tempfile.TemporaryDirectory() as folder:
            fixture = Path(folder) / "fixture.json"
            cmd = [sys.executable, str(FAT / "acceptance.py"), str(fixture)]
            fixture.write_text((FAT / "example.json").read_text())
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            self.assertEqual(result.returncode, 1)
            self.assertIn("Sign-off: not assessed.", result.stdout)
            fixture.write_text('{"scope": [], "cases": [], "attempts": []}')
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")

    def test_offline_browser(self):
        import os
        if os.environ.get('SKILLS_TEST_BROWSER') != '1':
            self.skipTest('set SKILLS_TEST_BROWSER=1 with Plotly, Node, Playwright and Chrome')
        example = SKILLS / 'create-viz/examples'
        with tempfile.TemporaryDirectory() as root:
            report = Path(root) / 'report'
            subprocess.run([sys.executable, str(example / 'offline.py'), str(report)], check=True, timeout=30)
            subprocess.run(['node', str(example / 'check.cjs'), str(report / 'index.html')], check=True, timeout=60)
