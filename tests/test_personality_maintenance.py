# SPDX-License-Identifier: Apache-2.0
"""Offline checks for the sanitized maintenance report."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPORT = (
    Path(__file__).resolve().parents[1]
    / "evaluations/personality/maintenance_report.py"
)
RESULTS = REPORT.with_name("maintenance-results.jsonl")
MARKDOWN = REPORT.with_name("maintenance-results.md")
PUBLIC_FIELDS = {
    "accepted",
    "arm",
    "checks",
    "context_hash",
    "did_edits",
    "done",
    "failed_shell_commands",
    "first_action",
    "first_step_empty",
    "grader_revision",
    "model",
    "name",
    "precheck",
    "seconds",
    "seed",
    "seed_hash",
    "shell_calls",
    "stops",
    "task_hash",
    "termination",
    "thinking_flags",
    "thinking_seen",
    "truncations",
    "turns",
    "unknown_shell_exits",
    "usage",
}


def rows():
    result = []
    for name in ("queue", "library", "cli"):
        for arm in ("skills", "combined"):
            accepted = name == "queue" and arm == "combined"
            result.append(
                dict(
                    name=name,
                    seed="role",
                    arm=arm,
                    model="fixture-model",
                    seed_hash="a" * 64,
                    task_hash="b" * 64,
                    context_hash=("c" if arm == "skills" else "d") * 64,
                    precheck={"old": True, "new": False},
                    checks={"old": True, "new": accepted},
                    accepted=accepted,
                    did_edits=accepted,
                    done=not accepted,
                    termination="truncated" if accepted else "done",
                    thinking_seen=True,
                    thinking_flags=[True, True],
                    stops=["stop", "length"] if accepted else ["stop", "stop"],
                    turns=2,
                    shell_calls=1,
                    failed_shell_commands=0,
                    unknown_shell_exits=0,
                    truncations=int(accepted),
                    usage={
                        "prompt_tokens": 100,
                        "completion_tokens": 20,
                        "total_tokens": 120,
                    },
                    seconds=1.25,
                )
            )
    return result


def invoke(data):
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "maintenance-results.jsonl"
        path.write_text("\n".join(json.dumps(row) for row in data) + "\n")
        return subprocess.run(
            [sys.executable, str(REPORT), str(path)],
            capture_output=True,
            text=True,
            check=False,
        )


class MaintenanceReportTests(unittest.TestCase):
    def test_committed_report_is_fresh_and_public(self):
        rows = [json.loads(line) for line in RESULTS.read_text().splitlines()]
        self.assertEqual(len(rows), 6)
        for row in rows:
            self.assertEqual(set(row), PUBLIC_FIELDS)
            self.assertEqual(set(row["checks"]), {"old", "new"})
            self.assertEqual(set(row["precheck"]), {"old", "new"})
            self.assertEqual(
                set(row["usage"]),
                {"prompt_tokens", "completion_tokens", "total_tokens"},
            )
        result = subprocess.run(
            [sys.executable, str(REPORT), str(RESULTS)],
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        self.assertEqual(result.stdout, MARKDOWN.read_bytes())

    def test_report_summarizes_sanitized_matched_rows(self):
        data = rows()
        data[0]["private_trace"] = "private fixture text"
        result = invoke(data)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Combined vs skills: **1 wins, 0 losses, 2 ties**", result.stdout)
        self.assertIn(
            "| queue | combined | yes | yes | yes | yes | no | truncated | yes | "
            "100 | 20 | 1.25 | 1 | 0 | 0 | 1 |",
            result.stdout,
        )
        self.assertNotIn("private fixture text", result.stdout)

    def test_report_rejects_missing_duplicate_and_invalid_rows(self):
        self.assertNotEqual(invoke(rows()[:-1]).returncode, 0)
        duplicated = rows() + [rows()[0]]
        self.assertIn("duplicate cell", invoke(duplicated).stderr)
        changes = (
            ("task_hash", "f" * 64, "task_hash mismatch"),
            ("accepted", False, "accepted disagrees"),
            ("termination", "unknown", "invalid termination"),
            ("thinking_flags", [True, False], "missing or mixed thinking"),
            ("thinking_seen", False, "missing or mixed thinking"),
            ("stops", ["stop"], "stops disagree with turns"),
            ("truncations", 0, "truncations disagree with stops"),
            ("context_hash", "c" * 64, "arms share context hash"),
        )
        for field, value, expected in changes:
            with self.subTest(field=field):
                bad = rows()
                bad[1][field] = value
                self.assertIn(expected, invoke(bad).stderr)


if __name__ == "__main__":
    unittest.main()
