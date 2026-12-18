# SPDX-License-Identifier: Apache-2.0
"""Independent creator and consumer sessions on a shared project only."""
import json
import os
import sys
import tempfile
from pathlib import Path

from live import ROOT, ARMS
from repository import grade, trial, IMAGE, CASES, RULE

PROJECTS = dict(
    CASES,
    ranges=(
        "modern-python",
        "Create a Python project with python3 ranges.py FILE. Read a JSON list of closed integer intervals [lo,hi]. Print the number of distinct integers covered. Reject reversed endpoints, booleans and malformed data with exit 2. Intervals may span billions. Include a README and regression tests.",
        "Add --runs before FILE to print the number of maximal consecutive covered runs. Keep input validation and the default interface. Update docs and tests.",
    ),
)


def guidance(arm, skill, role="builder"):
    parts = []
    if arm in ("personality", "combined"):
        parts.append(
            (ROOT / f"profiles/current/agents/{role}.md")
            .read_text()
            .split("---", 2)[-1]
        )
    if arm in ("skills", "combined"):
        parts.append((ROOT / f"skills/{skill}/SKILL.md").read_text())
    return "\n".join(parts)


def main(name):
    selected_arm = os.environ.get("CPU_ARM")
    if selected_arm and selected_arm not in ARMS:
        raise ValueError(f"Invalid CPU_ARM: {selected_arm}")
    skill, create, use = PROJECTS[name]
    order = list(ARMS)
    offset = list(PROJECTS).index(name)
    with open("results.jsonl", "x") as out:
        for arm in order[offset:] + order[:offset]:
            if selected_arm and arm != selected_arm:
                continue
            with tempfile.TemporaryDirectory() as tmp:
                dest = Path(tmp)
                project = dest / "out"
                project.mkdir()
                for stage, task in (("create", create), ("use", use)):
                    if stage == "use":
                        (dest / "scratch").rename(dest / "previous")
                        skill_name = (
                            "diagnose-cmake-linking"
                            if name == "library"
                            else "evolve-software-contracts"
                        )
                    else:
                        skill_name = skill
                    result = trial(
                        dest,
                        task,
                        guidance(arm, skill_name) + "\n" + RULE,
                        False,
                        IMAGE,
                        turns=5,
                        limit=1536,
                    )
                    passed = grade(project, stage, name)
                    row = dict(
                        model=os.environ["CPU_MODEL"],
                        case=name,
                        stage=stage,
                        arm=arm,
                        accepted=passed,
                        calls=len(result["calls"]),
                        trace=result,
                    )
                    print(json.dumps(row), file=out, flush=True)
                    print(
                        f"- {arm} {stage} accepted = {passed} ({len(result['calls'])} turns)",
                        flush=True,
                    )


if __name__ == "__main__":
    main(sys.argv[1])
