# SPDX-License-Identifier: Apache-2.0
"""Regrade the two-order, paired engineering decision suite without inference."""

import json
from pathlib import Path
import argparse

if __package__:
    from .live import engineering_cases, reverse_options
else:
    from live import engineering_cases, reverse_options


def grade(rows, *, partial=False):
    remaining = {}
    for skill, (_, _, cases) in engineering_cases().items():
        for i, (question, key) in enumerate(cases):
            for arm in ("baseline", "skills"):
                remaining[f"{skill}-{i}", arm, 0] = key
                remaining[f"{skill}-{i}", arm, 1] = reverse_options(question, key)[1]
    outcomes = {}
    for row in rows:
        if row["answer"] not in ("A", "B", "invalid") or type(row["repeat"]) is not int:
            raise ValueError("Invalid decision record")
        cell = row["case"], row["arm"], row["repeat"]
        if cell not in remaining:
            raise ValueError(f"Duplicate or unexpected decision: {cell}")
        expected = remaining.pop(cell)
        hit = row["answer"] == expected
        if row["expected"] != expected or row["correct"] is not hit:
            raise ValueError(f"Inconsistent grade: {cell}")
        outcomes[cell] = hit
    if remaining and not partial:
        raise ValueError(f"Missing {len(remaining)} decisions")
    for case in sorted({cell[0] for cell in outcomes}):
        if any(cell[0] == case for cell in remaining):
            continue
        yield (
            case,
            *(
                sum(outcomes[case, arm, rep] for rep in (0, 1))
                for arm in ("baseline", "skills")
            ),
        )


def markdown(results):
    yield "| Skill | Matched cases | No skill | With skill | Gains | Losses |"
    yield "|---|---:|---:|---:|---:|---:|"
    for skill in [*engineering_cases(), "Total"]:
        pairs = [
            (a == 2, b == 2)
            for name, a, b in results
            if skill == "Total" or name.rsplit("-", 1)[0] == skill
        ]
        if not pairs:
            yield f"| {skill} | 0 | — | — | — | — |"
            continue
        cols = [
            len(pairs),
            sum(a for a, b in pairs),
            sum(b for a, b in pairs),
            sum(a < b for a, b in pairs),
            sum(a > b for a, b in pairs),
        ]
        yield f"| {skill} | " + " | ".join(map(str, cols)) + " |"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--markdown", action="store_true")
    parser.add_argument(
        "--partial",
        action="store_true",
        help="Include only cases with all four decisions",
    )
    args = parser.parse_args()
    rows = list(map(json.loads, args.path.read_text().splitlines()))
    if len({r.get("model") for r in rows}) > 1:
        raise ValueError("Mixed models")
    results = list(grade(rows, partial=args.partial))
    if args.markdown:
        print(
            f"{len(rows)}/168 decisions; {len(results)}/42 matched cases. Pass requires both option orders.\n"
        )
        print("\n".join(markdown(results)))
    else:
        for name, old, new in results:
            print(name, old, new)
        print(
            "Correct in both orders:",
            *(sum(row[i] == 2 for row in results) for i in (1, 2)),
        )
