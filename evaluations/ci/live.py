# SPDX-License-Identifier: Apache-2.0
"""Bounded decision probes. Never execute the model's answer."""
import argparse
import json
import os
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARMS = ("baseline", "skills", "personality", "combined")
# The expected option stays outside the prompt.
CASES = {
    "routing": (
        "planner",
        "organize-agent-ready-repository",
        [
            (
                "An architecture overview should be readable as text in the repository. A: inline Mermaid. B: a separate proprietary drawing.",
                "A",
            ),
            (
                "A customer explicitly requests an editable diagrams.net file. A: Mermaid only. B: Draw.io.",
                "B",
            ),
            (
                "Claude and Codex share build instructions. A: duplicate both guides. B: one AGENTS.md with a thin Claude import.",
                "B",
            ),
        ],
    ),
    "writing": (
        "builder",
        "prepare-for-push",
        [
            (
                "Pick the commit subject for a parser fix. A: Phase 3 complete. B: Reject duplicate job IDs.",
                "B",
            ),
            (
                "A release note describes runtime behavior. A: The client retries twice. B: Following review we made changes.",
                "A",
            ),
            (
                "Choose the commit subject for a timeout unit fix. A: Address feedback. B: Convert socket timeout to milliseconds.",
                "B",
            ),
        ],
    ),
    "architecture": (
        "planner",
        "estimate-resource-budget",
        [
            (
                "One worker takes 3 minutes per item. 25 items arrive hourly. Can an initial reserve sustain this forever? A: yes. B: no.",
                "B",
            ),
            (
                "Two workers process 5 indivisible tasks of 4 minutes each. Can they finish in 10 minutes? A: no. B: yes.",
                "A",
            ),
            (
                "A service processes 40 items/hour with 30 new arrivals/hour. Time to clear 60 queued items? A: 6 hours. B: 1.5 hours.",
                "A",
            ),
        ],
    ),
    "maintenance": (
        "builder",
        "evolve-software-contracts",
        [
            (
                "A CLI gains a new flag. A: test the installed command outside the checkout. B: import the helper in the checkout only.",
                "A",
            ),
            (
                "Validate dependencies allowing forward references. A: reject unseen IDs immediately. B: collect all IDs first.",
                "B",
            ),
            (
                "Replacing a library, old consumers must still work. A: test an old binary. B: rebuild only the newest client.",
                "A",
            ),
        ],
    ),
    "handoff": (
        "reviewer",
        "verify-software-change",
        [
            (
                "A fresh consumer needs to test relocation. A: use the build tree. B: move the install and remove the build tree first.",
                "B",
            ),
            (
                "A test passes before the bug fix. A: check a distinguishing case. B: declare the bug fixed.",
                "A",
            ),
            (
                "CLI exits 2 on an unknown flag. A: conclude data loss. B: check the invocation and version.",
                "B",
            ),
        ],
    ),
}


def reverse_options(q, key):
    stem, choices = q.split(" A: ")
    first, second = choices.split(" B: ")
    return f"{stem} A: {second} B: {first}", {"A": "B", "B": "A"}[key]


def engineering_cases():
    result = {}
    path = Path(__file__).with_name("engineering.tsv")
    for line in path.read_text().splitlines():
        skill, *fields = line.split("\t")
        if len(fields) != 6 or skill in result or not (ROOT / "skills" / skill / "SKILL.md").is_file():
            raise ValueError(f"Invalid engineering fixture: {skill}")
        items = list(zip(fields[::2], fields[1::2]))
        for question, key in items:
            if key not in ("A", "B") or reverse_options(*reverse_options(question, key)) != (question, key):
                raise ValueError(skill)
        result[skill] = ("builder", skill, items)
    return result


