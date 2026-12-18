# SPDX-License-Identifier: Apache-2.0
"""Run paired closed questions with the existing Codex runner. Uses account quota."""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "evaluations/cues"))
from run import call

cases = [
    (
        "plan-pcb-floorplan",
        "A corridor is 1.1 mm wide after edge rules. Four 0.2 mm traces need 0.12 mm gaps. Signed spare width in micrometres? Two moves enable AB, BC and BC, CD respectively. How many unique possible joins? How many confirmed by this estimate?",
        [-60, 3, 0],
    ),
    (
        "review-pcb-mechanical-fit",
        "Nominal gap 600 um. Both surfaces share a +100 um translation. Closing offsets are 200 and 300 um. Required reserve 200 um. Signed remaining margin in um? Both endpoints clear but the plug hits mid-stroke. Accept motion (1 yes 0 no)?",
        [-100, 0],
    ),
    (
        "review-schematic-readability",
        "Same ERC totals. Pins A,B,C,D initially grouped AB/CD, now AC/BD. How many original pairs broke? How many new pairs? Can plots alone certify preservation (1 yes 0 no)?",
        [2, 2, 0],
    ),
    (
        "verify-pcb-routing-evidence",
        "Return exactly three integers. Opens drop from 10 to 7. A verified protected split and a missing coverage check coexist. First, aggregate status (0 pass 1 fail 2 unknown). Second, signed open delta after minus before. Third, does full projected coverage from isolated same-net fill prove source connectivity (1 yes 0 no)?",
        [1, -3, 0],
    ),
]
if __name__ == "__main__":
    with open(sys.argv[1], "x") as out:
        for i, (skill, task, key) in enumerate(cases):
            for assisted in (i % 2, 1 - i % 2):
                prefix = (
                    (root / "skills" / skill / "SKILL.md").read_text()
                    if assisted
                    else ""
                )
                result = call(
                    prefix
                    + "\nNo tools. Return only a JSON array of integers in order. "
                    + task,
                    "codex",
                )
                print(
                    json.dumps(
                        dict(
                            skill=skill, assisted=assisted, expected=key, result=result
                        )
                    ),
                    file=out,
                    flush=True,
                )
