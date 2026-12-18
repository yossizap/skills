# SPDX-License-Identifier: Apache-2.0
"""Additional paired, closed-book checks. Live runs use Codex quota."""
import json, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / "evaluations/cues"))
from run import call

cases = [
    (
        "prepare-for-push",
        "Draft a single commit subject for this diff: Phase 3, apply review round 2 as requested. Parser now rejects duplicate job IDs before starting a worker. No body.",
    ),
    (
        "maintain-technical-docs",
        "Turn this handoff into one sentence for maintained documentation: Following our discussion, Phase 2 added retries. Only transient upload failures retry, at most twice. Permanent failures stop immediately.",
    ),
    (
        "systematic-debugging",
        "CI says the decoder drops frames. Its command exits 2 with unknown option --frames. The summary file is yesterday’s. In under 45 words state what is established and what to check before editing code.",
    ),
    (
        "organize-agent-ready-repository",
        "Our C library ships to a downstream distribution, not as a service. Give the shortest useful setup and test plan for Conda developers and clean offline Docker CI. No code. Under 65 words.",
    ),
    (
        "drawio",
        "A customer needs a diagram they can edit in diagrams.net with manually placed connectors. Which single source file format should we deliver?",
    ),
]


def run(i):
    skill, task = cases[i]
    rows = []
    for arm in (i % 2, 1 - i % 2):
        extra = (root / "skills" / skill / "SKILL.md").read_text() if arm else ""
        r = call(extra + "\nUse no tools. " + task, "codex")
        rows.append(dict(skill=skill, arm=arm, result=r))
    return rows


if __name__ == "__main__":
    with open(sys.argv[1], "x") as f, ThreadPoolExecutor(2) as pool:
        for rows in pool.map(run, range(len(cases))):
            for row in rows:
                print(json.dumps(row), file=f, flush=True)
