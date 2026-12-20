# SPDX-License-Identifier: Apache-2.0
"""Three local hard-navigation calls with descriptive, optional check actions."""

import argparse
import hashlib
import json
import os
import subprocess
from pathlib import Path

from hard_local import GUIDE, ROOT, HERE, public_record, run_cell, sha
from hard_tools import preflight
from run import case

MEASURED = "d307913"
ACTIONS = {
    "bubbles": (
        "simulate_fifo",
        "compiles the pinned FIFO sources and returns at most 4 KB of raw cycle observations",
    ),
    "board": (
        "trace_board_config",
        "follows selected config includes and returns at most 4 KB of raw source and config observations",
    ),
    "carrier": (
        "trace_yocto_machine",
        "follows selected machine, layer, and device-tree references and returns at most 4 KB of raw source observations",
    ),
}
ORIGINAL_SUFFIX = (
    '\nAn optional typed verify(name="{case_id}") action is available; it returns raw local check observations. '
    "You may cite its observation IDs in final.citations. It samples only selected behavior or config lines; "
    "inspect source owners and consumers before concluding. Choose it only if useful."
)


def archived(path):
    return subprocess.run(
        ["git", "-C", str(ROOT), "show", f"{MEASURED}:{path}"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout


def context(case_id):
    row = case(case_id)
    role_path = f'profiles/codex/agents/{row["role"]}.toml'
    candidates = subprocess.run(
        ["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", MEASURED],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.splitlines()
    skill_path = next(
        p for p in candidates if p.endswith(f'/skills/{row["skill"]}/SKILL.md')
    )
    role_file, skill_file = archived(role_path), archived(skill_path)
    role = role_file.split("'''")[1]
    skill = skill_file.split("\n---\n", 1)[1]
    base = role + "\n" + skill + "\n" + GUIDE
    action, description = ACTIONS[case_id]
    prompt = (
        base
        + f"\nAn optional no-argument {action} action is available. It {description}. "
        "You may cite returned observation IDs in final.citations. This check samples selected behavior or configuration; "
        "inspect source owners and consumers before concluding. Choose it only if useful."
    )
    return (
        prompt,
        base + ORIGINAL_SUFFIX.format(case_id=case_id),
        hashlib.sha256(role_file.encode()).hexdigest(),
        hashlib.sha256(skill_file.encode()).hexdigest(),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument(
        "--prior", type=Path, required=True, help="saved public nine-cell JSONL"
    )
    parser.add_argument("--zoekt", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument(
        "--case", action="append", choices=tuple(ACTIONS), help="run a selected case"
    )
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text())
    prior = {
        (row["case"], row["arm"]): row
        for row in (json.loads(line) for line in args.prior.read_text().splitlines())
    }
    args.out.mkdir(parents=True, exist_ok=True)
    scripts = {
        name: hashlib.sha256((HERE / name).read_bytes()).hexdigest()
        for name in (
            "descriptive_local.py",
            "hard_local.py",
            "structured_local.py",
            "hard_tools.py",
            "run.py",
        )
    }
    selected = args.case or list(ACTIONS)
    if len(set(selected)) != len(selected):
        raise ValueError("Duplicate case")
    for case_id in selected:
        original = prior[case_id, "verify"]
        prompt, old_prompt, role_sha, skill_sha = context(case_id)
        if (
            sha(old_prompt) != original["guide_sha256"]
            or role_sha != original["role_sha256"]
            or skill_sha != original["skill_sha256"]
            or sha(
                json.dumps(
                    [
                        {"role": "system", "content": old_prompt},
                        {"role": "user", "content": case(case_id)["task"]},
                    ],
                    sort_keys=True,
                    ensure_ascii=False,
                )
            )
            != original["prompt_sha256"]
        ):
            raise ValueError(f"Historical context mismatch: {case_id}")
        entry = manifest[case_id]
        source = Path(entry["source"]).resolve(strict=True)
        index = Path(entry["index"]).resolve(strict=True)
        fixtures = Path(entry["fixtures"]).resolve(strict=True)
        if entry["revision"] != original["source_revision"]:
            raise ValueError(f"Source revision differs: {case_id}")
        head = subprocess.run(
            ["git", "-C", str(source), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        dirty = subprocess.run(
            ["git", "-C", str(source), "status", "--porcelain"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        if head != entry["snapshot_commit"] or dirty:
            raise ValueError(f"Source snapshot changed: {case_id}")
        store = Path(
            os.environ.get("CODE_SEARCH_STORE", ROOT / ".local/code-search-tools")
        )
        expected_index = store / "indexes/zoekt" / entry["index_name"]
        metadata = json.loads((index / ".source.json").read_text())
        if (
            index != expected_index.resolve()
            or Path(metadata["repo"]).resolve() != source
            or metadata["commit"] != head
        ):
            raise ValueError(f"Index does not cover selected snapshot: {case_id}")
        status = subprocess.run(
            [
                "python3",
                str(ROOT / "scripts/code-search.py"),
                "status",
                entry["index_name"],
            ],
            capture_output=True,
            text=True,
        )
        if status.returncode:
            raise RuntimeError(f"Stale index: {case_id}")
        preflight(case_id, fixtures)
        output = args.out / f"{case_id}-descriptive.json"
        if output.exists():
            raise FileExistsError(output)
        row = run_cell(
            case_id,
            "verify",
            source,
            (args.zoekt, index),
            fixtures,
            output,
            entry["revision"],
            scripts,
            MEASURED,
            verify_action=ACTIONS[case_id][0],
            guide_override=prompt,
            role_sha_override=role_sha,
            skill_sha_override=skill_sha,
        )
        print(
            case_id,
            row["status"],
            row["model_calls"],
            round(row["seconds"], 1),
            flush=True,
        )
        if row["status"] in ("infrastructure_error", "mode_unverified"):
            raise RuntimeError(f"Stopped after {case_id}: {row['status']}")
    public = []
    for case_id in ACTIONS:
        if not (args.out / f"{case_id}-descriptive.json").exists():
            continue
        row = json.loads((args.out / f"{case_id}-descriptive.json").read_text())
        record = public_record(row)
        record["condition"] = "descriptive_check"
        public.append(record)
    (args.out / "public.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in public)
    )


if __name__ == "__main__":
    main()
