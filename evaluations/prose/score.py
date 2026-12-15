"""Prepare a blinded review sheet, then score the completed judgments."""

import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import random
from run import cases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--prepare", action="store_true")
    args = parser.parse_args()
    rows = cases()
    sheet = args.folder / "review.tsv"
    outputs = {}
    for arm in "AB":
        runs = [
            json.loads((args.folder / f"{n}{arm}.json").read_text()) for n in range(6)
        ]
        outputs[arm] = {k: v for run in runs for k, v in run["edits"].items()}
        if set(outputs[arm]) != set(rows):
            raise ValueError("Incomplete answers")
        if not args.prepare:
            print(
                arm,
                round(sum(r["seconds"] for r in runs), 2),
                "seconds",
                {
                    key: sum(r["usage"][key] for r in runs)
                    for key in ["input_tokens", "cached_input_tokens", "output_tokens"]
                },
            )
    rng = random.Random(961)
    counts = {arm: Counter() for arm in "AB"}
    for i, row in rows.items():
        order = rng.choice(["AB", "BA"])
        row["order"] = order
    if args.prepare:
        with sheet.open("x", newline="") as f:
            writer = csv.writer(f, delimiter="\t", lineterminator="\n")
            writer.writerow(
                ["id", "original", "left", "right", "left_pass", "right_pass", "note"]
            )
            for i, row in rows.items():
                writer.writerow(
                    [i, row["text"], *(outputs[a][i] for a in row["order"]), "", "", ""]
                )
        return
    seen = set()
    with sheet.open(newline="") as f:
        for entry in csv.DictReader(f, delimiter="\t"):
            i = entry["id"]
            row = rows[i]
            if i in seen or entry["original"] != row["text"]:
                raise ValueError(i)
            seen.add(i)
            for arm, side in zip(row["order"], ["left", "right"]):
                reply = outputs[arm][i]
                grade = entry[side + "_pass"]
                if reply != entry[side] or grade not in ("0", "1"):
                    raise ValueError(i)
                c = counts[arm]
                c["lost_literal"] += int(any(t not in reply for t in row["protected"]))
                if row["target"] == "keep":
                    c["unchanged"] += int(reply == row["text"])
                c[row["target"]] += int(grade)
                c["holdout" if int(i) > 40 else "development"] += int(grade)
                c["total"] += int(grade)
    if seen != set(rows):
        raise ValueError("Incomplete review")
    for arm, c in counts.items():
        print(arm, dict(c))


if __name__ == "__main__":
    main()
