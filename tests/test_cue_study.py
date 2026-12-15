# SPDX-License-Identifier: Apache-2.0
"""Check that experimental materials and scoring remain separable."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

HERE = Path(__file__).resolve().parents[1] / "evaluations" / "cues"


class CueStudyTests(unittest.TestCase):
    def test_prompts_isolate_the_intervention(self):
        # Run from the evaluation directory so sibling imports cannot shadow tests.
        subprocess.run(
            [
                sys.executable,
                "-c",
                """
from collections import Counter
from run import cases, prompt, ORDER
from single import opening
import re
assert all(set(col) == set("ABCD") for col in zip(*ORDER))
assert len(Counter((a,b) for r in ORDER for a,b in zip(r,r[1:]))) == 12
for case in cases():
    assert prompt(case, "A").endswith(case[3][-1])
    assert len(case[-1]) == len(case[3]) == 4
    for render in (prompt,opening):
        plain,quoted,extra = [render(case,arm) for arm in "BCD"]
        assert not re.search("[一-龥]",plain)
        assert case[2] not in quoted and extra.replace(case[2]+" ","",1) == quoted
        assert quoted.count("> **") >= 2
        stripped = re.sub(r"(?m)^>.*$","",quoted)
        assert plain.split() == stripped.split(), case[1]
""",
            ],
            cwd=HERE,
            check=True,
        )

    def test_structured_key(self):
        tasks = {
            t["skill"]: t["answer"]
            for t in json.loads((HERE / "work.json").read_text())
        }
        self.assertEqual(len(tasks), 4)
        inputs = [-38, -34, -33, -31, -30, -27, -6, -2, 2, 6, 26, 29, 30, 31, 33]
        rounded = [round(x / 4) for x in inputs]
        spec = [max(-8, min(7, x)) for x in rounded]
        legacy = [(x // 4 + 8) % 16 - 8 for x in inputs]
        self.assertEqual(
            tasks["bit-exact-verification"],
            [
                spec,
                legacy,
                [i for i, (a, b) in enumerate(zip(spec, legacy)) if a != b],
                sum(x != y for x, y in zip(rounded, spec)),
            ],
        )
        answers = []
        for caller in [
            lambda n: min(8, max(1, n - 1)),
            lambda n: n if 1 <= n <= 7 else -1,
            lambda n: n % 9 if n >= 0 else -1,
        ]:
            rejected = [n for n in range(-2, 21) if caller(n) == 8]
            accepted = [n for n in range(-2, 21) if caller(n) == 0]
            answers.append(
                [
                    min(rejected, default=None),
                    min(accepted, default=None),
                    len(rejected) + len(accepted),
                ]
            )
        self.assertEqual(tasks["review-software-change"], answers)
