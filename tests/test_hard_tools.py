# SPDX-License-Identifier: Apache-2.0
"""Offline checks for bounded hard navigation observations."""

import importlib.util
import os
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "evaluations/navigation/hard_tools.py"
spec = importlib.util.spec_from_file_location("hard_tools", MODULE)
hard_tools = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hard_tools)
FIXTURES = (
    Path(os.environ["NAVIGATION_FIXTURES"])
    if "NAVIGATION_FIXTURES" in os.environ
    else None
)


class HardToolsTests(unittest.TestCase):
    def test_rejects_unknown_case(self):
        with self.assertRaisesRegex(ValueError, "unknown hard case"):
            hard_tools.verify("../other", FIXTURES)

    @unittest.skipUnless(FIXTURES and FIXTURES.is_dir(), "set NAVIGATION_FIXTURES")
    def test_all_observations_are_bounded_stable_and_cited(self):
        for case, prefix in (("bubbles", "B"), ("board", "R"), ("carrier", "C")):
            with self.subTest(case=case):
                first = hard_tools.verify(case, FIXTURES)
                self.assertEqual(first, hard_tools.verify(case, FIXTURES))
                self.assertLessEqual(len(first.encode()), 4096)
                lines = first.splitlines()
                self.assertTrue(lines)
                self.assertEqual(
                    [re.match(r"[BRC]\d+:", line).group() for line in lines],
                    [f"{prefix}{index}:" for index in range(1, len(lines) + 1)],
                )
                self.assertNotIn("/mnt/", first)

    @unittest.skipUnless(FIXTURES and FIXTURES.is_dir(), "set NAVIGATION_FIXTURES")
    def test_bubbles_rejects_changed_executable_input(self):
        old = hard_tools.FIFO_HASHES["fpga/usrp3/lib/fifo/axi_fifo_bram.v"]
        try:
            hard_tools.FIFO_HASHES["fpga/usrp3/lib/fifo/axi_fifo_bram.v"] = "0" * 64
            with self.assertRaisesRegex(RuntimeError, "changed input"):
                hard_tools.preflight("bubbles", FIXTURES)
        finally:
            hard_tools.FIFO_HASHES["fpga/usrp3/lib/fifo/axi_fifo_bram.v"] = old


if __name__ == "__main__":
    unittest.main()
