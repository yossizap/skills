# SPDX-License-Identifier: Apache-2.0
"""Replace one incomplete arm in a CPU engineering shard and verify coverage."""
import json
import sys
from pathlib import Path

from compare_results import PROBLEMS, PROJECTS
from live import ARMS


def key(row, model, task):
    if (row.get("model") != model or row.get("arm") not in ARMS
            or type(row.get("accepted")) is not bool):
        raise ValueError("Mismatched model or arm")
    if task in PROJECTS:
        if row.get("case") != task or row.get("stage") not in ("create", "use"):
            raise ValueError("Mismatched project or stage")
        return row["arm"], row["stage"]
    if row.get("group") != task:
        raise ValueError("Mismatched group")
    return row["arm"], row["case"]


def merge(source, retry, model, task, arm, output):
    if arm not in ARMS or task not in {**PROJECTS, **PROBLEMS}:
        raise ValueError("Invalid shard")
    old = [json.loads(line) for line in Path(source).read_text().splitlines()]
    new = [json.loads(line) for line in Path(retry).read_text().splitlines()]
    if any(row["arm"] != arm for row in new):
        raise ValueError("Retry contains another arm")
    original_keys = [key(row, model, task) for row in old]
    if len(original_keys) != len(set(original_keys)):
        raise ValueError("Duplicate original observation")
    expected = PROJECTS.get(task, PROBLEMS.get(task))
    if sum(a == arm for a, _ in original_keys) >= expected:
        raise ValueError("Selected arm is already complete")
    rows = {}
    for row in [r for r in old if r["arm"] != arm] + new:
        k = key(row, model, task)
        if k in rows:
            raise ValueError(f"Duplicate observation: {k}")
        rows[k] = row
    cases = {case for _, case in rows}
    if len(cases) != expected or set(rows) != {(a, c) for a in ARMS for c in cases}:
        raise ValueError("Incomplete arm or case coverage")
    target = Path(output)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("".join(json.dumps(row) + "\n" for row in rows.values()))


if __name__ == "__main__":
    merge(*sys.argv[1:])
