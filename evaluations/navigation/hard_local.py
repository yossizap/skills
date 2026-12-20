# SPDX-License-Identifier: Apache-2.0
"""Nine local Qwen navigation trials with matched search and optional checks."""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path

from run import case, instructions
from structured_local import (
    FOLLOWUP_TOOL_SCHEMA,
    bounded_lines,
    generate,
    observed_locations,
    tool,
)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ORDER = {
    "bubbles": ("rg", "zoekt", "verify"),
    "board": ("zoekt", "verify", "rg"),
    "carrier": ("verify", "rg", "zoekt"),
}
TOOL_SCHEMA = {
    **FOLLOWUP_TOOL_SCHEMA,
    "properties": {**FOLLOWUP_TOOL_SCHEMA["properties"], "name": {"type": "string"}},
}
VERIFY_TOOL_SCHEMA = {
    **TOOL_SCHEMA,
    "properties": {
        **TOOL_SCHEMA["properties"],
        "action": {"enum": ["files", "search", "read", "calculate", "verify"]},
    },
}
FINAL_SCHEMA = {
    "type": "object",
    "properties": {
        "action": {"enum": ["final"]},
        "answer": {"type": "string"},
        "citations": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["action", "answer", "citations"],
    "additionalProperties": False,
}
GUIDE = """Use one JSON action per turn. Tools are read-only and offline.
files(pattern="*") lists source filenames; basename glob patterns such as "*alpha*" also work.
search(mode="literal",pattern="alpha",path="."), search(mode="regex",pattern="alpha|beta"),
or search(mode="terms",terms=["alpha","beta"]) for OR over literal terms.
read(path,start,count) returns numbered source lines; use count at most 100 and continue at the reported next line.
calculate(a,op,b) performs safe integer +, -, *, //, <<, or >> arithmetic.
Search and read outputs are bounded to about 4 KB of complete lines. Treat a miss as a query result, not proof that the tree is empty.
Finish with final(answer="your engineering answer and explanation",citations=["path:line",...]).
Use exact observed source lines for claims, distinguish inference from observation, and answer all requested parts.
At most ten decisions including final. The tenth decision is forced to final."""


def sha(value):
    return hashlib.sha256(value.encode()).hexdigest()


def guide_for(case_id, arm):
    row = case(case_id)
    text = instructions(row, "current") + "\n" + GUIDE
    if arm == "verify":
        text += (
            f'\nAn optional typed verify(name="{case_id}") action is available; it returns raw local check observations. '
            "You may cite its observation IDs in final.citations. It samples only selected behavior or config lines; "
            "inspect source owners and consumers before concluding. Choose it only if useful."
        )
    return text


def messages_for(case_id, arm):
    return [
        {"role": "system", "content": guide_for(case_id, arm)},
        {"role": "user", "content": case(case_id)["task"]},
    ]


def schema_for(arm, turn):
    if turn == 9:
        return FINAL_SCHEMA
    return {
        "anyOf": [VERIFY_TOOL_SCHEMA if arm == "verify" else TOOL_SCHEMA, FINAL_SCHEMA]
    }


def verified_citations(final, observed, verify_ids):
    citations = final.get("citations", [])
    if not isinstance(citations, list):
        return []
    return sorted(
        c for c in citations if isinstance(c, str) and c in observed | verify_ids
    )


def run_cell(
    case_id,
    arm,
    source,
    index,
    fixtures,
    output,
    revision,
    scripts=None,
    benchmark_revision=None,
    verify_action="verify",
    guide_override=None,
    role_sha_override=None,
    skill_sha_override=None,
):
    from hard_tools import verify

    row = case(case_id)
    messages = messages_for(case_id, arm)
    if guide_override is not None:
        messages[0]["content"] = guide_override
    prompt_sha = sha(json.dumps(messages, sort_keys=True, ensure_ascii=False))
    started = time.monotonic()
    usage = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
    actions = []
    final = {}
    status = "decision_limit"
    thinking_seen = True
    miss_count = 0
    read_history = {}
    model_calls = 0
    for turn in range(10):
        schema = schema_for(arm, turn)
        if arm == "verify" and verify_action != "verify" and turn != 9:
            schema = {
                "anyOf": [
                    {
                        **VERIFY_TOOL_SCHEMA,
                        "properties": {
                            **{
                                key: value
                                for key, value in VERIFY_TOOL_SCHEMA[
                                    "properties"
                                ].items()
                                if key != "name"
                            },
                            "action": {
                                "enum": [
                                    "files",
                                    "search",
                                    "read",
                                    "calculate",
                                    verify_action,
                                ]
                            },
                        },
                    },
                    FINAL_SCHEMA,
                ]
            }
        decision, tokens, thinking, stop = generate(messages, schema)
        model_calls += 1
        thinking_seen &= thinking
        for key in usage:
            usage[key] += tokens.get(key, 0)
        if stop != "stop":
            status = "truncated"
            break
        if not thinking:
            status = "mode_unverified"
            break
        if not isinstance(decision, dict) or decision.get("action") not in (
            "files",
            "search",
            "read",
            "calculate",
            "verify",
            verify_action,
            "final",
        ):
            status = "invalid_decision"
            actions.append({"action": "invalid", "decision": decision})
            break
        kind = decision["action"]
        if kind == "final":
            if not isinstance(decision.get("answer"), str) or not isinstance(
                decision.get("citations"), list
            ):
                status = "invalid_final"
                actions.append({"action": "invalid_final", "decision": decision})
                break
            final = decision
            status = "complete"
            actions.append({"action": "final", "decision": decision})
            break
        if turn == 9:
            status = "decision_limit"
            break
        is_verify = kind == verify_action and arm == "verify"
        if is_verify:
            if verify_action == "verify" and decision.get("name") != case_id:
                result = f"Unavailable check. This case accepts only verify(name={case_id!r}) in the verify arm."
                success = False
            else:
                try:
                    result = verify(case_id, fixtures)
                    result = bounded_lines(result.split("\n"))
                    success = True
                except (RuntimeError, OSError) as exc:
                    result = f"Verification infrastructure error: {type(exc).__name__}"
                    success = False
                    status = "infrastructure_error"
            index_used = False
        else:
            read_key = json.dumps(decision, sort_keys=True) if kind == "read" else None
            try:
                result, index_used = tool(
                    source,
                    decision,
                    index if arm in ("zoekt", "verify") else None,
                    followup=True,
                    misses=miss_count,
                    repeat_next=read_history.get(read_key),
                )
                success = True
            except (ValueError, OSError) as exc:
                result = f"Tool error: {exc}"
                index_used = False
                success = False
            except RuntimeError as exc:
                result = f"Tool infrastructure error: {type(exc).__name__}"
                index_used = False
                success = False
                status = "infrastructure_error"
            if kind == "search":
                miss_count = miss_count + 1 if result.startswith("No matches") else 0
            if kind == "read":
                cites = re.findall(r"(?m)^([^\n:]+:[0-9]+):", result)
                if read_key is not None and cites:
                    read_history[read_key] = int(cites[-1].rsplit(":", 1)[1]) + 1
        actions.append(
            {
                "action": kind,
                "decision": decision,
                "output": result,
                "success": success,
                "index_attempted": kind == "search" and arm in ("zoekt", "verify"),
                "index_invoked": bool(index_used),
                "index_success": index_used,
                "verify_invoked": is_verify,
                "verify_success": is_verify and success,
                "verify_output_sha256": (
                    sha(result) if is_verify and success else None
                ),
                "hit_count": len(re.findall(r"(?m)^[^\n:]+:[0-9]+:", result)),
                "output_bytes": len(result.encode()),
            }
        )
        messages.extend(
            [
                {"role": "assistant", "content": json.dumps(decision)},
                {"role": "user", "content": result},
            ]
        )
        if status == "infrastructure_error":
            break
    observed, reads = observed_locations(actions)
    verify_ids = set()
    for action in actions:
        if action.get("verify_success"):
            verify_ids.update(re.findall(r"(?m)^([BRC][0-9]+):", action["output"]))
    record = {
        "case": case_id,
        "arm": arm,
        "status": status,
        "thinking_seen": thinking_seen,
        "model_calls": model_calls,
        "seconds": time.monotonic() - started,
        "usage": usage,
        "actions": actions,
        "final": final,
        "observed_locations": sorted(observed),
        "read_locations": sorted(reads),
        "verify_ids": sorted(verify_ids),
        "citation_matches": verified_citations(final, observed, verify_ids),
        "source_revision": revision,
        "benchmark_revision": benchmark_revision,
        "scripts_sha256": scripts or {},
        "source": str(source),
        "prompt_sha256": prompt_sha,
        "guide_sha256": sha(
            messages[0]["content"]
            if guide_override is not None
            else guide_for(case_id, arm)
        ),
        "role_sha256": role_sha_override
        or hashlib.sha256(
            (ROOT / "profiles/codex/agents" / (row["role"] + ".toml")).read_bytes()
        ).hexdigest(),
        "skill_sha256": skill_sha_override
        or hashlib.sha256(
            (ROOT / "skills" / row["skill"] / "SKILL.md").read_bytes()
        ).hexdigest(),
    }
    output.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    return record


def public_record(row):
    if any(secret in json.dumps(row["final"]) for secret in ("/mnt/", "/home/")):
        raise ValueError("Private path in final answer")
    return {
        k: row[k]
        for k in (
            "case",
            "arm",
            "status",
            "thinking_seen",
            "model_calls",
            "seconds",
            "usage",
            "final",
            "observed_locations",
            "read_locations",
            "verify_ids",
            "citation_matches",
            "source_revision",
            "benchmark_revision",
            "scripts_sha256",
            "prompt_sha256",
            "guide_sha256",
            "role_sha256",
            "skill_sha256",
        )
    } | {
        "actions": [
            {
                k: a.get(k)
                for k in (
                    "action",
                    "success",
                    "index_invoked",
                    "index_attempted",
                    "index_success",
                    "verify_invoked",
                    "verify_success",
                    "verify_output_sha256",
                    "hit_count",
                    "output_bytes",
                )
            }
            for a in row["actions"]
        ]
    }


def replay(path, require_complete=False):
    rows = (
        [json.loads(line) for line in path.read_text().splitlines()]
        if path.is_file()
        else [
            public_record(json.loads(p.read_text()))
            for p in sorted(path.glob("*.json"))
        ]
    )
    expected = {(case_id, arm) for case_id, arms in ORDER.items() for arm in arms}
    seen = set()
    for row in rows:
        key = row["case"], row["arm"]
        if key not in expected or key in seen:
            raise ValueError(f"Unexpected or duplicate cell: {key}")
        seen.add(key)
        matched = verified_citations(
            row["final"], set(row["observed_locations"]), set(row["verify_ids"])
        )
        if matched != row["citation_matches"]:
            raise ValueError(f"Citation replay mismatch: {key}")
    if require_complete and seen != expected:
        raise ValueError(f"Incomplete matrix: missing {sorted(expected - seen)}")
    print(
        json.dumps(
            {"cells": len(seen), "expected": len(expected), "rows": rows}, indent=2
        )
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest", type=Path, help="private case-to-source/index/revision manifest"
    )
    parser.add_argument(
        "--case",
        action="append",
        choices=tuple(ORDER),
        help="run one case; repeat for several",
    )
    parser.add_argument("--zoekt", type=Path, help="local Zoekt binary")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument(
        "--export", type=Path, help="write compact public JSONL, without inference"
    )
    parser.add_argument(
        "--replay",
        action="store_true",
        help="check saved public cells without inference",
    )
    parser.add_argument(
        "--require-complete",
        action="store_true",
        help="require all nine case and arm pairs during replay or export",
    )
    args = parser.parse_args()
    if args.replay:
        replay(args.out, args.require_complete)
        return
    if args.export:
        rows = [
            public_record(json.loads(path.read_text()))
            for path in sorted(args.out.glob("*.json"))
        ]
        args.export.write_text(
            "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)
        )
        replay(args.export, args.require_complete)
        return
    if not args.manifest or not args.zoekt:
        parser.error("--manifest and --zoekt are required for inference")
    manifest = json.loads(args.manifest.read_text())
    selected = tuple(args.case) if args.case else tuple(ORDER)
    if len(set(selected)) != len(selected) or not set(selected).issubset(manifest):
        raise ValueError("Manifest must define each selected case once")
    from hard_tools import preflight

    for case_id in selected:
        entry = manifest[case_id]
        source = Path(entry["source"]).resolve(strict=True)
        index = Path(entry["index"]).resolve(strict=True)
        fixtures = Path(entry["fixtures"]).resolve(strict=True)
        if not source.is_dir() or not index.is_dir():
            raise ValueError(f"Missing source or index for {case_id}")
        if not isinstance(entry.get("revision"), str) or not entry["revision"]:
            raise ValueError(f"Missing public revision in {case_id}")
        head = subprocess.run(
            ["git", "-C", str(source), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
            timeout=120,
        ).stdout.strip()
        dirty = subprocess.run(
            ["git", "-C", str(source), "status", "--porcelain"],
            capture_output=True,
            text=True,
            check=True,
            timeout=120,
        ).stdout
        if head != entry.get("snapshot_commit") or dirty:
            raise ValueError(f"Snapshot changed in {case_id}")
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
            raise ValueError(f"Index does not cover the selected snapshot in {case_id}")
        status = subprocess.run(
            [
                "python3",
                str(ROOT / "scripts/code-search.py"),
                "status",
                entry["index_name"],
            ],
            capture_output=True,
            text=True,
            timeout=180,
        )
        if status.returncode:
            raise RuntimeError(f"Index freshness check failed in {case_id}")
        preflight(case_id, fixtures)
    args.out.mkdir(parents=True, exist_ok=True)
    scripts = {
        name: hashlib.sha256((HERE / name).read_bytes()).hexdigest()
        for name in ("hard_local.py", "structured_local.py", "hard_tools.py", "run.py")
    }
    snapshot = args.out / "scripts"
    snapshot.mkdir(exist_ok=True)
    for name, digest in scripts.items():
        target = snapshot / name
        if (
            target.exists()
            and hashlib.sha256(target.read_bytes()).hexdigest() != digest
        ):
            raise RuntimeError(f"Saved script snapshot differs: {name}")
        if not target.exists():
            shutil.copyfile(HERE / name, target)
    benchmark_revision = subprocess.run(
        ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    ).stdout.strip()
    for case_id in selected:
        arms = ORDER[case_id]
        entry = manifest[case_id]
        source = Path(entry["source"]).resolve(strict=True)
        index = (
            args.zoekt.resolve(strict=True),
            Path(entry["index"]).resolve(strict=True),
        )
        fixtures = Path(entry["fixtures"]).resolve(strict=True)
        for arm in arms:
            if any(
                hashlib.sha256((HERE / name).read_bytes()).hexdigest() != digest
                for name, digest in scripts.items()
            ):
                raise RuntimeError("Benchmark script changed during schedule")
            output = args.out / f"{case_id}-{arm}.json"
            if output.exists():
                old = json.loads(output.read_text())
                if (
                    old["prompt_sha256"]
                    != sha(
                        json.dumps(
                            messages_for(case_id, arm),
                            sort_keys=True,
                            ensure_ascii=False,
                        )
                    )
                    or old["source_revision"] != entry["revision"]
                    or old.get("scripts_sha256") != scripts
                ):
                    raise ValueError(f"Incompatible saved cell: {output}")
                continue
            row = run_cell(
                case_id,
                arm,
                source,
                index,
                fixtures,
                output,
                entry["revision"],
                scripts,
                benchmark_revision,
            )
            print(
                case_id,
                arm,
                row["status"],
                row["model_calls"],
                row["seconds"],
                flush=True,
            )
            if row["status"] in ("infrastructure_error", "mode_unverified"):
                raise RuntimeError(f"Stopped after {case_id}/{arm}: {row['status']}")


if __name__ == "__main__":
    main()
