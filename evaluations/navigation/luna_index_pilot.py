# SPDX-License-Identifier: Apache-2.0
"""Run bounded, read-only Codex navigation cells from a private manifest."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import tempfile
import time
from pathlib import Path

ARMS = ("baseline", "skills", "index", "both")
MODEL = "gpt-5.6-luna"
EFFORT = "low"


def sha(value):
    return hashlib.sha256(value.encode()).hexdigest()


def run_cell(case, arm, skill, out):
    root = Path(case["root"]).resolve(strict=True)
    source_status = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    index = case["order"].index(arm)
    guidance = []
    if arm in ("skills", "both"):
        guidance.append(skill)
    if arm in ("index", "both"):
        guidance.append(case["index_hint"])
    prompt = "\n\n".join(
        guidance
        + [
            "Work read-only in this repository. Use no network or delegation. "
            "Use at most four shell commands and answer in at most 100 words. "
            "Cite exact current source lines or an independently reproducible native query with its output. "
            "State any uncertainty.",
            case["question"],
        ]
    )
    stem = f"{case['id']}-{arm}"
    raw = out / f"{stem}.events.jsonl"
    score = out / f"{stem}.score.json"
    if score.exists() or raw.exists():
        raise FileExistsError(f"existing trial requires inspection: {stem}")
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp) / "codex"
        home.mkdir()
        auth = (
            Path(os.getenv("CODEX_HOME", Path.home() / ".codex")) / "auth.json"
        ).resolve(strict=True)
        (home / "auth.json").symlink_to(auth)
        cmd = [
            "codex",
            "exec",
            "--skip-git-repo-check",
            "--ignore-user-config",
            "-c",
            'web_search="disabled"',
            "-c",
            'approval_policy="never"',
            "--no-subagents",
            "--ephemeral",
            "-s",
            "read-only",
            "-m",
            MODEL,
            "-c",
            f'model_reasoning_effort="{EFFORT}"',
            "--json",
            "-",
        ]
        start = time.monotonic()
        with raw.open("x") as stream:
            try:
                proc = subprocess.run(
                    cmd,
                    input=prompt,
                    text=True,
                    cwd=root,
                    stdout=stream,
                    stderr=subprocess.STDOUT,
                    env=dict(os.environ, HOME=tmp, CODEX_HOME=str(home)),
                    timeout=180,
                )
                status = "process_error" if proc.returncode else "finished"
                code = proc.returncode
            except subprocess.TimeoutExpired:
                status, code = "timeout", None
        elapsed = time.monotonic() - start
    events = []
    for line in raw.read_text(errors="replace").splitlines():
        if line.startswith('{"type":'):
            try:
                events.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    done = [e for e in events if e.get("type") == "turn.completed"]
    items = [e["item"] for e in events if e.get("type") == "item.completed"]
    messages = [
        item.get("text", "") for item in items if item.get("type") == "agent_message"
    ]
    commands = [item for item in items if item.get("type") == "command_execution"]
    index_used = any(
        any(
            pattern in command.get("command", "")
            for pattern in case.get("index_patterns", [])
        )
        for command in commands
    )
    answer = messages[-1] if messages else ""
    usage = done[-1].get("usage", {}) if done else {}
    row = dict(
        case=case["id"],
        arm=arm,
        model=MODEL,
        effort=EFFORT,
        order=index,
        source_revision=case["revision"],
        source_dirty=bool(source_status),
        source_status_hash=sha(source_status),
        prompt_hash=sha(prompt),
        guidance_hash=sha("\n\n".join(guidance)),
        status=status if not done or status != "finished" else "complete",
        process_exit=code,
        seconds=elapsed,
        usage=usage,
        shell_calls=len(commands),
        shell_budget_exceeded=len(commands) > 4,
        answer_word_count=len(answer.split()),
        answer_budget_exceeded=len(answer.split()) > 100,
        index_used=index_used,
        failed_shell_calls=sum(c.get("exit_code") != 0 for c in commands),
        observed_shell_bytes=sum(
            len(c.get("aggregated_output", "").encode()) for c in commands
        ),
        answer_bytes=len(answer.encode()),
        facts_present={fact: fact.lower() in answer.lower() for fact in case["facts"]},
        cited=bool(
            answer
            and (".json:" in answer or ".v:" in answer or "refs.py net" in answer)
        ),
        accepted=None,
    )
    score.write_text(json.dumps(row) + "\n")
    (out / f"{stem}.answer.txt").write_text(answer)
    print(json.dumps(row), flush=True)
    if row["status"] != "complete":
        raise RuntimeError(f"incomplete cell {case['id']}/{arm}: {row['status']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--case", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--arms", help="comma-separated scheduled subset")
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text())
    if not re.fullmatch(r"[a-z0-9_]+", args.case):
        raise ValueError("unsafe case id")
    case = next(c for c in manifest["cases"] if c["id"] == args.case)
    if not re.fullmatch(r"[a-z0-9_]+", case["id"]):
        raise ValueError("unsafe manifest case id")
    if sorted(case["order"]) != sorted(ARMS):
        raise ValueError("case must schedule each arm exactly once")
    root = Path(case["root"]).resolve(strict=True)
    actual = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    if actual != case["revision"]:
        raise ValueError(f"source revision changed: {case['id']}")
    skill = Path(manifest["skill"]).read_text()
    args.out.mkdir(parents=True, exist_ok=True)
    selected = case["order"] if not args.arms else args.arms.split(",")
    if (
        not selected
        or len(set(selected)) != len(selected)
        or any(a not in case["order"] for a in selected)
    ):
        raise ValueError("invalid arm subset")
    if selected != [a for a in case["order"] if a in selected]:
        raise ValueError("arm subset must retain schedule order")
    for arm in selected:
        if args.dry_run:
            print(
                json.dumps(
                    dict(
                        case=case["id"],
                        arm=arm,
                        root_hash=sha(str(root)),
                        revision=actual,
                    )
                )
            )
        else:
            run_cell(case, arm, skill, args.out)


if __name__ == "__main__":
    main()
