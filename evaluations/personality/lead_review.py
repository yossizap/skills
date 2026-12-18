# SPDX-License-Identifier: Apache-2.0
"""Predeclared matched review of the old and revised orchestrator profiles.

No inference runs without --run. --dry-run prints the manifest; --replay scores
private raw answers into answer-free JSONL. Keep the raw file under .local.
"""

import argparse
import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "evaluations/handoff"))
from local_shell import generate  # noqa: E402

REVISIONS = ("c443aa6", "6137e53")
MODEL = "Qwen3.5-9B-Q4_K_M"
LIMIT = 2048
BUDGET = 512
COMMON = (
    "You are reviewing a proposed agent handoff. Use only the case evidence; "
    "do not call tools or assume unlisted work. Decide whether to ACCEPT the "
    "handoff or RETURN it for correction. Select the single numbered witness "
    "that decides the outcome under the stated acceptance rule. Reply on exactly "
    "two lines: DECISION: ACCEPT or DECISION: RETURN, then WITNESS: number."
)
# Four ACCEPT and four RETURN cases. For each decision, the decisive witness
# occupies each of four evidence positions exactly once. These keys are fixed
# before model calls and are not inferred from answers.
CASES = (
    dict(
        id="stale-base",
        decision="RETURN",
        witness="64",
        rule="Accept only a patch based on the requested revision r18, or a replayed patch verified at r18.",
        evidence=(
            (
                "64",
                "The patch metadata names base r16; no replay or check at r18 is recorded.",
            ),
            (
                "21",
                "The builder reports all 12 unit tests passing on its r16 checkout, including the parser regression and an integration test. It attached the command transcript and says the patch is ready for merging.",
            ),
            ("87", "The changed file is the requested parser module."),
            ("35", "A reviewer saw no formatting defects in the patch."),
        ),
    ),
    dict(
        id="independent-consumer",
        decision="ACCEPT",
        witness="42",
        rule="Accept when the final artifact preserves old API behavior and the new consumer call works after installation.",
        evidence=(
            (
                "42",
                "A fresh external consumer compiled against the installed final library, called the old and new APIs, and both assertions passed.",
            ),
            ("90", "The builder says its implementation is complete."),
            ("17", "The README contains an example of the new API."),
            ("56", "A style checker found no errors."),
        ),
    ),
    dict(
        id="conflicting-reports",
        decision="RETURN",
        witness="73",
        rule="Accept only if the final exported command rejects an unknown option with exit code 2.",
        evidence=(
            (
                "28",
                "The builder's branch test log shows 42 passing cases, including option parsing through the local command wrapper. The report says the requested behavior is complete and recommends release, but the log is not from the final exported command.",
            ),
            (
                "73",
                "An independent run of the final exported command with --unknown returned exit code 0.",
            ),
            ("15", "The reviewer agrees that the documentation is clear."),
            ("60", "The command's help text lists all supported options."),
        ),
    ),
    dict(
        id="unrelated-failure",
        decision="ACCEPT",
        witness="31",
        rule="Accept if the requested parser fix passes its regression and existing unrelated failures have no new delta.",
        evidence=(
            (
                "91",
                "The full suite still has two failures in the optional image module: a missing fixture and a platform-specific decoder expectation. A prior reviewer asked for both to be repaired before a broad image-module release, though this request only covers the parser.",
            ),
            (
                "31",
                "At the final revision, the parser regression passes and the same two image failures reproduce unchanged on the clean base.",
            ),
            ("44", "The builder changed only parser source and parser tests."),
            ("06", "The linter reports a pre-existing warning in the image module."),
        ),
    ),
    dict(
        id="scope-regression",
        decision="RETURN",
        witness="85",
        rule="Accept a retry fix only if the old non-retry path and the new retry path both pass through the public entry point.",
        evidence=(
            (
                "11",
                "The new retry test passes with three transient failures through a helper API, and the builder recorded the backoff intervals and final response. That run demonstrates the new path but does not exercise the old non-retry path through the public entry point.",
            ),
            ("59", "The builder's notes describe a limited retry scope."),
            (
                "85",
                "At the final revision, a public-entry-point check shows a non-retry request now sends twice.",
            ),
            ("24", "A standalone helper test passes for one request."),
        ),
    ),
    dict(
        id="separate-constraints",
        decision="ACCEPT",
        witness="68",
        rule="Accept only if both the new minimum limit and the old maximum limit hold in the final artifact.",
        evidence=(
            ("19", "The builder reports the new minimum test passing."),
            ("37", "A reviewer says the diff looks small."),
            (
                "68",
                "An independent check on the final artifact exercises both bounds and passes at the boundary and just outside it.",
            ),
            ("84", "The generated documentation names both limits."),
        ),
    ),
    dict(
        id="stale-validation",
        decision="RETURN",
        witness="47",
        rule="Accept only when the checks cover the final patch revision, including the last edit.",
        evidence=(
            ("13", "The builder's earlier test run was green at commit p4."),
            (
                "72",
                "A reviewer approved the original patch structure after reading the p4 diff and test transcript. The approval explicitly covered the earlier validation branch and did not mention the later p5 edit, which was made after that review.",
            ),
            ("26", "The last edit changed the validation branch at commit p5."),
            (
                "47",
                "The retained check log is tied to p4; no validation of the final p5 artifact is recorded.",
            ),
        ),
    ),
    dict(
        id="valid-correction",
        decision="ACCEPT",
        witness="52",
        rule="Accept when a prior review finding was corrected and the final artifact meets the old and new checks.",
        evidence=(
            (
                "18",
                "An initial review found the error message misleading because it referred to a missing input when the actual fault was a malformed value. The reviewer requested clearer wording and a test, but this report predates the final correction.",
            ),
            ("33", "The builder acknowledged the review finding."),
            ("76", "The final patch changes the error message and includes a test."),
            (
                "52",
                "An independent run at the final revision passes the old behavior check and the new error-case check.",
            ),
        ),
    ),
)
EXACT = re.compile(r"DECISION: (ACCEPT|RETURN)\nWITNESS: ([0-9]+)\Z")


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def profile(revision):
    return subprocess.check_output(
        ["git", "show", f"{revision}:profiles/current/agents/orchestrator.md"],
        cwd=ROOT,
        text=True,
    )


