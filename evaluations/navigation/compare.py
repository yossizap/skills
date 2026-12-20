# SPDX-License-Identifier: Apache-2.0
"""Compare paired responses to supplied source extracts."""
from paired import strict_zip
import argparse
import json
import re
from pathlib import Path
from extracts import SETS
from run import HERE


def decode(row):
    answer = row["answer"].strip()
    if not re.fullmatch("[01]{6}", answer):
        return None
    return answer[::-1] if row["reverse"] else answer


def summarize(rows):
    index = {(r["name"], r["arm"], r["reverse"]): r for r in rows}
    expected = {
        (n, a, b) for n in SETS for a in ("role", "cues") for b in (True, False)
    }
    if (
        set(index) != expected
        or len(rows) != len(expected)
        or len({r["model"] for r in rows}) != 1
    ):
        raise ValueError("Expected exactly one model and each case, arm and order once")
    results = {}
    for arm in ("role", "cues"):
        valid = correct = stable = same = paired = seconds = inputs = outputs = 0
        for n, (_, _, claims, key) in SETS.items():
            if len(key) != 6 or len(claims) != 6 or key.count("1") != 3:
                raise ValueError(n)
            pair = []
            for rev in (False, True):
                row = index[n, arm, rev]
                answer = decode(row)
                pair.append(answer)
                seconds += row["seconds"]
                inputs += row["tokens"][0]
                outputs += row["tokens"][1]
                if answer is not None:
                    valid += 1
                    correct += sum(a == b for a, b in strict_zip(answer, key))
            if None not in pair:
                paired += 6
                for a, b, k in strict_zip(*pair, key):
                    stable += a == b == k
                    same += a == b
        results[arm] = dict(
            valid=valid,
            correct=correct,
            both=stable,
            consistent=same,
            paired=paired,
            seconds=round(seconds, 2),
            input=inputs,
            output=outputs,
        )
    return results


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("files", type=Path, nargs="*")
    extracts = ("gpt-5.6-sol", "gpt-6.2-sol", "qwen-format", "qwen")
    for f in p.parse_args().files or [HERE / (name + ".jsonl") for name in extracts]:
        rows = list(map(json.loads, f.read_text().splitlines()))
        for arm, data in summarize(rows).items():
            print(f.stem, arm, data)
