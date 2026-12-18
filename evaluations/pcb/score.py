# SPDX-License-Identifier: Apache-2.0
"""Score saved responses without contacting a model."""
import json
from pathlib import Path
from trial import cases

for name in ("pilot", "revision"):
    rows = [
        json.loads(line)
        for line in Path(__file__).with_name(name + ".jsonl").read_text().splitlines()
    ]
    keys = {skill: key for skill, _, key in cases}
    expected = {(skill, arm) for skill in keys for arm in (0, 1)}
    for row in rows:
        skill, arm = row["skill"], row["assisted"]
        expected.remove((skill, arm))
        result = row["result"]
        try:
            answer = json.loads(result["answer"])
        except ValueError:
            answer = None
        hit = answer == keys[skill] and all(type(i) is int for i in answer)
        print(name, skill, arm, int(hit), result["tokens"][:2])
    if expected:
        raise ValueError(expected)
