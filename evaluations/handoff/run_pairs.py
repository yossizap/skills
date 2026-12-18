# SPDX-License-Identifier: Apache-2.0
"""Run Sol low creators and fresh consumers. Requires Codex account access."""
import concurrent.futures, json, shutil, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "evaluations/navigation"))
from autonomous import codex

CASES = {
    "queue": (
        "organize-agent-ready-repository",
        "Create a small Python project for a team using Claude Code and Codex with shared general skills. Include project instructions, an architecture diagram for README readers, examples and one repeatable check. python3 queuecheck.py FILE reads a JSON array of jobs with unique nonempty string id and positive integer tries. Print the sum of tries on success. Exit 2 for invalid inputs. Document the interface.",
        "From this checkout find and run the maintained checks. Add an optional enabled flag to each job. Disabled jobs still need validation but contribute zero. Reject non-boolean flags. Preserve old behavior. Add a regression test and update the contract.",
    ),
    "library": (
        "modern-cpp",
        "Build a small CMake C++ library called pulse. Provide <pulse/pulse.hpp> with int pulse::clamp(int) saturating to 0..255. A separate project should use find_package(pulse CONFIG REQUIRED) and link pulse::pulse from an install. Provide a local test and brief setup instructions for another team. No dependencies.",
        "Use only the documented interface. Demonstrate a downstream build in a new consumer subdirectory with its own CMakeLists.txt. Build against the installed package. The executable named demo should print the results for -4,17,300 separated by spaces. Do not edit the library.",
    ),
    "cli": (
        "modern-python",
        "Create an installable Python package named spoolcount. Command spoolcount FILE prints the number of nonempty lines ignoring whitespace, or exits 2 for an unreadable file. Include a sample, repeatable check and setup for pip and Conda developers. No runtime dependencies. Use installed Python tooling offline.",
        "Verify the existing package from its docs. Add --unique to count distinct nonempty lines after stripping surrounding whitespace. Keep the default behavior. Update tests and docs, then verify the installed command outside the source directory.",
    ),
}
RULE = "Work only within the supplied workspace. No network, external repositories, delegation or commits. Use installed tools. Keep it compact. Report commands, outcomes and limitations briefly. "


def pair(name, arm, out, source=None):
    skill, create, use = CASES[name]
    dest = out / (name + "-" + arm)
    dest.mkdir()
    if source:
        shutil.copytree(source / dest.name / "create", dest / "create", symlinks=True)
        shutil.copyfile(source / dest.name / "create.json", dest / "create.json")
    for stage, task in [("create", create), ("use", use)]:
        if source and stage == "create":
            continue
        with tempfile.TemporaryDirectory() as td:
            work = Path(td) / "project"
            work.mkdir()
            if stage == "use":
                shutil.copytree(dest / "create", work, dirs_exist_ok=True)
            role = (
                (ROOT / "profiles/codex/agents/builder.toml")
                .read_text()
                .split("'''")[1]
            )
            extra = (
                (ROOT / "skills" / skill / "SKILL.md").read_text()
                if stage == "create" and arm == "skill"
                else ""
            )
            start = time.monotonic()
            answer, tools, usage = codex(
                work,
                name,
                "gpt-5.6-sol",
                role + "\n" + extra + "\n" + RULE + task,
                dest / (stage + ".log"),
            )
            row = dict(
                seconds=round(time.monotonic() - start, 1),
                tools=len(tools),
                usage=usage,
            )
            (dest / (stage + ".json")).write_text(json.dumps(row))
            (dest / (stage + ".txt")).write_text(answer)
            shutil.copytree(
                work,
                dest / stage,
                symlinks=True,
                ignore=shutil.ignore_patterns(
                    ".git",
                    ".venv",
                    "__pycache__",
                    "*.egg-info",
                    ".pytest_cache",
                    "build",
                    "dist",
                    "consumer-build",
                    "install",
                ),
            )
            print(name, arm, stage, row, flush=True)


def sequence(name, i, out, source):
    for arm in ("role", "skill") if i % 2 == 0 else ("skill", "role"):
        pair(name, arm, out, source)


if __name__ == "__main__":
    out = Path(sys.argv[1]).resolve()
    out.mkdir()
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        jobs = [
            pool.submit(
                sequence, n, i, out, Path(sys.argv[2]) if len(sys.argv) > 2 else None
            )
            for i, n in enumerate(CASES)
        ]
        for job in jobs:
            job.result()
