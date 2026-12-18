# SPDX-License-Identifier: Apache-2.0
"""CPU cases with independent answer keys and isolated executable grading."""
import ast
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from handoffs import ROOT, ARMS, IMAGE, guidance
from local_shell import generate
from implement import CASES, STRETCH, FOLLOWUP, COMMON
from grade_code import grade
from extracts import SETS, make
from run import case

BASE = ROOT / "evaluations"
NAV = BASE / "navigation"


def stage(folder, tree, files):
    if tree == "audio":
        return NAV / "fixtures"
    project, revision = next(
        line.split()[2:]
        for line in (NAV / "stage.sh").read_text().splitlines()
        if line.startswith("export_tree " + tree + " ")
    )
    for name in files:
        path = folder / tree / name
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(
                [
                    "curl",
                    "-fsSL",
                    "--retry",
                    "3",
                    f"https://raw.githubusercontent.com/{project}/{revision}/{name}",
                    "-o",
                    path,
                ],
                check=True,
            )
    return folder


def implementations(folder):
    for name, (skill, files, task) in {**CASES, **STRETCH, **FOLLOWUP}.items():
        paths = ["fpga/usrp3/lib/" + f for f in files]
        stage(folder, "uhd", paths)
        rtl = "\n".join((folder / "uhd" / p).read_text() for p in paths)
        yield name, skill, rtl + "\n" + COMMON + task, None
    for name, task, fn in [
        (
            "sat",
            "Clamp each integer to signed 8-bit range.",
            lambda v: max(-128, min(127, v)),
        ),
        (
            "even",
            "Divide each signed integer by 4, rounding nearest with ties to even.",
            lambda v: round(v / 4),
        ),
        (
            "swap",
            "Swap the two bytes of each unsigned 16-bit word.",
            lambda v: (v >> 8) | ((v & 255) << 8),
        ),
    ]:
        xs = list(range(65536)) if name == "swap" else list(range(-1024, 1025))
        yield name, "bit-exact-verification", task, (xs, list(map(fn, xs)))


def debugging(folder):
    for name, (paths, _, _, key) in SETS.items():
        row = case(name)
        tree = "carrier/kernel" if name == "carrier" else row["tree"]
        files = [p.removeprefix("kernel/") for p, _, _ in paths]
        src = stage(folder, tree, files)
        yield name, row["skill"], make(src, name, "none", False), key
    for name, question, key in [
        ("shell", "With bash defaults, false | true; echo $? prints what?", "0"),
        (
            "python",
            "What is printed by Python 3? a=[[]]*3; a[1].append(4); print(sum(map(len,a)))",
            "3",
        ),
    ]:
        yield name, "systematic-debugging", question + " Return only the number.", key


def routing():
    rows = (BASE / "routing/challenge.tsv").read_text().splitlines()[:30]
    names = sorted({r.split("\t")[1] for r in rows})
    catalog = "\n".join(
        next(
            l
            for l in (ROOT / f"skills/{n}/SKILL.md").read_text().splitlines()
            if l.startswith("description:")
        ).replace("description:", n + ":", 1)
        for n in names
        if n != "NONE"
    )
    for i, line in enumerate(rows):
        _, key, q = line.split("\t")
        yield str(
            i
        ), catalog, "Choose one workflow or NONE if unnecessary. Reply only with its exact name.\n" + ", ".join(
            names
        ) + "\n" + q, key


def navigation():
    index = []
    for folder in ("navigation", "handoff", "ci"):
        paths = ((BASE / folder).glob("*.py") if folder != "ci" else
                 (BASE / folder / name for name in
                  ("check.py", "handoffs.py", "history.py", "live.py",
                   "repository.py", "score.py", "suite.py")))
        for path in sorted(paths):
            if path.name == "suite.py":
                continue
            for node in ast.parse(path.read_text()).body:
                if isinstance(node, ast.FunctionDef):
                    index.append(
                        f"{path.relative_to(BASE)}:{node.name}("
                        + ast.unparse(node.args)
                        + ")"
                    )
    for key, question in [
        (
            "navigation/vectors.py:queues",
            "Generate FIFO fork input and expected output traces",
        ),
        (
            "navigation/grade_code.py:matches",
            "Compare nested candidate words with strict integer types",
        ),
        (
            "navigation/implement.py:schedule",
            "Select the order of baseline and old/new RTL implementation prompts",
        ),
        ("handoff/local_shell.py:action", "Parse a RUN or DONE model reply"),
        (
            "handoff/local_shell.py:shell",
            "Execute a model command in the offline project",
        ),
        ("handoff/grade.py:grade", "Check a relocated CMake project or Python wheel"),
        ("ci/live.py:reverse_options", "Swap decision answer positions"),
        ("ci/history.py:snapshot", "Read metrics at a previous release"),
        ("navigation/extracts.py:make", "Build a six-claim source excerpt prompt"),
        (
            "navigation/grade_code.py:candidate",
            "Remove a fenced block around submitted Python",
        ),
    ]:
        assert any(s.startswith(key + "(") for s in index)
        yield key, "navigate-project", "\n".join(
            index
        ) + "\nWhich function owns this? Reply only path:function without arguments. " + question, key


