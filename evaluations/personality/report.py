# SPDX-License-Identifier: Apache-2.0
"""Summarize complete, sanitized personality pilot logs."""
import argparse
import json
from collections import defaultdict
from pathlib import Path

VARIANTS = ("current", "compact", "no_quotes", "no_role")
MODES = (False, True)
BASE_GROUPS = {"architecture": 3, "writing": 3, "routing": 3, "navigation": 3}


def read_rows(path):
    cells = {}
    groups = defaultdict(set)
    models = set()
    for number, line in enumerate(path.read_text().splitlines(), 1):
        try:
            row = json.loads(line)
            group, case, variant, thinking = (
                row[k] for k in ("group", "case", "variant", "thinking")
            )
            if not isinstance(thinking, bool) or variant not in VARIANTS:
                raise ValueError("invalid variant or mode")
            if row["status"] == "error":
                raise ValueError("error result")
            if row["status"] not in ("complete", "truncated"):
                raise ValueError("invalid status")
            if (
                not isinstance(row["thinking_seen"], bool)
                or row["thinking_seen"] != thinking
            ):
                raise ValueError("mode mismatch")
            if not isinstance(row["accepted"], bool):
                raise ValueError("invalid accepted value")
            usage = row["usage"]
            for key in ("prompt_tokens", "completion_tokens"):
                if not isinstance(usage[key], int) or usage[key] < 0:
                    raise ValueError(f"invalid {key}")
            if not isinstance(row["seconds"], (int, float)) or row["seconds"] < 0:
                raise ValueError("invalid seconds")
            identity = (group, str(case), variant, thinking)
            if identity in cells:
                raise ValueError(f"duplicate cell {identity}")
            cells[identity] = row
            groups[group].add(str(case))
            models.add(row["model"])
        except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
            raise ValueError(f"line {number}: {exc}") from exc
    expected = dict(BASE_GROUPS)
    if "code" in groups:
        expected["code"] = 2
    if {group: len(cases) for group, cases in groups.items()} != expected:
        raise ValueError(
            f"expected groups {expected}; got "
            f"{ {group: len(cases) for group, cases in groups.items()} }"
        )
    if len(models) != 1:
        raise ValueError("model mismatch")
    if "code" in groups and groups["code"] != {"sat", "even"}:
        raise ValueError("code cases must be sat and even")
    for group, cases in groups.items():
        for case in cases:
            missing = [
                (variant, mode)
                for variant in VARIANTS
                for mode in MODES
                if (group, case, variant, mode) not in cells
            ]
            if missing:
                raise ValueError(f"incomplete block {group}/{case}: {missing}")
    return cells, groups, next(iter(models))


def tally(rows):
    return (
        sum(row["accepted"] for row in rows),
        len(rows),
        sum(row["usage"]["prompt_tokens"] for row in rows),
        sum(row["usage"]["completion_tokens"] for row in rows),
        sum(row["seconds"] for row in rows),
        sum(row["status"] == "truncated" for row in rows),
    )


def table(cells, groups, mode, group=None):
    label = "thinking" if mode else "no thinking"
    if group:
        label += f" / {group}"
    lines = [
        f"### {label}",
        "",
        "| Variant | Accepted | Input tokens | Generated tokens | Seconds | Truncations | Wins/losses vs current |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    cases = [
        (g, case)
        for g, names in groups.items()
        for case in sorted(names)
        if group is None or g == group
    ]
    for variant in VARIANTS:
        rows = [cells[g, case, variant, mode] for g, case in cases]
        accepted, total, inp, out, seconds, trunc = tally(rows)
        wins = sum(
            cells[g, case, variant, mode]["accepted"]
            and not cells[g, case, "current", mode]["accepted"]
            for g, case in cases
        )
        losses = sum(
            not cells[g, case, variant, mode]["accepted"]
            and cells[g, case, "current", mode]["accepted"]
            for g, case in cases
        )
        lines.append(
            f"| {variant} | {accepted}/{total} | {inp} | {out} | {seconds:.2f} | {trunc} | {wins}/{losses} |"
        )
    wins = sum(
        cells[g, case, "compact", mode]["accepted"]
        and not cells[g, case, "no_quotes", mode]["accepted"]
        for g, case in cases
    )
    losses = sum(
        not cells[g, case, "compact", mode]["accepted"]
        and cells[g, case, "no_quotes", mode]["accepted"]
        for g, case in cases
    )
    lines.extend(("", f"Compact vs no_quotes: **{wins} wins / {losses} losses**."))
    return "\n".join(lines)


def render(cells, groups, model):
    lines = [
        f"# Personality pilot: {model}",
        "",
        f"{sum(map(len, groups.values()))} matched cases; each case has four variants in both modes.",
    ]
    for mode in MODES:
        lines.extend(("", table(cells, groups, mode)))
        for group in groups:
            lines.extend(("", table(cells, groups, mode, group)))
    lines.extend(
        (
            "",
            "### Thinking vs no thinking",
            "",
            "| Variant | Thinking wins | Thinking losses |",
            "| --- | ---: | ---: |",
        )
    )
    for variant in VARIANTS:
        pairs = [
            (
                cells[group, case, variant, True]["accepted"],
                cells[group, case, variant, False]["accepted"],
            )
            for group, names in groups.items()
            for case in names
        ]
        wins = sum(on and not off for on, off in pairs)
        losses = sum(off and not on for on, off in pairs)
        lines.append(f"| {variant} | {wins} | {losses} |")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path, help="sanitized JSONL from pilot.py --export")
    args = parser.parse_args()
    cells, groups, model = read_rows(args.log)
    print(render(cells, groups, model))


if __name__ == "__main__":
    main()
