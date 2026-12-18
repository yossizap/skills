# SPDX-License-Identifier: Apache-2.0
"""Run matched autonomous maintenance trials on restored creator trees."""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "evaluations/handoff"))
sys.path.insert(0, str(ROOT / "evaluations/ci"))
import local_shell  # noqa: E402
from local_shell import action, trial  # noqa: E402
from maintenance import tasks  # noqa: E402
from run_pairs import RULE  # noqa: E402
from handoffs import guidance  # noqa: E402

SKILL = "evolve-software-contracts"
ARMS = ("skills", "combined")
NAMES = ("queue", "library", "cli")
SEEDS = ("role",)


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def files(project, include_generated=True):
    """Hash file bytes and symlink targets without following candidate links."""
    found = {}
    skip = {".git", ".venv", "__pycache__", "build", "dist", "install", ".pytest_cache"}
    for directory, folders, names in os.walk(project, followlinks=False):
        base = Path(directory)
        for name in list(folders):
            path = base / name
            relative = str(path.relative_to(project))
            if not include_generated and name in skip:
                folders.remove(name)
            elif path.is_symlink():
                found[relative] = digest("link:" + os.readlink(path))
                folders.remove(name)
        for name in names:
            if not include_generated and (
                name.endswith((".pyc", ".pyo")) or name in skip
            ):
                continue
            path = base / name
            relative = str(path.relative_to(project))
            if path.is_symlink():
                found[relative] = digest("link:" + os.readlink(path))
            elif path.is_file():
                sha = hashlib.sha256()
                with path.open("rb") as stream:
                    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                        sha.update(chunk)
                found[relative] = sha.hexdigest()
    return found


def schedule():
    for index, name in enumerate(NAMES):
        task = (
            tasks[name]
            + " Update maintained tests and documentation. Run relevant checks."
        )
        for seed in SEEDS:
            for arm in ARMS if index % 2 == 0 else ARMS[::-1]:
                yield name, seed, arm, task


def prepare_seeds(raw):
    seeds = raw / "seeds"
    if not seeds.exists():
        subprocess.run(
            [sys.executable, str(ROOT / "evaluations/handoff/restore.py"), str(seeds)],
            check=True,
        )
    return seeds


def seed_state(seeds, grader):
    states = {}
    for name in NAMES:
        for seed in SEEDS:
            source = seeds / f"{name}-{seed}/create"
            if not source.is_dir():
                raise FileNotFoundError(source)
            fingerprint = digest(json.dumps(files(source), sort_keys=True))
            checks = grader.grade(source, name)
            if checks != {"old": True, "new": False}:
                raise RuntimeError(f"invalid starting seed {name}/{seed}: {checks}")
            states[name, seed] = (source, fingerprint, checks)
    return states


def first_action(result):
    messages = result["messages"]
    first = next((m["content"] for m in messages if m["role"] == "assistant"), "")
    kind, script = action(first)
    return kind, not bool(script.strip())


def public(row):
    return {key: value for key, value in row.items() if key not in ("answer", "trace")}


def run(raw, scores, model, dry_run=False):
    if sys.version_info < (3, 11):
        raise RuntimeError("Python 3.11 or newer is required")
    if dry_run:
        for name, seed, arm, task in schedule():
            context = guidance(arm, SKILL, "builder") + "\n" + RULE
            print(
                json.dumps(
                    dict(
                        name=name,
                        seed=seed,
                        arm=arm,
                        task_hash=digest(task),
                        context_hash=digest(context),
                    )
                )
            )
        return
    import maintenance_grade as grader

    raw.mkdir(parents=True, exist_ok=True)
    scores.parent.mkdir(parents=True, exist_ok=True)
    grader.preflight()
    seeds = prepare_seeds(raw)
    states = seed_state(seeds, grader)
    old = {}
    if scores.exists():
        for line in scores.read_text().splitlines():
            row = json.loads(line)
            identity = (row["name"], row["seed"], row["arm"])
            if identity in old:
                raise ValueError(f"duplicate score: {identity}")
            old[identity] = row
    planned = {(name, seed, arm) for name, seed, arm, _ in schedule()}
    if set(old) - planned:
        raise ValueError(f"unexpected score cells: {sorted(set(old) - planned)}")
    with scores.open("a") as out:
        for name, seed, arm, task in schedule():
            source, seed_hash, precheck = states[name, seed]
            context = guidance(arm, SKILL, "builder") + "\n" + RULE
            identity = (name, seed, arm)
            hashes = dict(
                seed_hash=seed_hash,
                task_hash=digest(task),
                context_hash=digest(context),
            )
            if identity in old:
                if (
                    any(
                        old[identity].get(key) != value for key, value in hashes.items()
                    )
                    or old[identity].get("model") != model
                ):
                    raise ValueError(f"incompatible resume: {identity}")
                continue
            dest = raw / f"{name}-{seed}-{arm}"
            if dest.exists():
                raise FileExistsError(
                    f"partial trial requires manual inspection: {dest}"
                )
            dest.mkdir()
            project = shutil.copytree(source, dest / "out", symlinks=True)
            executed = []
            shell_index = 0
            original_shell = local_shell.shell

            def observed_shell(project_path, scratch, script, image):
                output = original_shell(project_path, scratch, script, image)
                nonlocal shell_index
                shell_index += 1
                if shell_index > 1:
                    match = re.match(r"Exit (-?\d+)\n", output)
                    executed.append(int(match.group(1)) if match else None)
                return output

            local_shell.shell = observed_shell
            try:
                result = trial(dest, task, context, True, turns=6, limit=4096)
            finally:
                local_shell.shell = original_shell
            checks = grader.grade(project, name)
            kind, empty = first_action(result)
            calls = result["calls"]
            row = dict(
                name=name,
                seed=seed,
                arm=arm,
                model=model,
                **hashes,
                precheck=precheck,
                checks=checks,
                accepted=checks["old"] and checks["new"],
                first_action=kind,
                first_step_empty=empty,
                did_edits=files(project, False) != files(source, False),
                turns=len(calls),
                shell_calls=len(executed),
                failed_shell_commands=sum(
                    code is not None and code != 0 for code in executed
                ),
                unknown_shell_exits=sum(code is None for code in executed),
                truncations=sum(c["stop"] != "stop" for c in calls),
                done=result["done"],
                termination=result["last_action"],
                thinking_seen=all(c["thinking_seen"] for c in calls),
                thinking_flags=[c["thinking_seen"] for c in calls],
                stops=[c["stop"] for c in calls],
                usage={
                    key: sum(c["usage"].get(key, 0) for c in calls)
                    for key in ("prompt_tokens", "completion_tokens", "total_tokens")
                },
                seconds=result["seconds"],
            )
            print(json.dumps(row), file=out, flush=True)
            print(json.dumps(row), flush=True)


