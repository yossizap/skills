# SPDX-License-Identifier: Apache-2.0
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluations/ci"))
try:
    from merge_retry import merge
finally:
    sys.path.pop(0)


def row(arm, stage):
    return dict(model="9b", case="cli", stage=stage, arm=arm, accepted=False)


class RetryMergeTests(unittest.TestCase):
    def run_merge(self, old, new):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name, rows in (("old", old), ("new", new)):
                (root / name).write_text("".join(json.dumps(r) + "\n" for r in rows))
            merge(root / "old", root / "new", "9b", "cli", "skills", root / "out")
            return [json.loads(line) for line in (root / "out").read_text().splitlines()]

    def test_merges_missing_arm(self):
        old = [row(arm, stage) for arm in ("baseline", "personality", "combined")
               for stage in ("create", "use")]
        merged = self.run_merge(old, [row("skills", s) for s in ("create", "use")])
        self.assertEqual(len(merged), 8)
        self.assertEqual({(r["arm"], r["stage"]) for r in merged},
                         {(a, s) for a in ("baseline", "skills", "personality", "combined")
                          for s in ("create", "use")})

    def test_replaces_partial_arm(self):
        old = [row(arm, stage) for arm in ("baseline", "personality", "combined")
               for stage in ("create", "use")] + [row("skills", "create")]
        merged = self.run_merge(old, [row("skills", s) for s in ("create", "use")])
        self.assertEqual(len(merged), 8)

    def test_rejects_complete_arm(self):
        old = [row(arm, stage) for arm in ("baseline", "skills", "personality", "combined")
               for stage in ("create", "use")]
        with self.assertRaisesRegex(ValueError, "already complete"):
            self.run_merge(old, [row("skills", s) for s in ("create", "use")])

    def test_rejects_incomplete_and_malformed_rows(self):
        old = [row(arm, stage) for arm in ("baseline", "personality", "combined")
               for stage in ("create", "use")]
        for retry in ([row("skills", "create")],
                      [row("skills", "create"), row("skills", "create")],
                      [row("skills", "create"), row("baseline", "use")],
                      [row("skills", "create"), dict(row("skills", "use"), model="4b")],
                      [row("skills", "create"), dict(row("skills", "use"), accepted=1)]):
            with self.subTest(retry=retry), self.assertRaises(ValueError):
                self.run_merge(old, retry)
