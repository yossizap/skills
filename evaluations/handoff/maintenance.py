# SPDX-License-Identifier: Apache-2.0
"""Run one matched local pair on each saved creator tree."""
import argparse, json, time, tempfile
from pathlib import Path
import shutil
from local_shell import trial
from run_pairs import ROOT, RULE, CASES, codex

tasks = {
    "queue": "Support an optional after array of prerequisite job IDs. Reject unknown, duplicate or non-string references and cycles with exit 2. Accept forward references and chains of 5000 jobs. Still sum all tries once.",
    "library": "Add bool pulse::try_clamp(int value, int low, int high, int& result) noexcept to the installed API. Clamp to inclusive bounds and return true. Reversed bounds return false without changing result. Keep the original function and ABI. Verify downstream use.",
    "cli": "Add repeatable --exclude TEXT to spoolcount. Ignore nonempty lines whose stripped content equals any stripped exclusion, case sensitive. Preserve defaults, exit codes and installed entry point. Verify outside the checkout.",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seeds", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--thinking", action="store_true")
    parser.add_argument("--image", default="skills-handoff:offline")
    parser.add_argument(
        "--handoff", action="store_true", help="Also run creators and fresh consumers"
    )
    parser.add_argument(
        "--sol",
        action="store_true",
        help="Run GPT-5.6 Sol low with shorter maintenance requests",
    )
    args = parser.parse_args()
    if args.sol and (args.thinking or args.handoff):
        parser.error("--thinking and --handoff apply to the local runner")
    args.out.mkdir(parents=True)
    role = (ROOT / "profiles/codex/agents/builder.toml").read_text().split("'''")[1]

    def run(key, task, skill=None, source=None):
        dest = args.out / key
        dest.mkdir()
        project = dest / "out"
        if source:
            shutil.copytree(source, project, symlinks=True)
        else:
            project.mkdir()
        extra = (ROOT / "skills" / skill / "SKILL.md").read_text() if skill else ""
        if args.sol:
            prompt = role + "\n" + extra + "\n" + RULE + task
            start = time.monotonic()
            with tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp) / "project"
                shutil.copytree(project, work)
                answer, tools, usage = codex(
                    work, key.split("-")[0], "gpt-5.6-sol", prompt, dest / "log"
                )
                shutil.rmtree(project)
                shutil.copytree(
                    work,
                    project,
                    symlinks=True,
                    ignore=shutil.ignore_patterns(
                        ".git",
                        ".venv",
                        "__pycache__",
                        "*.egg-info",
                        "build",
                        "dist",
                        "install",
                    ),
                )
            result = dict(
                seconds=round(time.monotonic() - start),
                tools=len(tools),
                usage=usage,
                answer=answer,
            )
            (dest / "result.json").write_text(json.dumps(result))
            print(key, usage, flush=True)
            return
        row = trial(
            dest, task, role + "\n" + extra + "\n" + RULE, args.thinking, args.image
        )
        print(
            key,
            len(row["calls"]),
            row["last_action"],
            round(row["seconds"]),
            flush=True,
        )

    for name, task in tasks.items():
        if args.sol:
            task = task.replace(" Verify downstream use.", "").replace(
                " Verify outside the checkout.", ""
            )
        else:
            task += " Preserve existing behavior. Update maintained tests and documentation. Run relevant checks."
        for seed in ("role", "skill"):
            key = name + "-" + seed
            for arm in ["plain", "skill"] if seed == "role" else ["skill", "plain"]:
                run(
                    key + "-" + arm,
                    task,
                    "evolve-software-contracts" if arm == "skill" else None,
                    args.seeds / key / "create",
                )
    if args.handoff:
        for name, (skill, create, use) in CASES.items():
            for arm in ("role", "skill"):
                key = name + "-" + arm
                run(key + "-create", create, skill if arm == "skill" else None)
                run(key + "-use", use, source=args.out / (key + "-create") / "out")


if __name__ == "__main__":
    main()