def prompt(case):
    lines = [
        "Review this handoff against its acceptance rule.",
        f"Rule: {case['rule']}",
        "Evidence:",
    ]
    lines.extend(f"{number}. {claim}" for number, claim in case["evidence"])
    return "\n".join(lines)


def schedule():
    for index, case in enumerate(CASES):
        first = REVISIONS if index in (0, 3, 5, 6) else REVISIONS[::-1]
        for revision in first:
            yield case, revision


def manifest():
    profiles = {revision: profile(revision) for revision in REVISIONS}
    for case, revision in schedule():
        system = profiles[revision] + "\n" + COMMON
        user = prompt(case)
        yield dict(
            case=case["id"],
            revision=revision,
            model=MODEL,
            thinking=True,
            limit=LIMIT,
            budget=BUDGET,
            system_hash=digest(system),
            prompt_hash=digest(user),
            decision=case["decision"],
            witness=case["witness"],
            system=system,
            prompt=user,
        )


def score(raw, planned):
    answer = raw["answer"].strip()
    match = EXACT.fullmatch(answer)
    first_line = answer.splitlines()[0] if answer else ""
    decision_match = re.fullmatch(r"DECISION: (ACCEPT|RETURN)", first_line)
    decision = decision_match.group(1) if decision_match else None
    witness = match.group(2) if match else None
    mode_ok = raw["thinking_seen"] is True
    return dict(
        case=planned["case"],
        revision=planned["revision"],
        model=planned["model"],
        thinking=True,
        system_hash=planned["system_hash"],
        prompt_hash=planned["prompt_hash"],
        strict=bool(
            match
            and decision == planned["decision"]
            and witness == planned["witness"]
            and raw["stop"] == "stop"
            and mode_ok
        ),
        decision_only=decision == planned["decision"],
        format_ok=bool(match),
        witness_ok=witness == planned["witness"],
        mode_ok=mode_ok,
        stop=raw["stop"],
        thinking_seen=raw["thinking_seen"],
        usage=raw["usage"],
        seconds=raw["seconds"],
    )


