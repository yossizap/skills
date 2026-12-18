# SPDX-License-Identifier: Apache-2.0
"""Small offline checks for the matched personality pilot."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

PILOT = Path(__file__).with_name("pilot.py")
spec = importlib.util.spec_from_file_location("pilot", PILOT)
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)


class PilotTests(unittest.TestCase):
    def test_cases_and_schedule(self):
        cases = list(pilot.cases())
        self.assertEqual(len(cases), 12)
        self.assertEqual(
            [(g, n) for g, n, *_ in cases if g == "writing"],
            [("writing", "1"), ("writing", "8"), ("writing", "18")],
        )
        cells = list(pilot.schedule())
        self.assertEqual(len(cells), 96)
        self.assertEqual(len({(g, n, v, t) for g, n, _, _, _, _, v, t in cells}), 96)
        for group, name, *_ in cases:
            self.assertEqual(
                {(v, t) for g, n, _, _, _, _, v, t in cells if (g, n) == (group, name)},
                {(v, t) for v in pilot.VARIANTS for t in (False, True)},
            )

    def test_context_and_exact_scoring(self):
        group, name, skill, prompt, key, role = next(pilot.cases())
        self.assertEqual(
            pilot.context(group, skill, role, "no_role"),
            pilot.suite.guidance("skills", skill, role),
        )
        self.assertFalse(pilot.score(group, "12 extra", "12"))
        routing = next(c for c in pilot.cases() if c[0] == "routing")
        self.assertEqual(
            pilot.context("routing", routing[2], routing[5], "no_role"),
            "\n" + routing[2],
        )
        self.assertEqual(
            pilot.context("routing", routing[2], routing[5], "current"),
            pilot.suite.guidance("personality", "", routing[5]) + "\n" + routing[2],
        )
        self.assertFalse(
            any(
                line.lstrip().startswith(">")
                for line in pilot.context(group, skill, role, "no_quotes").splitlines()
                if line not in pilot.suite.guidance("skills", skill, role).splitlines()
            )
        )

    def test_mock_run_resume_and_export(self):
        one = next(pilot.schedule())
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "local.jsonl"
            with patch.object(pilot, "schedule", return_value=[one]), patch.object(
                pilot.socket, "create_connection"
            ), patch.object(
                pilot,
                "generate",
                return_value=dict(
                    answer="12",
                    usage={
                        "prompt_tokens": 10,
                        "completion_tokens": 2,
                        "total_tokens": 12,
                    },
                    thinking_seen=True,
                    stop="stop",
                ),
            ) as gen:
                pilot.run(output, "mock")
                pilot.run(output, "mock")
                self.assertEqual(gen.call_count, 1)
            rows = [json.loads(x) for x in output.read_text().splitlines()]
            self.assertEqual(len(rows), 1)
            self.assertTrue(rows[0]["accepted"])
            self.assertTrue(rows[0]["thinking_seen"])
            self.assertEqual(rows[0]["status"], "complete")
            public = Path(tmp) / "public.jsonl"
            pilot.export(output, public)
            self.assertNotIn("answer", json.loads(public.read_text()))
            with patch.object(pilot, "schedule", return_value=[one]), patch.object(
                pilot.socket, "create_connection"
            ):
                with self.assertRaisesRegex(ValueError, "incompatible resume"):
                    pilot.run(output, "another-model")


if __name__ == "__main__":
    unittest.main()
