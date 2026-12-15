# SPDX-License-Identifier: Apache-2.0
"""Paired follow-up on preserving the extent of a negative claim."""
import argparse
import json
from pathlib import Path
from run import HERE, cases, call, guidance


def collect(path):
    case = next(c for c in cases() if c[1] == "maintain-technical-docs")
    before = guidance(case, "C")
    rule = (HERE / "rule.txt").read_text().strip()
    after = before.replace("\nFor docstrings,", "\n" + rule + "\n\nFor docstrings,", 1)
    if before == after:
        raise ValueError("Missing insertion point")
    original = next(
        t["request"]
        for t in json.loads((HERE / "judgment.json").read_text())
        if t["skill"] == case[1]
    )
    with path.open("x") as f:
        for i, task in list(
            enumerate((HERE / "scope.txt").read_text().splitlines(), 1)
        ) + [(0, original)]:
            for arm in "XY" if i % 2 else "YX":
                value = call(
                    (after if arm == "Y" else before)
                    + (
                        "\nUse no tools. Return only the sentence. "
                        if i
                        else "\nUse no tools. "
                    )
                    + task,
                    "codex",
                )
                print(json.dumps(dict(arm=arm, index=i, **value)), file=f, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--collect", action="store_true")
    args = parser.parse_args()
    if args.collect:
        collect(args.path)
    rows = [json.loads(line) for line in args.path.read_text().splitlines()]
    if len(rows) != 12 or {(r["index"], r["arm"]) for r in rows} != {
        (i, a) for i in range(6) for a in "XY"
    }:
        raise ValueError("Missing or duplicate scope responses")
    for row in rows:
        print(row["index"], row["arm"], row["answer"])