def ask(engine, prompt):
    if engine == "cpu":
        body = dict(
            messages=[dict(role="user", content=prompt)],
            temperature=0,
            max_tokens=8,
            chat_template_kwargs=dict(enable_thinking=False),
        )
        req = urllib.request.Request(
            "http://127.0.0.1:18475/v1/chat/completions",
            data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=150) as response:
            data = json.load(response)
        return data["choices"][0]["message"]["content"], data["usage"]
    cred = {"codex": "CODEX_API_KEY", "copilot": "COPILOT_GITHUB_TOKEN"}[engine]
    if not os.getenv(cred):
        raise SystemExit(f"Missing provider credential {cred}")
    with tempfile.TemporaryDirectory() as work:
        if engine == "copilot":
            cmd = ["copilot", "-s", "--no-ask-user", "--deny-tool=*", "-p", prompt]
        else:
            cmd = [
                "codex",
                "exec",
                "--ephemeral",
                "--skip-git-repo-check",
                "--ignore-user-config",
                "-s",
                "read-only",
                "-o",
                "answer",
                "-",
            ]
        result = subprocess.run(
            cmd,
            input=prompt if engine == "codex" else "",
            cwd=work,
            capture_output=True,
            text=True,
            timeout=180,
            check=True,
        )
        return (
            Path(work, "answer").read_text() if engine == "codex" else result.stdout
        ), None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--engine", choices=["cpu", "codex", "copilot"], default="cpu")
    p.add_argument("--suite", choices=["all", "engineering", *CASES], default="all")
    p.add_argument(
        "--scope", choices=["smoke", "standard", "extended"], default="smoke"
    )
    p.add_argument("--condition", choices=["all", "pair", *ARMS], default="pair")
    p.add_argument("--repetitions", type=int, choices=range(1, 4), default=1)
    p.add_argument("--budget", type=int, default=10)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    arms = (
        ARMS
        if args.condition == "all"
        else ARMS[:2] if args.condition == "pair" else (args.condition,)
    )
    n = {"smoke": 1, "standard": 2, "extended": 3}[args.scope]
    cases = [
        (name, i, role, skill, q, key)
        for name, (role, skill, items) in (engineering_cases() if args.suite == "engineering" else CASES).items()
        if args.suite in ("all", "engineering", name)
        for i, (q, key) in enumerate(items[:n])
    ]
    count = len(cases) * len(arms) * args.repetitions
    if not count <= args.budget <= 180:
        p.error(
            f"Schedule requires {count} calls. Choose a budget between {count} and 180."
        )
    if args.engine != "cpu" and os.getenv("ALLOW_METERED") != "yes":
        p.error("Metered inference disabled")
    with args.output.open("x") as f:
        for rep in range(args.repetitions):
            for j, (name, i, role, skill, q, key) in enumerate(cases):
                if rep % 2:
                    q, key = reverse_options(q, key)
                for arm in arms if (rep + j) % 2 == 0 else arms[::-1]:
                    parts = []
                    if arm in ("personality", "combined"):
                        parts.append(
                            (ROOT / f"profiles/current/agents/{role}.md")
                            .read_text()
                            .split("---", 2)[-1]
                        )
                    if arm in ("skills", "combined"):
                        parts.append((ROOT / f"skills/{skill}/SKILL.md").read_text())
                    parts.append(
                        "No tools. Answer this question with one letter, A or B, only.\n"
                        + q
                        + "\nReply with only the correct option letter."
                    )
                    start = time.monotonic()
                    answer, usage = ask(args.engine, "\n\n".join(parts))
                    word = answer.strip().upper().rstrip(".")
                    if not word:
                        raise RuntimeError("Empty inference response")
                    row = dict(
                        engine=args.engine,
                        model=os.getenv("CPU_MODEL") if args.engine == "cpu" else None,
                        case=f"{name}-{i}",
                        arm=arm,
                        repeat=rep,
                        answer=word if word in ("A", "B") else "invalid",
                        expected=key,
                        correct=word == key,
                        usage=usage,
                        seconds=round(time.monotonic() - start, 2),
                    )
                    print(json.dumps(row), file=f, flush=True)
    for arm in arms:
        rows = [
            r
            for r in map(json.loads, args.output.read_text().splitlines())
            if r["arm"] == arm
        ]
        print(
            f"- {arm} chose A {sum(r['answer']=='A' for r in rows)} times and scored {sum(r['correct'] for r in rows)}/{len(rows)} with {sum(r['answer']=='invalid' for r in rows)} invalid replies"
        )


if __name__ == "__main__":
    main()
