# SPDX-License-Identifier: Apache-2.0
"""Offline replay checks for pinned claim evidence acquisition."""

import importlib.util
import os
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = (
    Path(os.environ["NAVIGATION_FIXTURES"])
    if "NAVIGATION_FIXTURES" in os.environ
    else None
)
MODULE = ROOT / "evaluations/navigation/measure_claims.py"
spec = importlib.util.spec_from_file_location("measure_claims", MODULE)
measure_claims = importlib.util.module_from_spec(spec)
spec.loader.exec_module(measure_claims)


class MeasureClaimsTests(unittest.TestCase):
    def test_rejects_untrusted_case(self):
        with self.assertRaisesRegex(ValueError, "unknown evidence case"):
            measure_claims.measure("../other", FIXTURES)

    @unittest.skipUnless(FIXTURES and FIXTURES.is_dir(), "set NAVIGATION_FIXTURES")
    def test_audio_replay_is_stable_and_cited(self):
        first = measure_claims.measure("audio", FIXTURES)
        self.assertEqual(first, measure_claims.measure("audio", FIXTURES))
        lines = first.splitlines()
        self.assertEqual(len(lines), 6)
        self.assertEqual(
            [re.match(r"A\d+:", line).group() for line in lines],
            [f"A{i}:" for i in range(1, 7)],
        )
        self.assertTrue(all("runs.csv:" in line for line in lines[:5]))
        self.assertIn("report.py stdout=", lines[-1])

    @unittest.skipUnless(FIXTURES and FIXTURES.is_dir(), "set NAVIGATION_FIXTURES")
    def test_gate_trace_is_stable_and_accepted_edge_only(self):
        first = measure_claims.measure("gate", FIXTURES)
        self.assertEqual(first, measure_claims.measure("gate", FIXTURES))
        lines = first.splitlines()
        self.assertEqual(len(lines), 7)
        for index, line in enumerate(lines, 1):
            self.assertTrue(line.startswith(f"E{index}: data={index} "), line)
            self.assertIn("pre_addr=", line)
            self.assertIn("post_addr=", line)
            self.assertIn("enqueue=", line)
            self.assertIn("source=axi_packet_gate.v", line)
            self.assertNotRegex(line, r"\b[xzXZ]\b")


if __name__ == "__main__":
    unittest.main()
