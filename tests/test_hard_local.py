# SPDX-License-Identifier: Apache-2.0
"""Bounded hard-navigation runner contracts without model calls."""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluations/navigation"))

import hard_local
import hard_tools
from structured_local import search_rg, source_files, tool


class HardLocalTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_file_coverage_for_config_and_rtl(self):
        names = (
            "rpi_defconfig",
            "Kconfig",
            "Makefile",
            "ram_2port_impl.vh",
            "layer.conf",
            "linux-tegra_4.9.bb",
            "extra.bbappend",
            "usb.dtsi",
        )
        for name in names:
            (self.root / name).write_text("owner token\n")
        found = {p.name for p in source_files(self.root)}
        self.assertTrue(set(names).issubset(found))
        self.assertEqual(len(search_rg(self.root, "owner token")), len(names))
        listed, _ = tool(
            self.root, {"action": "files", "pattern": "*defconfig"}, followup=True
        )
        self.assertIn("rpi_defconfig", listed)

    def test_rotation_and_schema_access(self):
        self.assertEqual(
            {arms[i] for arms in hard_local.ORDER.values() for i in (0,)},
            {"rg", "zoekt", "verify"},
        )
        self.assertEqual(hard_local.schema_for("rg", 9), hard_local.FINAL_SCHEMA)
        self.assertIn(
            "verify",
            hard_local.schema_for("verify", 0)["anyOf"][0]["properties"]["action"][
                "enum"
            ],
        )
        self.assertNotIn(
            "verify",
            hard_local.schema_for("rg", 0)["anyOf"][0]["properties"]["action"]["enum"],
        )

    def test_exact_task_and_role_skill_prompt(self):
        from run import case

        messages = hard_local.messages_for("board", "rg")
        self.assertEqual(messages[1]["content"], case("board")["task"])
        self.assertIn("Cite", messages[0]["content"])
        self.assertNotIn("verify(name", messages[0]["content"])
        self.assertIn(
            'verify(name="board")',
            hard_local.messages_for("board", "verify")[0]["content"],
        )

    def test_optional_verify_and_public_replay(self):
        output = self.root / "bubbles-verify.json"
        final = {"action": "final", "answer": "Observed B1.", "citations": ["B1"]}
        responses = iter(
            [
                (
                    {"action": "verify", "name": "bubbles"},
                    {"prompt_tokens": 10, "completion_tokens": 2, "total_tokens": 12},
                    True,
                    "stop",
                ),
                (
                    final,
                    {"prompt_tokens": 20, "completion_tokens": 3, "total_tokens": 23},
                    True,
                    "stop",
                ),
            ]
        )
        with mock.patch.object(
            hard_local, "generate", side_effect=lambda *_: next(responses)
        ):
            with mock.patch.object(
                hard_tools, "verify", return_value="B1: observed edge"
            ):
                row = hard_local.run_cell(
                    "bubbles",
                    "verify",
                    self.root,
                    None,
                    self.root,
                    output,
                    "public-revision",
                )
        self.assertEqual(row["model_calls"], 2)
        self.assertEqual(row["verify_ids"], ["B1"])
        self.assertEqual(row["citation_matches"], ["B1"])
        public = hard_local.public_record(row)
        self.assertNotIn(str(self.root), json.dumps(public))
        export = self.root / "public.jsonl"
        export.write_text(json.dumps(public) + "\n")
        with mock.patch("builtins.print") as printed:
            hard_local.replay(export)
        self.assertTrue(printed.called)
        with self.assertRaisesRegex(ValueError, "Incomplete matrix"):
            hard_local.replay(export, require_complete=True)


if __name__ == "__main__":
    unittest.main()