def architecture():
    for n, (q, key) in enumerate(
        [
            (
                "Two workers each take 4 minutes per job. Minutes for 5 simultaneous jobs?",
                12,
            ),
            (
                "A 40/hour server has 60 queued, arrivals 30/hour. Hours to drain under fluid flow?",
                6,
            ),
            (
                "Eight 1 MiB/s producers, one 6 MiB/s sink, 32 MiB free. Seconds to full?",
                16,
            ),
            (
                "How many 3-minute workers for 100 jobs/hour with utilization at most 80%?",
                7,
            ),
            (
                "A 10 Mbps link carries 1200 payload bytes plus 50 overhead per packet. Whole packets/s?",
                1000,
            ),
            (
                "A 3-stage pipeline takes 2,5,3 ms per stage. Independent stages. Milliseconds until item 10 finishes from empty?",
                55,
            ),
            (
                "A 200 MB/s reader stalls for 3 ms, input 120 MB/s. Minimum bytes buffered during stall? Decimal units.",
                360000,
            ),
            (
                "One worker takes 3 minutes per job. At steady 25 jobs per hour, jobs of backlog added per hour?",
                5,
            ),
        ]
    ):
        yield str(n), "estimate-resource-budget", q + " Return only an integer.", str(
            key
        )


def writing():
    rows = (BASE / "prose/holdout.tsv").read_text().splitlines()
    for i in (0, 1, 6, 7, 8, 13, 15, 18):
        text = rows[i].split("\t")[-1]
        yield str(
            i
        ), "maintain-technical-docs", "Fix only duplicate words or incorrect product capitalization. Otherwise preserve verbatim. Return only the line.\n" + text, text


def prose_ok(answer, text):
    return answer == text.replace("build build", "build").replace(
        "sends sends", "sends"
    ).replace("the the", "the").replace("Typescript", "TypeScript").replace(
        "Postgresql", "PostgreSQL"
    )


def tasks(group, folder):
    if group.startswith("code"):
        yield from list(implementations(folder))[int(group[-1]) :: 3]
    elif group == "debug":
        yield from debugging(folder)
    else:
        yield from {
            "routing": routing,
            "navigation": navigation,
            "architecture": architecture,
            "writing": writing,
        }[group]()


def main(group):
    selected_arm = os.environ.get("CPU_ARM")
    if selected_arm and selected_arm not in ARMS:
        raise ValueError(f"Invalid CPU_ARM: {selected_arm}")
    with tempfile.TemporaryDirectory() as tmp, open("results.jsonl", "x") as out:
        for i, (name, skill, prompt, key) in enumerate(tasks(group, Path(tmp))):
            code = group.startswith("code")
            if code:
                prompt += "\nReturn only Python code defining solve(x). x is a list. Return a list. No imports or I/O."
            role = {
                "routing": "orchestrator",
                "architecture": "planner",
                "navigation": "researcher",
            }.get(group, "builder")
            for arm in ARMS[i % 4 :] + ARMS[: i % 4]:
                if selected_arm and arm != selected_arm:
                    continue
                if group == "routing":
                    context = guidance(
                        (
                            "personality"
                            if arm in ("personality", "combined")
                            else "baseline"
                        ),
                        "",
                        role,
                    )
                    if arm in ("skills", "combined"):
                        context += "\n" + skill
                else:
                    context = guidance(arm, skill, role)
                messages = [dict(role="user", content=prompt)]
                if context:
                    messages.insert(0, dict(role="system", content=context))
                start = time.monotonic()
                result = generate(messages, False, 1536 if code else 80)
                elapsed = time.monotonic() - start
                answer = result["answer"].strip()
                score = {}
                if code:
                    score = grade(dict(name=name, answer=answer), IMAGE, examples=key)
                    accepted = score["status"] == "pass"
                else:
                    accepted = (
                        prose_ok(answer, key) if group == "writing" else answer == key
                    )
                print(
                    json.dumps(
                        dict(
                            model=os.environ["CPU_MODEL"],
                            group=group,
                            case=name,
                            arm=arm,
                            accepted=accepted,
                            score=score,
                            seconds=elapsed,
                            **result,
                        )
                    ),
                    file=out,
                    flush=True,
                )
        rows = list(map(json.loads, Path(out.name).read_text().splitlines()))
        for arm in ARMS:
            subset = [r for r in rows if r["arm"] == arm]
            print(f"- {arm} passed {sum(r['accepted'] for r in subset)}/{len(subset)}")


if __name__ == "__main__":
    main(sys.argv[1])
