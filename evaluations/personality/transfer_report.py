# SPDX-License-Identifier: Apache-2.0
"""Validate and summarize complete builder transfer scores offline."""

import argparse
import json
import math
import re
from pathlib import Path

CASES = {
    "cli_exclude": "cli",
    "queue_multiplier": "queue",
    "cli_prefix": "cli",
    "library_add": "library",
    "library_parse": "library",
}
ARMS = ("old", "revised")
HASH = re.compile(r"[0-9a-f]{64}\Z")


def read_rows(path):
    cells = {}
    for number, line in enumerate(path.read_text().splitlines(), 1):
        try:
            row = json.loads(line)
            case, arm = row["case"], row["arm"]
            if case not in CASES or arm not in ARMS or row["seed"] != CASES[case]:
                raise ValueError("unexpected case, arm or seed")
            identity = (case, arm)
            if identity in cells:
                raise ValueError(f"duplicate cell {identity}")
            for field in ("seed_hash", "task_hash", "context_hash", "role_hash"):
                if not isinstance(row[field], str) or not HASH.fullmatch(row[field]):
                    raise ValueError(f"invalid {field}")
            if row["precheck"] != {"old": True, "new": False}:
                raise ValueError("invalid seed precheck")
            checks = row["checks"]
            if set(checks) != {"old", "new"} or any(
                type(x) is not bool for x in checks.values()
            ):
                raise ValueError("invalid independent checks")
            if type(row["accepted"]) is not bool or row["accepted"] != all(
                checks.values()
            ):
                raise ValueError("accepted disagrees with checks")
            suite = row["project_tests"]
            if type(suite["exit_code"]) is not int or type(suite["passed"]) is not bool:
                raise ValueError("invalid project suite result")
            if suite["passed"] != (suite["exit_code"] == 0):
                raise ValueError("project suite result disagrees with exit code")
            changes = row["changes"]
            if type(changes["tests"]) is not bool:
                raise ValueError("invalid tests-edited flag")
            turns, truncations = row["turns"], row["truncations"]
            if (
                type(turns) is not int
                or turns < 1
                or type(truncations) is not int
                or not 0 <= truncations <= turns
            ):
                raise ValueError("invalid turns or truncations")
            flags, stops = row["thinking_flags"], row["stops"]
            if len(flags) != turns or any(flag is not True for flag in flags):
                raise ValueError("thinking mode mismatch")
            if len(stops) != turns or truncations != sum(
                stop != "stop" for stop in stops
            ):
                raise ValueError("stop/truncation mismatch")
            usage = row["usage"]
            for field in ("prompt_tokens", "completion_tokens", "total_tokens"):
                if type(usage[field]) is not int or usage[field] < 0:
                    raise ValueError(f"invalid {field}")
            if (
                usage["total_tokens"]
                != usage["prompt_tokens"] + usage["completion_tokens"]
            ):
                raise ValueError("inconsistent token totals")
            if (
                type(row["seconds"]) not in (int, float)
                or not math.isfinite(row["seconds"])
                or row["seconds"] < 0
            ):
                raise ValueError("invalid seconds")
            cells[identity] = row
        except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
            raise ValueError(f"line {number}: {exc}") from exc
    expected = {(case, arm) for case in CASES for arm in ARMS}
    if set(cells) != expected:
        raise ValueError(f"missing cells: {sorted(expected - set(cells))}")
    for case in CASES:
        left, right = cells[case, "old"], cells[case, "revised"]
        if any(left[field] != right[field] for field in ("seed_hash", "task_hash")):
            raise ValueError(f"{case}: mismatched pair")
        if (
            left["context_hash"] == right["context_hash"]
            or left["role_hash"] == right["role_hash"]
        ):
            raise ValueError(f"{case}: indistinguishable arms")
    for arm in ARMS:
        if len({cells[case, arm]["role_hash"] for case in CASES}) != 1:
            raise ValueError(f"{arm}: mixed role revisions")
        if len({cells[case, arm]["context_hash"] for case in CASES}) != 1:
            raise ValueError(f"{arm}: mixed fixed guidance")
    return cells


def render(cells):
    lines = [
        "# Builder transfer pilot",
        "",
        "Joint = independent old and new checks pass, project suite passes, and maintained tests were edited.",
    ]
    for heading, cases in (
        ("Repeat", ("cli_exclude",)),
        ("Fresh tasks", tuple(case for case in CASES if case != "cli_exclude")),
    ):
        lines += [
            "",
            f"## {heading}",
            "",
            "| Case | Arm | Old | New | Independent | Project suite | Tests edited | Joint | Truncations | Tokens | Seconds |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |",
        ]
        for case in cases:
            for arm in ARMS:
                row = cells[case, arm]
                mark = lambda value: "yes" if value else "no"
                joint = (
                    row["accepted"]
                    and row["project_tests"]["passed"]
                    and row["changes"]["tests"]
                )
                lines.append(
                    f"| {case} | {arm} | {mark(row['checks']['old'])} | {mark(row['checks']['new'])} | "
                    f"{mark(row['accepted'])} | {mark(row['project_tests']['passed'])} | "
                    f"{mark(row['changes']['tests'])} | {mark(joint)} | {row['truncations']} | "
                    f"{row['usage']['total_tokens']} | {row['seconds']:.2f} |"
                )
        for arm in ARMS:
            rows = [cells[case, arm] for case in cases]
            independent = sum(row["accepted"] for row in rows)
            suite = sum(row["project_tests"]["passed"] for row in rows)
            joint = sum(
                row["accepted"]
                and row["project_tests"]["passed"]
                and row["changes"]["tests"]
                for row in rows
            )
            tokens = sum(row["usage"]["total_tokens"] for row in rows)
            seconds = sum(row["seconds"] for row in rows)
            truncations = sum(row["truncations"] for row in rows)
            lines += [
                "",
                f"{arm}: independent {independent}/{len(rows)}, suite {suite}/{len(rows)}, "
                f"joint {joint}/{len(rows)}; {tokens} tokens, {seconds:.2f} seconds, {truncations} truncations.",
            ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scores", type=Path)
    args = parser.parse_args()
    print(render(read_rows(args.scores)))


if __name__ == "__main__":
    main()
