"""Offline replay checks for the sanitized personality pilot artifact."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "evaluations/personality/results.jsonl"
REPORT = ROOT / "evaluations/personality/report.py"


def report(path):
    return subprocess.run(
        [sys.executable, str(REPORT), str(path)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )


class PersonalityPilotReplay(unittest.TestCase):
    def test_public_replay_and_rejections(self):
        self.assertTrue(PUBLIC.is_file(), "committed public pilot export is missing")
        rows = [json.loads(line) for line in PUBLIC.read_text().splitlines()]
        self.assertEqual(len(rows), 112)
        self.assertEqual(
            len({(r["group"], r["case"], r["variant"], r["thinking"]) for r in rows}),
            112,
        )
        self.assertEqual({r["group"] for r in rows},
                         {"architecture", "writing", "routing", "navigation", "code"})
        self.assertEqual({r["case"] for r in rows if r["group"] == "code"},
                         {"sat", "even"})
        for row in rows:
            self.assertNotIn("answer", row)
            self.assertNotIn("reasoning_content", row)
            self.assertNotIn("reasoning", row)
        ok = report(PUBLIC)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn("14 matched cases", ok.stdout)

        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.jsonl"
            altered = [dict(row) for row in rows]
            altered[0]["thinking_seen"] = not altered[0]["thinking"]
            path.write_text("".join(json.dumps(row) + "\n" for row in altered))
            mismatch = report(path)
            self.assertNotEqual(mismatch.returncode, 0)
            self.assertIn("mode mismatch", mismatch.stderr)

            path.write_text(PUBLIC.read_text() + json.dumps(rows[0]) + "\n")
            duplicate = report(path)
            self.assertNotEqual(duplicate.returncode, 0)
            self.assertIn("duplicate cell", duplicate.stderr)


if __name__ == "__main__":
    unittest.main()
