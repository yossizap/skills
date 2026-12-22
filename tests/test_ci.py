# SPDX-License-Identifier: Apache-2.0
import contextlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from evaluations.ci import live


class ProbeTests(unittest.TestCase):
    def test_every_option_can_be_reversed(self):
        for role, skill, cases in live.CASES.values():
            self.assertTrue((live.ROOT / f"skills/{skill}/SKILL.md").is_file())
            self.assertTrue(
                (live.ROOT / f"profiles/current/agents/{role}.md").is_file()
            )
            for q, key in cases:
                self.assertEqual(
                    live.reverse_options(*live.reverse_options(q, key)), (q, key)
                )

    def test_limits_precede_inference(self):
        with (
            patch.dict(os.environ, {"ALLOW_METERED": "no"}),
            patch.object(live, "ask") as ask,
        ):
            for flags in [
                ["--budget", "1"],
                ["--engine", "codex"],
                ["--engine", "copilot"],
            ]:
                with (
                    patch.object(sys, "argv", ["live", "--output", "unused", *flags]),
                    contextlib.redirect_stderr(io.StringIO()),
                    self.assertRaises(SystemExit),
                ):
                    live.main()
            ask.assert_not_called()

    def test_paired_schedule(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "trial"
            with (
                patch.object(
                    sys,
                    "argv",
                    [
                        "live",
                        "--output",
                        str(log),
                        "--suite",
                        "writing",
                        "--repetitions",
                        "2",
                    ],
                ),
                patch.object(live, "ask", return_value=("A", {})),
                contextlib.redirect_stdout(io.StringIO()),
            ):
                live.main()
            rows = list(map(json.loads, log.read_text().splitlines()))
            self.assertEqual(
                [r["arm"] for r in rows], ["baseline", "skills", "skills", "baseline"]
            )
            self.assertEqual([r["correct"] for r in rows], [False, False, True, True])


class EngineeringDecisions(unittest.TestCase):
    def test_all_changed_skills_both_orders(self):
        fixture = live.engineering_cases()
        self.assertEqual(len(fixture), 14)
        labels = {
            line.split("\t")[0]
            for line in (live.ROOT / "evaluations/routing/engineering-changes.tsv")
            .read_text()
            .splitlines()
        }
        self.assertEqual(set(fixture), labels - {"NONE"})
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "cases.jsonl"
            flags = [
                "live",
                "--suite",
                "engineering",
                "--scope",
                "extended",
                "--condition",
                "pair",
                "--repetitions",
                "2",
                "--budget",
                "168",
                "--output",
                str(path),
            ]
            with (
                patch.object(sys, "argv", flags),
                patch.object(live, "ask", return_value=("A", {})),
                contextlib.redirect_stdout(io.StringIO()),
            ):
                live.main()
            rows = [json.loads(line) for line in path.read_text().splitlines()]
            self.assertEqual(len(rows), 168)
            self.assertEqual(sum(row["correct"] for row in rows), 84)
            self.assertEqual(
                len({(r["case"], r["arm"], r["repeat"]) for r in rows}), 168
            )
            from evaluations.ci.regrade_engineering import grade

            self.assertEqual(len(list(grade(rows))), 42)
            for invalid in (
                rows[:-1],
                rows + rows[:1],
                [dict(rows[0], correct=not rows[0]["correct"])] + rows[1:],
            ):
                with self.assertRaises(ValueError):
                    list(grade(invalid))
            from evaluations.ci.regrade_engineering import markdown

            partial = list(grade(rows[:-1], partial=True))
            self.assertEqual(len(partial), 41)
            self.assertEqual(
                list(markdown(partial))[-1], "| Total | 41 | 0 | 0 | 0 | 0 |"
            )
            from evaluations.ci.decision_report import summarize

            named = [dict(r, model="demo") for r in rows]
            report = summarize(named[:-1], partial=True)
            self.assertEqual(report["total"]["matched"], 41)
            self.assertEqual(report["total"]["planned"], 42)
            self.assertEqual(sum(r["matched"] for r in report["levels"].values()), 41)
            self.assertIsNone(report["metrics"]["skills"]["tokens"])
            with self.assertRaises(ValueError):
                summarize(named[:-1])
            with self.assertRaises(ValueError):
                summarize([dict(named[0], model="other")] + named[1:])
