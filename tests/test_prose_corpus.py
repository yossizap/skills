import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "prose_eval", ROOT / "evaluations/prose/run.py"
)
prose = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prose)


class ProseCorpus(unittest.TestCase):
    def test_fixture(self):
        rows = prose.cases()
        self.assertEqual(len(rows), 60)
        self.assertEqual(sum(r["target"] == "keep" for r in rows.values()), 24)

    @unittest.skipUnless(prose.LINT["binary"](), "requires staged native Vale")
    def test_no_clean_warnings_or_coverage_regression(self):
        rows = prose.cases()
        alerts = prose.hints(rows)
        self.assertEqual(
            [i for i in alerts if alerts[i] and rows[i]["target"] == "keep"], []
        )
        for lo, hi, minimum in [(1, 40, 20), (41, 60, 6)]:
            self.assertGreaterEqual(
                sum(bool(alerts[str(i)]) for i in range(lo, hi + 1)), minimum
            )
