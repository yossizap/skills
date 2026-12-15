# SPDX-License-Identifier: Apache-2.0
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ROOT / "profiles"
SOURCES = (ROOT / "docs/design-philosophy.md").read_text().split("## Sources")[1]


class CueTests(unittest.TestCase):
    def test_skill_index_and_sources(self):
        index = json.loads((PROFILES / "shared/skill-principles.json").read_text())
        paths = list(ROOT.glob("plugins/*/skills/*/SKILL.md"))
        self.assertCountEqual(index["skills"].keys(), [p.parent.name for p in paths])
        for path in paths:
            with self.subTest(skill=path.parent.name):
                key = index["skills"][path.parent.name]
                roman, hanzi, instruction = index["principles"][key]
                body = path.read_text().split("\n---\n", 1)[1].lstrip()
                self.assertTrue(
                    body.startswith(f"> **{roman}** — {hanzi}\n\n{instruction}\n")
                )
                self.assertIn(hanzi, SOURCES)

    def test_role_pairs_match_across_hosts(self):
        for path in (PROFILES / "current/agents").glob("*.md"):
            with self.subTest(role=path.stem):
                pair = re.findall(r"^> \*\*(.+?)\*\* — (.+)$", path.read_text(), re.M)
                self.assertTrue(pair)
                self.assertEqual(len(set(pair)), len(pair))
                for _, hanzi in pair:
                    self.assertIn(hanzi, SOURCES)
                for other in (
                    PROFILES / f"codex/agents/{path.stem}.toml",
                    PROFILES / f"codex/primary/engineering-{path.stem}.config.toml",
                ):
                    self.assertEqual(
                        pair,
                        re.findall(
                            r"^> \*\*(.+?)\*\* — (.+)$", other.read_text(), re.M
                        ),
                    )
