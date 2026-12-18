# SPDX-License-Identifier: Apache-2.0
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluations/ci"))
try:
    from compare_results import ARMS, PROJECTS, costs, load
finally:
    sys.path.pop(0)


class CoverageTests(unittest.TestCase):
    def test_paired_projects(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for model in ("4b", "9b"):
                for case in PROJECTS:
                    path = root / f"{model}-{case}" / "results.jsonl"
                    path.parent.mkdir()
                    rows = [
                        json.dumps(
                            dict(
                                case=case,
                                model=model,
                                stage=stage,
                                arm=arm,
                                accepted=False,
                            )
                        )
                        for stage in ("create", "use")
                        for arm in ARMS
                    ]
                    path.write_text("\n".join(rows))
            self.assertEqual(len(load(root, "projects")), 64)
            for bad in (rows[1:], rows + [rows[0]], rows[1:] + [rows[1]]):
                path.write_text("\n".join(bad))
                with self.assertRaises(ValueError):
                    load(root, "projects")

    def test_costs(self):
        call = dict(usage=dict(total_tokens=100), seconds=3)
        self.assertEqual(costs(call), (3, 100, 1))
        self.assertEqual(
            costs(dict(trace=dict(seconds=6, calls=[call, call]))), (6, 200, 2)
        )