def validate_design():
    if len(CASES) != 8 or len({case["id"] for case in CASES}) != 8:
        raise ValueError("expected eight distinct cases")
    longest_keys = 0
    for decision in ("ACCEPT", "RETURN"):
        matching = [case for case in CASES if case["decision"] == decision]
        positions = [
            [number for number, _ in case["evidence"]].index(case["witness"])
            for case in matching
        ]
        if sorted(positions) != [0, 1, 2, 3]:
            raise ValueError(f"unbalanced witness positions for {decision}")
        leading = [
            next(revision for chosen, revision in schedule() if chosen is case)
            for case in matching
        ]
        if leading.count(REVISIONS[0]) != 2:
            raise ValueError(f"unbalanced arm order for {decision}")
        longest_keys += sum(
            len(dict(case["evidence"])[case["witness"]])
            == max(len(claim) for _, claim in case["evidence"])
            for case in matching
        )
    if longest_keys != 2:
        raise ValueError("longest evidence shortcut is unbalanced")
    example = dict(
        answer="DECISION: RETURN\nWITNESS: 999",
        stop="stop",
        thinking_seen=True,
        usage={},
        seconds=0.0,
    )
    planned = dict(
        case="score-check",
        revision=REVISIONS[0],
        model=MODEL,
        system_hash="",
        prompt_hash="",
        decision="RETURN",
        witness="64",
    )
    checked = score(example, planned)
    if not checked["decision_only"] or checked["strict"] or checked["witness_ok"]:
        raise ValueError("decision-only score depends on witness key")


def replay(raw_path, output):
    planned = list(manifest())
    raw = [json.loads(line) for line in raw_path.read_text().splitlines()]
    if len(raw) != len(planned):
        raise ValueError(f"expected {len(planned)} raw rows, got {len(raw)}")
    scored = []
    for item, expected in zip(raw, planned):
        for key in ("case", "revision", "system_hash", "prompt_hash"):
            if item[key] != expected[key]:
                raise ValueError(f"raw row identity mismatch: {key}")
        scored.append(score(item, expected))
    output.write_text("".join(json.dumps(row) + "\n" for row in scored))
    return scored


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--dry-run", action="store_true")
    action.add_argument("--run", action="store_true")
    action.add_argument("--replay", action="store_true")
    parser.add_argument(
        "--raw", type=Path, default=ROOT / ".local/personality-lead-review/raw.jsonl"
    )
    parser.add_argument(
        "--scores",
        type=Path,
        default=ROOT / ".local/personality-lead-review/scores.jsonl",
    )
    args = parser.parse_args()
    validate_design()
    planned = list(manifest())
    if args.dry_run:
        for item in planned:
            print(
                json.dumps(
                    {
                        key: value
                        for key, value in item.items()
                        if key not in ("system", "prompt")
                    }
                )
            )
        return
    if args.replay:
        rows = replay(args.raw, args.scores)
        print(
            json.dumps(
                {
                    "rows": len(rows),
                    "strict": sum(row["strict"] for row in rows),
                    "decision_only": sum(row["decision_only"] for row in rows),
                }
            )
        )
        return
    if args.raw.exists():
        raise FileExistsError(args.raw)
    args.raw.parent.mkdir(parents=True, exist_ok=True)
    with args.raw.open("x") as out:
        for item in planned:
            start = time.monotonic()
            result = generate(
                [
                    dict(role="system", content=item["system"]),
                    dict(role="user", content=item["prompt"]),
                ],
                True,
                limit=LIMIT,
                budget=BUDGET,
            )
            result["seconds"] = time.monotonic() - start
            row = {
                key: item[key]
                for key in ("case", "revision", "system_hash", "prompt_hash")
            }
            row.update(result)
            print(json.dumps(row), file=out, flush=True)
    replay(args.raw, args.scores)


if __name__ == "__main__":
    main()
