"""Offline contract checks for the builder transfer report."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "evaluations/personality/transfer_report.py"
PUBLIC = ROOT / "evaluations/personality/transfer-results.jsonl"
CASES = {
    "cli_exclude": "cli",
    "queue_multiplier": "queue",
    "cli_prefix": "cli",
    "library_add": "library",
    "library_parse": "library",
}


def invoke(rows):
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "scores.jsonl"
        path.write_text("".join(json.dumps(row) + "\n" for row in rows))
        return subprocess.run(
            [sys.executable, str(REPORT), str(path)], capture_output=True, text=True
        )


def fixture():
    rows = []
    for case, seed in CASES.items():
        for arm in ("old", "revised"):
            accepted = arm == "revised"
            rows.append(
                dict(
                    case=case,
                    seed=seed,
                    arm=arm,
                    seed_hash="a" * 64,
                    task_hash=(case.encode().hex() + "0" * 64)[:64],
                    context_hash=("b" if arm == "old" else "c") * 64,
                    role_hash=("d" if arm == "old" else "e") * 64,
                    precheck=dict(old=True, new=False),
                    checks=dict(old=True, new=accepted),
                    accepted=accepted,
                    project_tests=dict(exit_code=0 if accepted else 1, passed=accepted),
                    changes=dict(tests=True),
                    turns=1,
                    truncations=0,
                    thinking_flags=[True],
                    stops=["stop"],
                    usage=dict(prompt_tokens=10, completion_tokens=2, total_tokens=12),
                    seconds=1.25,
                )
            )
    return rows


class BuilderTransferReportTests(unittest.TestCase):
    def test_complete_synthetic_report(self):
        result = invoke(fixture())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("## Repeat", result.stdout)
        self.assertIn("## Fresh tasks", result.stdout)
        self.assertIn("revised: independent 4/4, suite 4/4, joint 4/4", result.stdout)

    def test_rejects_duplicate_missing_and_mismatched_pair(self):
        rows = fixture()
        for changed, message in (
            (rows + [rows[0]], "duplicate cell"),
            (rows[:-1], "missing cells"),
        ):
            result = invoke(changed)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(message, result.stderr)
        changed = fixture()
        changed[1]["task_hash"] = "f" * 64
        result = invoke(changed)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("mismatched pair", result.stderr)

    def test_rejects_score_and_mode_inconsistency(self):
        changed = fixture()
        changed[1]["accepted"] = False
        result = invoke(changed)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("accepted disagrees", result.stderr)
        changed = fixture()
        changed[0]["thinking_flags"] = [False]
        result = invoke(changed)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("thinking mode mismatch", result.stderr)

    @unittest.skipUnless(PUBLIC.is_file(), "committed transfer export not available")
    def test_committed_export(self):
        rows = [json.loads(line) for line in PUBLIC.read_text().splitlines()]
        self.assertEqual(len(rows), 10)
        result = invoke(rows)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
