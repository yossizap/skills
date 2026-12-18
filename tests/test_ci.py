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
        with patch.dict(os.environ, {"ALLOW_METERED": "no"}), patch.object(
            live, "ask"
        ) as ask:
            for flags in [
                ["--budget", "1"],
                ["--engine", "codex"],
                ["--engine", "copilot"],
            ]:
                with patch.object(
                    sys, "argv", ["live", "--output", "unused", *flags]
                ), contextlib.redirect_stderr(io.StringIO()), self.assertRaises(
                    SystemExit
                ):
                    live.main()
            ask.assert_not_called()

    def test_paired_schedule(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "trial"
            with patch.object(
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
            ), patch.object(
                live, "ask", return_value=("A", {})
            ), contextlib.redirect_stdout(
                io.StringIO()
            ):
                live.main()
            rows = list(map(json.loads, log.read_text().splitlines()))
            self.assertEqual(
                [r["arm"] for r in rows], ["baseline", "skills", "skills", "baseline"]
            )
            self.assertEqual([r["correct"] for r in rows], [False, False, True, True])
