# SPDX-License-Identifier: Apache-2.0
"""Test one local explanation per failed GPT-5.6 implementation. Never alter scores."""
from pathlib import Path
import argparse
import json
from grade_code import HERE, grade


def repair(row):
    text = row["answer"]
    if row["name"] == "decimate":
        # On a strobe without integration the current register is already old.
        target = "sampler = integrator[3]"
        replacement = "sampler = old_integrator[3] if strobe_in else integrator[3]"
    elif row["name"] == "quantize":
        target = "if kept_below_sign == (1 << bits_out) - 1:"
        replacement = "if kept_below_sign == (1 << (bits_out - 1)) - 1:"
    else:
        raise ValueError(row["name"])
    if text.count(target) != 1:
        raise ValueError("Submission changed")
    return dict(row, answer=text.replace(target, replacement))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--image", required=True)
    p.add_argument("--archive", type=Path, default=HERE / "implementation/results.json")
    a = p.parse_args()
    for r in json.loads(a.archive.read_text()):
        if r["model"] == "gpt-5.6-sol" and r["status"] == "wrong":
            before = grade(r, a.image)
            after = grade(repair(r), a.image)
            print(
                r["name"], r["arm"], before["correct"], after["correct"], after["total"]
            )
            if before["correct"] != r["correct"] or after["status"] != "pass":
                raise ValueError("Check failed")
