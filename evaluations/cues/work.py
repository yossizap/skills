# SPDX-License-Identifier: Apache-2.0
"""Produce structured engineering results without supplied answer choices."""

import argparse
import json
from pathlib import Path
import re
from run import HERE, ORDER, cases, call, guidance

TASKS = json.loads((HERE / "work.json").read_text())


def collect(dest):
    grouped = {case[1]: case for case in cases()}
    with dest.open("x") as f:
        for i, task in enumerate(TASKS):
            skill = task["skill"]
            for arm in ORDER[i]:
                prefix = guidance(grouped[skill], arm)
                result = call(
                    prefix
                    + "\nUse no tools. Return only JSON, no prose or fences. "
                    + task["request"],
                    "codex",
                )
                print(
                    json.dumps(dict(skill=skill, arm=arm, **result)), file=f, flush=True
                )


def equal(a, b):
    if isinstance(b, list):
        return (
            isinstance(a, list)
            and len(a) == len(b)
            and all(equal(x, y) for x, y in zip(a, b))
        )
    return a == b and isinstance(a, bool) == isinstance(b, bool)


def score(path):
    records = [json.loads(s) for s in path.read_text().splitlines()]
    expected = {t["skill"]: t["answer"] for t in TASKS}
    if len(records) != 4 * len(expected) or {
        (r["arm"], r["skill"]) for r in records
    } != {(a, k) for k in expected for a in "ABCD"}:
        raise ValueError("Missing or duplicate trials")
    for arm in "ABCD":
        rows = [r for r in records if r["arm"] == arm]
        passes = fields = normalized = 0
        for row in rows:
            target = expected[row["skill"]]
            try:
                actual = json.loads(row["answer"])
            except ValueError:
                actual = None
            passes += equal(actual, target)
            # The prompt permits different separators between block numbers.
            if (
                row["skill"] == "run-reproducible-benchmark"
                and isinstance(actual, list)
                and actual
                and isinstance(actual[0], str)
            ):
                actual[0] = re.sub(r"[,\s]+", "", actual[0])
            normalized += equal(actual, target)
            if isinstance(actual, list) and len(actual) == len(target):
                fields += sum(equal(x, y) for x, y in zip(actual, target))
        print(
            arm,
            passes,
            "exact, ignoring separators",
            normalized,
            "complete",
            fields,
            "of",
            sum(map(len, expected.values())),
            "fields",
            list(map(sum, zip(*(r["tokens"] for r in rows)))),
            round(sum(r["seconds"] for r in rows), 2),
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--collect", action="store_true")
    args = parser.parse_args()
    if args.collect:
        collect(args.path)
    score(args.path)
