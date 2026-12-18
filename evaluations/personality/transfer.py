# SPDX-License-Identifier: Apache-2.0
"""Matched old and revised builder trials on restored maintenance seeds."""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "evaluations/handoff"))
import local_shell  # noqa: E402
import maintenance_grade  # noqa: E402
import maintenance_pilot as pilot  # noqa: E402
from maintenance import tasks  # noqa: E402
from run_pairs import RULE  # noqa: E402

ARMS = ("old", "revised")
SKILL = "evolve-software-contracts"


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def role_text(arm):
    revision = "c443aa6" if arm == "old" else "6137e53"
    text = subprocess.run(
        ["git", "show", f"{revision}:profiles/current/agents/builder.md"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return text.split("---", 2)[-1]


def context(arm):
    skill = (ROOT / f"skills/{SKILL}/SKILL.md").read_text()
    return role_text(arm) + "\n" + skill + "\n" + RULE


def schedule(first_only=False):
    cli_prompt = (
        tasks["cli"]
        + " Update maintained tests and documentation. Run relevant checks."
    )
    yield "cli_exclude", "cli", cli_prompt, "old"
    yield "cli_exclude", "cli", cli_prompt, "revised"
    if first_only:
        return
    from transfer_cases import CASES

    for index, (case_id, (seed, prompt)) in enumerate(CASES.items(), 1):
        for arm in ARMS if index % 2 == 0 else ARMS[::-1]:
            yield case_id, seed, prompt, arm


def changed(source, project):
    before = pilot.files(source, False)
    after = pilot.files(project, False)
    paths = sorted(
        k for k in before.keys() | after.keys() if before.get(k) != after.get(k)
    )
    tests = [
        k
        for k in paths
        if k.startswith("tests/")
        or k.startswith("scripts/check")
        or Path(k).name.startswith("test_")
    ]
    docs = [
        k
        for k in paths
        if Path(k).name.lower().startswith("readme") or k.endswith(".md")
    ]
    implementation = [k for k in paths if k not in tests and k not in docs]
    return dict(
        any=bool(paths),
        tests=bool(tests),
        implementation=bool(implementation),
        path_count=len(paths),
        paths=paths,
    )


def project_tests(raw, case_id, seed, arm, project):
    from check_project_tests import run

    stage = raw / "project-check" / case_id
    folder = stage / f"{seed}-role-{arm}"
    folder.mkdir(parents=True, exist_ok=True)
    link = folder / "out"
    link.symlink_to(project.resolve(), target_is_directory=True)
    result = run(stage, seed, arm)
    (raw / f"{case_id}-{arm}" / "project-tests.json").write_text(
        json.dumps(
            dict(
                exit_code=result.returncode, stdout=result.stdout, stderr=result.stderr
            )
        )
    )
    return dict(exit_code=result.returncode, passed=result.returncode == 0)


def run(raw, first_only=False):
    raw.mkdir(parents=True, exist_ok=True)
    maintenance_grade.preflight()
    seeds = pilot.prepare_seeds(raw)
    schedule_rows = list(schedule(first_only))
    pairs = {}
    for case_id, seed, prompt, arm in schedule_rows:
        pairs.setdefault(case_id, set()).add(arm)
    if any(arms != set(ARMS) for arms in pairs.values()):
        raise ValueError("incomplete pair schedule")
    scores = raw / "scores.jsonl"
    prior = {}
    if scores.exists():
        for line in scores.read_text().splitlines():
            row = json.loads(line)
            key = (row["case"], row["arm"])
            if key in prior:
                raise ValueError(f"duplicate saved result: {key}")
            prior[key] = row
    expected = {(case_id, arm) for case_id, _, _, arm in schedule_rows}
    if set(prior) - expected:
        raise ValueError("saved results outside schedule")
    with scores.open("a") as output:
        for case_id, seed, prompt, arm in schedule_rows:
            source = seeds / f"{seed}-role/create"
            if not source.is_dir():
                raise FileNotFoundError(source)
            grader = (
                maintenance_grade
                if case_id == "cli_exclude"
                else __import__("transfer_cases")
            )
            grader.preflight()
            check_id = seed if case_id == "cli_exclude" else case_id
            initial = grader.grade(source, check_id)
            if initial != {"old": True, "new": False}:
                raise RuntimeError(f"seed failed preflight: {case_id} {initial}")
            source_hash = sha(json.dumps(pilot.files(source), sort_keys=True))
            ctx = context(arm)
            identity = dict(
                seed_hash=source_hash, task_hash=sha(prompt), context_hash=sha(ctx)
            )
            if (case_id, arm) in prior:
                if any(prior[case_id, arm].get(k) != v for k, v in identity.items()):
                    raise ValueError(f"incompatible resume: {case_id}/{arm}")
                continue
            dest = raw / f"{case_id}-{arm}"
            if dest.exists():
                raise FileExistsError(f"partial trial requires inspection: {dest}")
            dest.mkdir()
            project = shutil.copytree(source, dest / "out", symlinks=True)
            executed = []
            original_shell = local_shell.shell
            shell_index = 0

            def observe(project_path, scratch, script, image):
                nonlocal shell_index
                result = original_shell(project_path, scratch, script, image)
                shell_index += 1
                if shell_index > 1:
                    match = re.match(r"Exit (-?\d+)\n", result)
                    executed.append(int(match.group(1)) if match else None)
                return result

            local_shell.shell = observe
            try:
                result = local_shell.trial(dest, prompt, ctx, True, turns=6, limit=4096)
            finally:
                local_shell.shell = original_shell
            checks = grader.grade(project, check_id)
            project_check = project_tests(raw, case_id, seed, arm, project)
            calls = result["calls"]
            kind, empty = pilot.first_action(result)
            row = dict(
                case=case_id,
                seed=seed,
                arm=arm,
                **identity,
                role_hash=sha(role_text(arm)),
                precheck=initial,
                checks=checks,
                accepted=checks["old"] and checks["new"],
                project_tests=project_check,
                changes=changed(source, project),
                first_action=kind,
                first_step_empty=empty,
                turns=len(calls),
                shell_calls=len(executed),
                failed_shell_commands=sum(
                    code is not None and code != 0 for code in executed
                ),
                unknown_shell_exits=sum(code is None for code in executed),
                truncations=sum(c["stop"] != "stop" for c in calls),
                done=result["done"],
                termination=result["last_action"],
                thinking_flags=[c["thinking_seen"] for c in calls],
                stops=[c["stop"] for c in calls],
                usage={
                    k: sum(c["usage"].get(k, 0) for c in calls)
                    for k in ("prompt_tokens", "completion_tokens", "total_tokens")
                },
                seconds=result["seconds"],
            )
            print(json.dumps(row), file=output, flush=True)
            print(json.dumps(row), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, default=ROOT / ".local/builder-transfer")
    parser.add_argument(
        "--first-only",
        action="store_true",
        help="run prior CLI pair before transfer graders are ready",
    )
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.dry_run:
        for case_id, seed, prompt, arm in schedule(args.first_only):
            print(
                json.dumps(
                    dict(
                        case=case_id,
                        seed=seed,
                        arm=arm,
                        task_hash=sha(prompt),
                        context_hash=sha(context(arm)),
                    )
                )
            )
    else:
        run(args.raw, args.first_only)


if __name__ == "__main__":
    main()
