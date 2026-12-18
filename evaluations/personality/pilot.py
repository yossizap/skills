# SPDX-License-Identifier: Apache-2.0
"""Matched local pilot of maintained and compact role instructions."""
import argparse
import hashlib
import json
import socket
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "evaluations/ci"))
sys.path.insert(0, str(ROOT / "evaluations/handoff"))
import suite  # noqa: E402
from local_shell import generate  # noqa: E402

VARIANTS = ("current", "compact", "no_quotes", "no_role")
GROUPS = (
    ("architecture", (0, 2, 5), "planner"),
    ("writing", (1, 8, 18), "builder"),
    ("routing", (0, 5, 7), "orchestrator"),
    ("navigation", (0, 1, 2), "researcher"),
)


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def cases():
    for group, indices, role in GROUPS:
        rows = list(suite.tasks(group, ROOT))
        selected = {str(index) for index in indices}
        for position, (name, skill, prompt, key) in enumerate(rows):
            if name in selected or (group == "navigation" and position in indices):
                yield group, name, skill, prompt, key, role


def context(group, skill, role, variant):
    # suite.guidance is the source of truth for the maintained role and skill text.
    if group == "routing":
        fixed = skill
    else:
        fixed = suite.guidance("skills", skill, role)
    if variant == "no_role":
        return "\n" + fixed if group == "routing" else fixed
    if variant == "current":
        text = (
            (ROOT / f"profiles/current/agents/{role}.md")
            .read_text()
            .split("---", 2)[-1]
        )
    else:
        text = (ROOT / f"evaluations/personality/compact/{role}.md").read_text()
        if variant == "no_quotes":
            text = "".join(
                line
                for line in text.splitlines(keepends=True)
                if not line.lstrip().startswith(">")
            )
    return text + "\n" + fixed


def schedule(include_code=False):
    selected_cases = list(cases())
    if include_code:
        for name, task, fn in (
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
        ):
            xs = list(range(-1024, 1025))
            prompt = (
                task
                + "\nReturn only Python code defining solve(x). x is a list. Return a list. No imports or I/O."
            )
            selected_cases.append(
                (
                    "code",
                    name,
                    "bit-exact-verification",
                    prompt,
                    (xs, list(map(fn, xs))),
                    "builder",
                )
            )
    for case_index, (group, name, skill, prompt, key, role) in enumerate(
        selected_cases
    ):
        # Every four cases rotate each variant through every position. Thinking
        # starts on alternating parity to avoid a fixed mode-order advantage.
        order = VARIANTS[case_index % 4 :] + VARIANTS[: case_index % 4]
        for position, variant in enumerate(order):
            for thinking in (False, True) if position % 2 == 0 else (True, False):
                yield group, name, skill, prompt, key, role, variant, thinking


def score(group, answer, key, name=None):
    answer = answer.strip()
    if group == "code":
        return (
            suite.grade(dict(name=name, answer=answer), suite.IMAGE, examples=key)[
                "status"
            ]
            == "pass"
        )
    return suite.prose_ok(answer, key) if group == "writing" else answer == key


def public_row(row):
    return {key: value for key, value in row.items() if key != "answer"}


def run(output, model, dry_run=False, include_code=False):
    if sys.version_info < (3, 9):
        raise RuntimeError("Python 3.9 or newer is required")
    for role in ("planner", "builder", "orchestrator", "researcher"):
        path = ROOT / f"evaluations/personality/compact/{role}.md"
        if not path.is_file():
            raise FileNotFoundError(path)
    if not dry_run:
        with socket.create_connection(("127.0.0.1", 18475), timeout=3):
            pass
    output.parent.mkdir(parents=True, exist_ok=True)
    existing = {}
    if output.exists():
        for line in output.read_text().splitlines():
            row = json.loads(line)
            identity = (row["group"], row["case"], row["variant"], row["thinking"])
            if identity in existing:
                raise ValueError(f"duplicate result: {identity}")
            existing[identity] = row
    planned = set()
    cells = list(schedule(include_code))
    planned = {(g, n, v, t) for g, n, _, _, _, _, v, t in cells}
    if set(existing) - planned:
        raise ValueError(
            f"unexpected existing cells: {sorted(set(existing) - planned)}"
        )
    with output.open("a") as stream:
        for group, name, skill, prompt, key, role, variant, thinking in cells:
            identity = (group, name, variant, thinking)
            system = context(group, skill, role, variant)
            prompt_hash = digest(prompt)
            context_hash = digest(system)
            if identity in existing:
                old = existing[identity]
                if (old["prompt_hash"], old["context_hash"], old["model"]) != (
                    prompt_hash,
                    context_hash,
                    model,
                ):
                    raise ValueError(f"incompatible resume: {identity}")
                continue
            if dry_run:
                print(
                    json.dumps(
                        dict(
                            group=group,
                            case=name,
                            variant=variant,
                            thinking=thinking,
                            prompt_hash=prompt_hash,
                            context_hash=context_hash,
                        )
                    )
                )
                continue
            messages = [
                dict(role="system", content=system),
                dict(role="user", content=prompt),
            ]
            start = time.monotonic()
            result = generate(messages, thinking, limit=2048, budget=512)
            elapsed = time.monotonic() - start
            answer = result["answer"]
            row = dict(
                group=group,
                case=name,
                variant=variant,
                thinking=thinking,
                model=model,
                prompt_hash=prompt_hash,
                context_hash=context_hash,
                accepted=score(group, answer, key, name),
                answer=answer,
                thinking_seen=result["thinking_seen"],
                stop=result["stop"],
                usage=result["usage"],
                seconds=elapsed,
                status="complete" if result["stop"] == "stop" else "truncated",
                mode_verified=(
                    result["thinking_seen"] if thinking else not result["thinking_seen"]
                ),
            )
            print(json.dumps(row), file=stream, flush=True)
            print(json.dumps(public_row(row)), flush=True)


def export(source, destination):
    with source.open() as inp, destination.open("w") as out:
        for line in inp:
            print(json.dumps(public_row(json.loads(line))), file=out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument(
        "--code", action="store_true", help="include sat/even code controls"
    )
    parser.add_argument(
        "--export", type=Path, help="write answer-free results from --output"
    )
    args = parser.parse_args()
    if args.export:
        export(args.output, args.export)
    else:
        run(args.output, args.model, args.dry_run, args.code)


if __name__ == "__main__":
    main()
