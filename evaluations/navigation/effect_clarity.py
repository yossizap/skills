# SPDX-License-Identifier: Apache-2.0
"""Exploratory wording check on two fresh tasks after the input-format failure."""
from pathlib import Path
import argparse
import json
from effect import setup, send, grade, CONTRACT, check

CLARIFY = "Write a reusable function. The caller supplies x later. No sample input is missing. Do not run the function yourself."
CASES = {
    "discard": (
        "beat",
        "Input x is a list of [valid, ready, byte] rows. Return a list of bytes from stalled cycles (valid is 1 and ready is 0), preserving duplicates.",
        (
            [[0, 0, 1], [1, 0, 7], [1, 1, 8], [1, 0, 7], [0, 1, 9], [1, 0, 255]],
            [7, 7, 255],
        ),
    ),
    "narrow": (
        "extend",
        "Input x is a list of signed integers. Return the list of their low eight bits as unsigned bytes.",
        (
            [-513, -256, -1, 0, 1, 126, 255, 256, 259],
            [255, 0, 255, 0, 1, 126, 255, 0, 3],
        ),
    ),
}


def run(dest, image):
    check("qwen4")
    dest.mkdir(parents=True, exist_ok=True)
    for i, (name, (base, task, data)) in enumerate(CASES.items()):
        for arm in ("role", "current"):
            for clear in (False, True)[:: 1 if (i + (arm == "role")) % 2 == 0 else -1]:
                f = dest / f"{name}-{arm}-{int(clear)}.json"
                if f.exists():
                    continue
                prompt = (
                    setup(base, arm).rsplit("\n", 1)[0]
                    + "\n"
                    + task
                    + "\n"
                    + (CLARIFY + "\n" if clear else "")
                    + CONTRACT
                )
                r = send("qwen4", [dict(role="user", content=prompt)])
                r.update(
                    name=name,
                    arm=arm,
                    clear=clear,
                    blind=grade(r, image, examples=data),
                )
                f.write_text(json.dumps(r) + "\n")
                print(name, arm, clear, r["blind"]["status"], flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dest", type=Path)
    p.add_argument("--image", required=True)
    a = p.parse_args()
    run(a.dest, a.image)
