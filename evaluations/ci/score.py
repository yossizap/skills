# SPDX-License-Identifier: Apache-2.0
"""Replay the five paired public questions without a provider."""
import json
from pathlib import Path
from live import CASES, ARMS, reverse_options

rows = [
    json.loads(line)
    for line in Path(__file__).with_name("smoke.jsonl").read_text().splitlines()
]
expected = {
    (f"{name}-0", arm, rep): reverse_options(*items[0])[1] if rep else items[0][1]
    for name, (_, _, items) in CASES.items()
    for arm in ARMS
    for rep in (0, 1)
}
for row in rows:
    key = expected.pop((row["case"], row["arm"], row["repeat"]))
    if row["expected"] != key or row["correct"] != (row["answer"] == key):
        raise ValueError("Inconsistent archived result")
if expected:
    raise ValueError("Missing archived decisions")
for arm in ARMS:
    group = [r for r in rows if r["arm"] == arm]
    print(
        f"Archived CPU {arm} {sum(r['correct'] for r in group)}/{len(group)} ({sum(r['usage']['total_tokens'] for r in group)} tokens)"
    )