def regrade(raw, scores, output):
    """Recheck saved candidate trees without starting any model session."""
    if output.resolve() == scores.resolve() or output.exists():
        raise FileExistsError(f"regrade output must be a new file: {output}")
    import maintenance_grade as grader

    grader.preflight()
    if not scores.is_file():
        raise FileNotFoundError(scores)
    seeds = raw / "seeds"
    if not seeds.is_dir():
        raise FileNotFoundError(seeds)
    rows = [json.loads(line) for line in scores.read_text().splitlines()]
    expected = {(name, seed, arm) for name, seed, arm, _ in schedule()}
    identities = [(row["name"], row["seed"], row["arm"]) for row in rows]
    if (
        len(rows) != len(expected)
        or set(identities) != expected
        or len(set(identities)) != len(rows)
    ):
        raise ValueError("saved scores do not have complete paired coverage")
    models = {row["model"] for row in rows}
    if len(models) != 1:
        raise ValueError("saved scores mix model labels")
    by_identity = dict(zip(identities, rows))
    projects = {}
    for name, seed, arm, task in schedule():
        row = by_identity[name, seed, arm]
        source = seeds / f"{name}-{seed}/create"
        project = raw / f"{name}-{seed}-{arm}/out"
        trace_path = raw / f"{name}-{seed}-{arm}/result.json"
        if not source.is_dir() or not project.is_dir() or not trace_path.is_file():
            raise FileNotFoundError(
                f"missing seed, candidate or trial metadata: {name}/{seed}/{arm}"
            )
        context = guidance(arm, SKILL, "builder") + "\n" + RULE
        hashes = dict(
            seed_hash=digest(json.dumps(files(source), sort_keys=True)),
            task_hash=digest(task),
            context_hash=digest(context),
        )
        if any(row.get(key) != value for key, value in hashes.items()):
            raise ValueError(f"saved hash mismatch: {name}/{seed}/{arm}")
        trace = json.loads(trace_path.read_text())
        local = source / "AGENTS.md"
        injected = context
        if local.is_file() and not local.is_symlink():
            injected += "\nProject guidance:\n" + local.read_text()
        if (
            trace["messages"][0]["content"] != injected + "\n" + local_shell.GUIDE
            or row["turns"] != len(trace["calls"])
            or row["thinking_flags"]
            != [call["thinking_seen"] for call in trace["calls"]]
            or row["done"] != trace["done"]
            or row["termination"] != trace["last_action"]
            or row["did_edits"] != (files(project, False) != files(source, False))
        ):
            raise ValueError(f"saved trial metadata mismatch: {name}/{seed}/{arm}")
        projects[name, seed, arm] = project
    # All identity and metadata checks complete before the first independent grade.
    output.parent.mkdir(parents=True, exist_ok=True)
    checked = []
    for name, seed, arm, _ in schedule():
        row = dict(by_identity[name, seed, arm])
        checks = grader.grade(projects[name, seed, arm], name)
        row["checks"] = checks
        row["accepted"] = checks["old"] and checks["new"]
        row["grader_revision"] = "tmpfs-exec-corrected"
        checked.append(row)
    with output.open("x") as stream:
        for row in checked:
            print(json.dumps(row), file=stream)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--raw", type=Path, default=ROOT / ".local/personality-maintenance"
    )
    parser.add_argument(
        "--scores",
        type=Path,
        default=None,
    )
    parser.add_argument("--model", default="Qwen3.5-9B-Q4_K_M")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument(
        "--regrade",
        type=Path,
        metavar="OUTPUT",
        help="write fresh scores from saved trials only",
    )
    args = parser.parse_args()
    scores = args.scores or args.raw / "scores.jsonl"
    if args.regrade:
        if args.dry_run:
            parser.error("--regrade and --dry-run are mutually exclusive")
        regrade(args.raw, scores, args.regrade)
    else:
        run(args.raw, scores, args.model, args.dry_run)


if __name__ == "__main__":
    main()
