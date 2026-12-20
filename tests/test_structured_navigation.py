# SPDX-License-Identifier: Apache-2.0
"""Focused contracts for the structured local navigation tools."""
import tempfile
import unittest
import json
import contextlib
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluations/navigation"))

from structured_local import (
    FOLLOWUP_GUIDE,
    bounded_lines,
    export_public,
    score_followup,
    replay,
    safe_file,
    score,
    search_rg,
    search_zoekt,
    tool,
)


class StructuredTools(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "example.csv").write_text("a,b\nSpecial + space,7\n")
        (self.root / "owner.c").write_text("Needle on line one\nother\n")
        (self.root / "control.c").write_text("form\ffeed\ntrue second line\n")
        (self.root / "module").mkdir()
        (self.root / "module/inside.c").write_text("Needle inside\n")

    def tearDown(self):
        self.tmp.cleanup()

    def test_rg_literal_and_line_one(self):
        self.assertEqual(
            search_rg(self.root, "Special + space"),
            [("example.csv", 2, "Special + space,7")],
        )
        self.assertEqual(
            set(search_rg(self.root, "Needle")),
            {
                ("owner.c", 1, "Needle on line one"),
                ("module/inside.c", 1, "Needle inside"),
            },
        )
        self.assertEqual(
            search_rg(self.root, "Needle", "owner.c"),
            [("owner.c", 1, "Needle on line one")],
        )

    def test_read_and_calculate(self):
        self.assertEqual(
            tool(
                self.root, {"action": "read", "path": "owner.c", "start": 1, "count": 1}
            )[0],
            "owner.c:1: Needle on line one",
        )
        self.assertEqual(
            tool(self.root, {"action": "calculate", "a": 1, "op": "<<", "b": 12})[0],
            "4096",
        )
        self.assertEqual(
            tool(
                self.root,
                {"action": "read", "path": "control.c", "start": 2, "count": 1},
            )[0],
            "control.c:2: true second line",
        )
        with self.assertRaises(ValueError):
            tool(self.root, {"action": "calculate", "a": 1, "op": "<<", "b": 100})

    def test_followup_search_modes_and_recovery(self):
        (self.root / "example.csv").write_text("private,100\ncompact,200\n")
        literal = {
            "action": "search",
            "mode": "literal",
            "pattern": "private|compact",
            "path": ".",
        }
        first, _ = tool(self.root, literal, followup=True)
        self.assertIn("Regex operators are ordinary", first)
        self.assertNotIn("Files exist", first)
        repeated, _ = tool(self.root, literal, followup=True, misses=1)
        self.assertIn("Repeated miss", repeated)
        self.assertIn(
            "example.csv",
            tool(self.root, {"action": "files", "pattern": "*"}, followup=True)[0],
        )
        regex = {
            "action": "search",
            "mode": "regex",
            "pattern": "private|compact",
            "path": ".",
        }
        terms = {
            "action": "search",
            "mode": "terms",
            "terms": ["private", "compact"],
            "path": ".",
        }
        for decision in (regex, terms):
            output, _ = tool(self.root, decision, followup=True)
            self.assertIn("example.csv:1: private,100", output)
            self.assertIn("example.csv:2: compact,200", output)
        with self.assertRaises(ValueError):
            tool(
                self.root,
                {"action": "search", "mode": "regex", "pattern": "("},
                followup=True,
            )

    def test_followup_read_cap_and_repeat_hint(self):
        (self.root / "long.c").write_text("".join(f"line {n}\n" for n in range(1, 241)))
        decision = {"action": "read", "path": "long.c", "start": 1, "count": 200}
        result, _ = tool(self.root, decision, followup=True)
        self.assertIn("long.c:100: line 100", result)
        self.assertNotIn("long.c:101:", result)
        self.assertIn("continue with start=101, count=100", result)
        repeated, _ = tool(self.root, decision, followup=True, repeat_next=101)
        self.assertIn("Repeated unchanged read", repeated)
        self.assertIn("start=101", repeated)
        self.assertNotIn("line 1", repeated)
        (self.root / "wide.c").write_text(
            "".join(f"{n} {'x'*180}\n" for n in range(1, 101))
        )
        wide, _ = tool(
            self.root,
            {"action": "read", "path": "wide.c", "start": 1, "count": 100},
            followup=True,
        )
        shown = [
            int(line.split(":", 2)[1])
            for line in wide.splitlines()
            if line.startswith("wide.c:")
        ]
        self.assertLess(len(shown), 100)
        self.assertIn(f"continue with start={shown[-1]+1}, count=100", wide)
        short, _ = tool(
            self.root,
            {"action": "read", "path": "owner.c", "start": 1, "count": 200},
            followup=True,
        )
        self.assertIn("owner.c:2: other", short)
        self.assertNotIn("continue with start=", short)
        (self.root / "oversized.c").write_text("x" * 5000 + "\nnext\n")
        oversized, _ = tool(
            self.root,
            {"action": "read", "path": "oversized.c", "start": 1, "count": 100},
            followup=True,
        )
        self.assertIn(
            "Source line 1 exceeds the 4 KB output budget and was omitted", oversized
        )
        self.assertIn("continue with start=2, count=100", oversized)

    def test_followup_guide_examples_are_neutral(self):
        self.assertNotIn("private", FOLLOWUP_GUIDE)
        self.assertNotIn("compact", FOLLOWUP_GUIDE)
        self.assertIn("alpha|beta", FOLLOWUP_GUIDE)

    def test_followup_typed_score(self):
        final = {
            "action": "final",
            "facts": [0, 1, 0, 1, 1, 0],
            "explanation": "evidence",
            "citations": ["runs.csv:1"],
        }
        result = score_followup("audio", final, {"runs.csv:1"}, {"runs.csv:1"})
        self.assertEqual(result["facts"], 6)
        self.assertTrue(result["citation_observed"])
        final["facts"] = [0, 1, 0]
        self.assertEqual(score_followup("audio", final, set(), set())["facts"], 0)

    def test_root_and_directory_search_scopes_both_backends(self):
        query = {"action": "search", "pattern": "Needle", "path": "."}
        output, _ = tool(self.root, query)
        self.assertIn("owner.c:1: Needle", output)
        self.assertIn("module/inside.c:1: Needle", output)
        query["path"] = "module"
        output, _ = tool(self.root, query)
        self.assertEqual(output, "module/inside.c:1: Needle inside")
        fake = self.root / "zoekt"
        fake.write_text(
            "#!/bin/sh\nprintf 'owner.c:1: Needle on line one\\nmodule/inside.c:1: Needle inside\\n'\n"
        )
        fake.chmod(0o700)
        self.assertEqual(
            search_zoekt(self.root, fake, self.root, "Needle", "module"),
            [("module/inside.c", 1, "Needle inside")],
        )
        self.assertEqual(
            len(search_zoekt(self.root, fake, self.root, "Needle", ".")), 2
        )

    def test_path_escapes_rejected(self):
        with self.assertRaises(ValueError):
            safe_file(self.root, "../outside")
        with self.assertRaises(ValueError):
            safe_file(self.root, "/etc/passwd")
        (self.root / "link.c").symlink_to("/etc/passwd")
        with self.assertRaises(ValueError):
            safe_file(self.root, "link.c")

    def test_budget_keeps_only_whole_lines(self):
        self.assertEqual(
            bounded_lines(["short", "very long line"], budget=10),
            "short\n[output budget: 1 complete lines omitted]",
        )

    def test_partial_score_and_citation(self):
        result = score(
            "ingress",
            {"answer": "[4096, 4, 33, 12]", "citations": ["foo:1"]},
            {"foo:1"},
            {"gpif2_to_fifo64.v:2"},
        )
        self.assertEqual(result["fact_matches"], [True, False, True, True])
        self.assertTrue(result["owner_read"])
        self.assertTrue(result["citation_observed"])

    def test_replay_recomputes_and_rejects_tamper(self):
        final = {"answer": "[4096, 4, 33, 12]", "citations": ["gpif2_to_fifo64.v:2"]}
        actions = [
            {"action": "read", "output": "gpif2_to_fifo64.v:2: evidence"},
            {"action": "final", "decision": final},
        ]
        row = {
            "case": "ingress",
            "arm": "role",
            "status": "complete",
            "final": final,
            "score": score(
                "ingress", final, {"gpif2_to_fifo64.v:2"}, {"gpif2_to_fifo64.v:2"}
            ),
            "actions": actions,
            "seconds": 1.0,
            "usage": {},
            "source_revision": "public",
            "role_sha256": "a",
            "skill_sha256": "b",
            "mode_seen": True,
        }
        path = self.root / "ingress-role.json"
        path.write_text(json.dumps(row))
        with contextlib.redirect_stdout(io.StringIO()) as output:
            replay(self.root)
        self.assertEqual(json.loads(output.getvalue())["rows"][0]["facts"], 3)
        compact = self.root / "compact.jsonl"
        export_public(self.root, compact)
        with contextlib.redirect_stdout(io.StringIO()) as output:
            replay(compact)
        self.assertEqual(json.loads(output.getvalue())["rows"][0]["facts"], 3)
        self.assertNotIn("evidence", compact.read_text())
        row["score"]["facts"] = 4
        path.write_text(json.dumps(row))
        with self.assertRaises(ValueError):
            replay(self.root)


if __name__ == "__main__":
    unittest.main()
