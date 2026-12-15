# SPDX-License-Identifier: Apache-2.0
"""Replay the six targeted repeat trials, separating a manual JSON recovery."""
import json
from score import HERE, grade


def replay():
    rows = json.loads((HERE / "implementation/diagnostic.json").read_text())
    if {(r["case"], r["arm"]) for r in rows} != {
        (n, a) for n in ["gate", "bubbles"] for a in ["old", "new", "step"]
    } or len(rows) != 6:
        raise ValueError("incomplete diagnostic")
    print("case arm strict groups manually_recovered_groups python_commands")
    for r in rows:
        name = r["case"]
        points, strict = grade(name, r)
        recovered = "-"
        if "raw" in r:
            fixed = json.loads(r["raw"].replace("[[[[135", "[[[135", 1))
            if fixed != r["manual_parse"]:
                raise ValueError("recovery mismatch")
            recovered = sum(grade(name, fixed)[0])
        print(name, r["arm"], strict, sum(points), recovered, r["python_commands"])


if __name__ == "__main__":
    replay()
