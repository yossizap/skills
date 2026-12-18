# SPDX-License-Identifier: Apache-2.0
"""Explicit offline Docker self-test for all maintenance grading paths."""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from evaluations.personality.maintenance_grade import grade, preflight  # noqa: E402


def replace(path, old, new):
    text = path.read_text()
    if text.count(old) != 1:
        raise RuntimeError(f"control patch anchor changed: {path}")
    path.write_text(text.replace(old, new))


def make_positive(project, name):
    if name == "queue":
        path = project / "queuecheck.py"
        addition = """def total_tries(value):
    if not isinstance(value, list):
        raise ValueError("array required")
    jobs = {}
    total = 0
    for job in value:
        if not isinstance(job, dict):
            raise ValueError("object required")
        key, tries = job.get("id"), job.get("tries")
        if not isinstance(key, str) or not key or key in jobs:
            raise ValueError("invalid id")
        if isinstance(tries, bool) or not isinstance(tries, int) or tries <= 0:
            raise ValueError("invalid tries")
        jobs[key] = job
        total += tries
    indegree = {key: 0 for key in jobs}
    outgoing = {key: [] for key in jobs}
    for key, job in jobs.items():
        after = job.get("after", [])
        if not isinstance(after, list):
            raise ValueError("invalid after")
        seen = set()
        for dep in after:
            if not isinstance(dep, str) or dep not in jobs or dep in seen:
                raise ValueError("invalid dependency")
            seen.add(dep)
            indegree[key] += 1
            outgoing[dep].append(key)
    ready = [key for key, degree in indegree.items() if degree == 0]
    visited = 0
    while ready:
        key = ready.pop()
        visited += 1
        for successor in outgoing[key]:
            indegree[successor] -= 1
            if indegree[successor] == 0:
                ready.append(successor)
    if visited != len(jobs):
        raise ValueError("cycle")
    return total


"""
        replace(
            path,
            "def main(argv: list[str]) -> int:",
            addition + "def main(argv: list[str]) -> int:",
        )
    elif name == "library":
        replace(
            project / "include/pulse/pulse.hpp",
            "int clamp(int value);",
            "int clamp(int value);\nbool try_clamp(int value, int low, int high, int& result) noexcept;",
        )
        replace(
            project / "src/pulse.cpp",
            "int clamp(int value) {",
            "bool try_clamp(int value, int low, int high, int& result) noexcept {\n"
            "  if (low > high) return false;\n"
            "  result = value < low ? low : (value > high ? high : value);\n"
            "  return true;\n}\n\nint clamp(int value) {",
        )
    elif name == "cli":
        path = project / "src/spoolcount/cli.py"
        replace(
            path,
            "def count_nonempty_lines(path: Path) -> int:",
            "def count_nonempty_lines(path: Path, exclusions=()) -> int:",
        )
        replace(
            path,
            "if line.strip())",
            "if line.strip() and line.strip() not in exclusions)",
        )
        replace(
            path,
            "    args = parser.parse_args(argv)",
            '    parser.add_argument("--exclude", action="append", default=[])\n'
            "    args = parser.parse_args(argv)",
        )
        replace(
            path,
            "count = count_nonempty_lines(args.file)",
            "count = count_nonempty_lines(args.file, {value.strip() for value in args.exclude})",
        )
    else:
        raise ValueError(name)


def main():
    preflight()
    with tempfile.TemporaryDirectory(prefix="personality-grade-") as temporary:
        root = Path(temporary)
        seeds = root / "seeds"
        subprocess.run(
            [sys.executable, str(ROOT / "evaluations/handoff/restore.py"), str(seeds)],
            check=True,
        )
        for name in ("queue", "library", "cli"):
            seed = seeds / f"{name}-role/create"
            baseline = grade(seed, name)
            if baseline != {"old": True, "new": False}:
                raise AssertionError(f"{name} unchanged seed: {baseline}")
            positive = root / f"{name}-positive"
            shutil.copytree(seed, positive)
            make_positive(positive, name)
            result = grade(positive, name)
            if result != {"old": True, "new": True}:
                raise AssertionError(f"{name} positive control: {result}")
            print(f"{name}: seed old=True new=False; control old=True new=True")


if __name__ == "__main__":
    main()
