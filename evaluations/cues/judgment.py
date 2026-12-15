# SPDX-License-Identifier: Apache-2.0
"""Collect short written decisions and prepare an arm-blind grading sheet."""

import argparse
import json
from pathlib import Path
import random

from run import HERE, ORDER, cases, call, guidance

tasks = json.loads((HERE / "judgment.json").read_text())


def collect(dest):
    grouped = {case[1]: case for case in cases()}
    with dest.open("x") as f:
        for i, task in enumerate(tasks):
            for arm in ORDER[i]:
                skill = task["skill"]
                prefix = guidance(grouped[skill], arm)
                result = call(prefix + "\nUse no tools. " + task["request"], "codex")
                print(
                    json.dumps(dict(skill=skill, arm=arm, **result)), file=f, flush=True
                )


def blind(path):
    rows = [json.loads(l) for l in path.read_text().splitlines()]
    if len(rows) != len(tasks) * 4 or {(r["skill"], r["arm"]) for r in rows} != {
        (t["skill"], a) for t in tasks for a in "ABCD"
    }:
        raise ValueError("Incomplete assignments")
    random.Random(28141).shuffle(rows)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--collect", action="store_true")
    args = parser.parse_args()
    if args.collect:
        collect(args.path)
    for i, row in enumerate(blind(args.path), 1):
        print(i, row["skill"], len(row["answer"].split()), row["answer"])
