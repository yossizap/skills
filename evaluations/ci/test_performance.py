# SPDX-License-Identifier: Apache-2.0
"""Regression comparison contract checks."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from performance import BASELINE, compare, render, select_baseline, snapshot, validate


class PerformanceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = json.loads(BASELINE.read_text())

    def test_baseline_coverage_and_scopes(self):
        self.assertEqual(len(self.baseline["cases"]), 672)
        self.assertEqual(len(select_baseline(self.baseline, "projects")), 64)
        self.assertEqual(len(select_baseline(self.baseline, "problems")), 608)
        old, now = compare(self.baseline, select_baseline(self.baseline, "all"))
        self.assertEqual(old, now)

    def test_incompatible_model_and_missing_case(self):
        wrong = copy.deepcopy(self.baseline)
        wrong["models"]["4b"] = "different-model"
        with self.assertRaisesRegex(ValueError, "model identity"):
            select_baseline(wrong, "all")
        missing = copy.deepcopy(self.baseline)
        missing["cases"].pop()
        with self.assertRaisesRegex(ValueError, "missing"):
            compare(missing, self.baseline["cases"])

    def test_named_gain_regression_and_cost(self):
        current = copy.deepcopy(self.baseline)
        pass_case = next(r for r in current["cases"] if r["accepted"])
        fail_case = next(r for r in current["cases"] if not r["accepted"])
        pass_case["accepted"] = False
        fail_case["accepted"] = True
        fail_case["tokens"] += 7
        old, now = compare(current, self.baseline["cases"])
        text = render(None, current, old, now)
        self.assertIn("### Gains", text)
        self.assertIn("### Regressions", text)
        self.assertIn("Changed cases (outcome or cost): 2/672", text)
        self.assertIn("personality vs baseline", text)
        self.assertIn("combined vs skills", text)

    def test_no_raw_text_in_snapshot(self):
        rows = {
            ("4b", "writing", "example", "baseline"): {
                "accepted": True,
                "trace": {
                    "seconds": 1.25,
                    "calls": [{"usage": {"total_tokens": 12}}],
                    "messages": [{"content": "private prompt"}],
                },
            }
        }
        data = snapshot(rows)
        self.assertNotIn("private prompt", json.dumps(data))
        self.assertEqual(data["cases"][0]["tokens"], 12)

    def test_frozen_replay_and_external_baseline(self):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            partial = copy.deepcopy(self.baseline)
            partial["cases"] = select_baseline(partial, "projects")
            current_path = folder / "current.json"
            current_path.write_text(json.dumps(partial))
            cli = Path(__file__).with_name("performance.py")
            subprocess.run(
                [
                    sys.executable,
                    str(cli),
                    "--replay",
                    str(current_path),
                    "--out",
                    str(folder / "frozen"),
                ],
                check=True,
            )
            frozen = (folder / "frozen/report.md").read_text()
            self.assertIn("Frozen reference", frozen)
            self.assertIn("Per-topic scores", frozen)
            self.assertNotIn("Changes against reference", frozen)
            subprocess.run(
                [
                    sys.executable,
                    str(cli),
                    "--replay",
                    str(current_path),
                    "--baseline",
                    str(BASELINE),
                    "--out",
                    str(folder / "compare"),
                ],
                check=True,
            )
            self.assertIn(
                "Changes against reference", (folder / "compare/report.md").read_text()
            )
            partial["cases"].pop()
            current_path.write_text(json.dumps(partial))
            failed = subprocess.run(
                [
                    sys.executable,
                    str(cli),
                    "--replay",
                    str(current_path),
                    "--baseline",
                    str(BASELINE),
                    "--out",
                    str(folder / "bad"),
                ],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn("Incomplete snapshot", failed.stderr)
            failed_frozen = subprocess.run(
                [
                    sys.executable,
                    str(cli),
                    "--replay",
                    str(current_path),
                    "--out",
                    str(folder / "bad-frozen"),
                ],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(failed_frozen.returncode, 0)
            self.assertIn("Incomplete snapshot", failed_frozen.stderr)

    def test_malformed_replay_rows(self):
        bad = copy.deepcopy(self.baseline)
        del bad["cases"][0]["tokens"]
        with self.assertRaisesRegex(ValueError, "Malformed"):
            validate(bad)
        for seconds in (float("nan"), float("inf")):
            bad = copy.deepcopy(self.baseline)
            bad["cases"][0]["seconds"] = seconds
            with self.assertRaisesRegex(ValueError, "Malformed"):
                validate(bad)


if __name__ == "__main__":
    unittest.main()
