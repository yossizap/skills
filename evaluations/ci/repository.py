# SPDX-License-Identifier: Apache-2.0
"""One paired CPU maintenance trial on the same restored source tree."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / "evaluations/handoff"
sys.path.insert(0, str(HERE))
from local_shell import trial
from run_pairs import CASES, RULE

IMAGE = "skills-handoff:offline"


def grade(project, stage, name="queue"):
    p = subprocess.run(
        [
            "docker",
            "run",
            "--rm",
            "--network",
            "none",
            "--cap-drop",
            "ALL",
            "--user",
            f"{os.getuid()}:{os.getgid()}",
            "--memory",
            "512m",
            "--pids-limit",
            "64",
            "-v",
            f"{project}:/candidate:ro",
            "-v",
            f"{HERE}:/checks:ro",
            "-w",
            "/checks",
            IMAGE,
            "timeout",
            "60",
            "python",
            "-c",
            "import sys; from pathlib import Path; from grade import grade; grade(Path('/candidate'),sys.argv[2],sys.argv[1])",
            stage,
            name,
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        timeout=90,
    )
    if p.returncode not in (0, 1):
        raise RuntimeError(f"Grade process exited {p.returncode}")
    return p.returncode == 0


def main():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        subprocess.run(
            [sys.executable, HERE / "restore.py", root / "seeds"], check=True
        )
        seed = root / "seeds/queue-role/create"
        if not grade(seed, "create") or grade(seed, "use"):
            raise RuntimeError(
                "Expected a working original missing the requested behavior"
            )
        role = (ROOT / "profiles/codex/agents/builder.toml").read_text().split("'''")[1]
        with open("repository.jsonl", "x") as log:
            for arm in ("baseline", "skills"):
                dest = root / arm
                project = shutil.copytree(seed, dest / "out")
                extra = (
                    (ROOT / "skills/evolve-software-contracts/SKILL.md").read_text()
                    if arm == "skills"
                    else ""
                )
                result = trial(
                    dest,
                    CASES["queue"][2],
                    role + "\n" + extra + "\n" + RULE,
                    False,
                    IMAGE,
                    turns=4,
                    limit=1024,
                )
                row = dict(
                    arm=arm,
                    accepted=grade(project, "use"),
                    seconds=round(result["seconds"], 2),
                    stop=result["last_action"],
                    calls=len(result["calls"]),
                    tokens=sum(c["usage"]["total_tokens"] for c in result["calls"]),
                )
                print(json.dumps(row), file=log, flush=True)
                print(
                    f"- {arm} passed functional checks: {row['accepted']} ({row['calls']} calls)"
                )


if __name__ == "__main__":
    main()
