# SPDX-License-Identifier: Apache-2.0
"""Check option-order sensitivity and replay blinded editorial marks."""

from collections import Counter
import json
import re

from run import HERE, ARMS, cases
from judgment import blind, tasks


def position(path, reverse):
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    result = {}
    for row in rows:
        if row.get("reverse", False) != reverse:
            raise ValueError("Unexpected option order")
        key = row["arm"], row["skill"], row["index"]
        if key in result:
            raise ValueError("Duplicate decision")
        letter = row["answer"]
        if reverse and letter in tuple(ARMS):
            letter = ARMS[::-1][ARMS.index(letter)]
        result[key] = letter
    return result


def stability(folder):
    normal = position(folder / "single.jsonl", False)
    flipped = position(folder / "reverse.jsonl", True)
    expected = {
        (a, c[1], i): v for a in ARMS for c in cases() for i, v in enumerate(c[-1])
    }
    if normal.keys() != expected.keys() or flipped.keys() != expected.keys():
        raise ValueError("Mismatched decisions")
    print("Arm, first correct, reversed correct, correct both, same choice both")
    for a in ARMS:
        keys = [k for k in expected if k[0] == a]
        print(
            a,
            sum(normal[k] == expected[k] for k in keys),
            sum(flipped[k] == expected[k] for k in keys),
            sum(normal[k] == flipped[k] == expected[k] for k in keys),
            sum(normal[k] == flipped[k] and normal[k] in tuple(ARMS) for k in keys),
        )


def marks(folder):
    answers = blind(folder / "judgment.jsonl")
    grades = (folder / "marks.tsv").read_text().splitlines()
    if len(grades) != len(answers):
        raise ValueError("Each response needs a mark")
    total = Counter()
    complete = Counter()
    within = Counter()
    for i, (row, grade) in enumerate(zip(answers, grades), 1):
        label, bits, reason = grade.split("\t")
        task = next(t for t in tasks if t["skill"] == row["skill"])
        if int(label) != i or not re.fullmatch("[01]{4}", bits) or not reason.strip():
            raise ValueError(f"Invalid mark for {i}")
        arm = row["arm"]
        total[arm] += bits.count("1")
        complete[arm] += int("0" not in bits)
        limit = int(re.search(r"at most (\d+) words", task["request"])[1])
        within[arm] += int(len(row["answer"].split()) <= limit)
    print("Arm, criteria met, full content passes, within length")
    for a in ARMS:
        print(a, total[a], complete[a], within[a])


if __name__ == "__main__":
    stability(HERE / "results")
    marks(HERE / "results")
