# SPDX-License-Identifier: Apache-2.0
"""Descriptive check action and archived context contracts."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "evaluations/navigation"))

import descriptive_local
import hard_local
import hard_tools


class DescriptiveLocalTests(unittest.TestCase):
    def test_archived_context_matches_public_nine_cell_pilot(self):
        if subprocess.run(
            ["git", "-C", str(ROOT), "cat-file", "-e", "d307913^{commit}"],
            capture_output=True,
        ).returncode:
            self.skipTest("measured commit absent from shallow checkout")
        rows = {
            (row["case"], row["arm"]): row
            for row in map(
                json.loads,
                (ROOT / "evaluations/navigation/hard-local-results.jsonl")
                .read_text()
                .splitlines(),
            )
        }
        for case_id in descriptive_local.ACTIONS:
            with self.subTest(case_id=case_id):
                _, old, role, skill = descriptive_local.context(case_id)
                measured = rows[case_id, "verify"]
                self.assertEqual(descriptive_local.sha(old), measured["guide_sha256"])
                self.assertEqual(role, measured["role_sha256"])
                self.assertEqual(skill, measured["skill_sha256"])

    def test_descriptive_no_argument_action_invokes_same_checker(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "cell.json"
            responses = iter(
                [
                    (
                        {"action": "simulate_fifo"},
                        {
                            "prompt_tokens": 10,
                            "completion_tokens": 2,
                            "total_tokens": 12,
                        },
                        True,
                        "stop",
                    ),
                    (
                        {"action": "final", "answer": "B1", "citations": ["B1"]},
                        {
                            "prompt_tokens": 10,
                            "completion_tokens": 2,
                            "total_tokens": 12,
                        },
                        True,
                        "stop",
                    ),
                ]
            )
            with mock.patch.object(
                hard_local, "generate", side_effect=lambda *_: next(responses)
            ) as gen:
                with mock.patch.object(
                    hard_tools, "verify", return_value="B1: raw observation"
                ) as checker:
                    row = hard_local.run_cell(
                        "bubbles",
                        "verify",
                        Path(directory),
                        None,
                        Path(directory),
                        output,
                        "revision",
                        verify_action="simulate_fifo",
                        guide_override="archived context plus descriptive action",
                    )
            self.assertNotIn(
                "name", gen.call_args_list[0].args[1]["anyOf"][0]["properties"]
            )
            checker.assert_called_once_with("bubbles", Path(directory))
            self.assertEqual(row["actions"][0]["action"], "simulate_fifo")
            self.assertTrue(row["actions"][0]["verify_success"])
            self.assertEqual(row["citation_matches"], ["B1"])


if __name__ == "__main__":
    unittest.main()
