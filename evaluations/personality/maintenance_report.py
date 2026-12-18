# SPDX-License-Identifier: Apache-2.0
"""Render a complete sanitized maintenance pilot log as offline Markdown."""

import argparse
import json
import re
from pathlib import Path

NAMES = ("queue", "library", "cli")
ARMS = ("skills", "combined")
SEED = "role"
HASH = re.compile(r"[0-9a-f]{64}\Z")
TERMINATIONS = {"done", "truncated", "repeated", "retry", "run"}


def read_rows(path):
    cells = {}
    models = set()
    for number, line in enumerate(path.read_text().splitlines(), 1):
        try:
            row = json.loads(line)
            if not isinstance(row, dict):
                raise ValueError("row must be an object")
            name, seed, arm = (row[key] for key in ("name", "seed", "arm"))
            if name not in NAMES or seed != SEED or arm not in ARMS:
                raise ValueError("unexpected cell")
            key = (name, arm)
            if key in cells:
                raise ValueError(f"duplicate cell {key}")
            for field in ("seed_hash", "task_hash", "context_hash"):
                if not isinstance(row[field], str) or not HASH.fullmatch(row[field]):
                    raise ValueError(f"invalid {field}")
            if row["precheck"] != {"old": True, "new": False}:
                raise ValueError("invalid starting seed checks")
            checks = row["checks"]
            if not isinstance(checks, dict) or set(checks) != {"old", "new"}:
                raise ValueError("invalid grader checks")
            if not all(type(value) is bool for value in checks.values()):
                raise ValueError("invalid grader value")
            for field in ("accepted", "did_edits", "done", "thinking_seen"):
                if type(row[field]) is not bool:
                    raise ValueError(f"invalid {field}")
            if row["accepted"] != (checks["old"] and checks["new"]):
                raise ValueError("accepted disagrees with grader")
            if row["termination"] not in TERMINATIONS:
                raise ValueError("invalid termination")
            if row["done"] != (row["termination"] == "done"):
                raise ValueError("DONE disagrees with termination")
            if not row["model"] or not isinstance(row["model"], str):
                raise ValueError("invalid model")
            models.add(row["model"])
            for field in (
                "turns",
                "shell_calls",
                "failed_shell_commands",
                "unknown_shell_exits",
                "truncations",
            ):
                if type(row[field]) is not int or row[field] < 0:
                    raise ValueError(f"invalid {field}")
            if (
                row["failed_shell_commands"] + row["unknown_shell_exits"]
                > row["shell_calls"]
            ):
                raise ValueError("shell counts exceed calls")
            if row["truncations"] > row["turns"]:
                raise ValueError("truncations exceed turns")
            flags, stops = row["thinking_flags"], row["stops"]
            if not isinstance(flags, list) or len(flags) != row["turns"]:
                raise ValueError("thinking flags disagree with turns")
            if any(type(flag) is not bool for flag in flags):
                raise ValueError("invalid thinking flag")
            if not flags or not all(flags) or not row["thinking_seen"]:
                raise ValueError("missing or mixed thinking mode evidence")
            if not isinstance(stops, list) or len(stops) != row["turns"]:
                raise ValueError("stops disagree with turns")
            if any(not isinstance(stop, str) or not stop for stop in stops):
                raise ValueError("invalid stop")
            if row["truncations"] != sum(stop != "stop" for stop in stops):
                raise ValueError("truncations disagree with stops")
            if row["termination"] == "truncated" and stops[-1] == "stop":
                raise ValueError("truncated termination requires non-stop finish")
            usage = row["usage"]
            for field in ("prompt_tokens", "completion_tokens", "total_tokens"):
                if type(usage[field]) is not int or usage[field] < 0:
                    raise ValueError(f"invalid {field}")
            if (
                usage["total_tokens"]
                != usage["prompt_tokens"] + usage["completion_tokens"]
            ):
                raise ValueError("inconsistent token totals")
            if type(row["seconds"]) not in (int, float) or not 0 <= row[
                "seconds"
            ] < float("inf"):
                raise ValueError("invalid seconds")
            cells[key] = row
        except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
            raise ValueError(f"line {number}: {exc}") from exc
    expected = {(name, arm) for name in NAMES for arm in ARMS}
    if set(cells) != expected:
        raise ValueError(f"missing cells: {sorted(expected - set(cells))}")
    if len(models) != 1:
        raise ValueError("model mismatch")
    for name in NAMES:
        left, right = (cells[name, arm] for arm in ARMS)
        for field in ("seed_hash", "task_hash"):
            if left[field] != right[field]:
                raise ValueError(f"{name}: {field} mismatch between arms")
        if left["context_hash"] == right["context_hash"]:
            raise ValueError(f"{name}: arms share context hash")
    return cells, models.pop()


def render(cells, model):
    lines = [
        f"# Maintenance pilot: {model}",
        "",
        "Six matched trials: three tasks, role seed, skills and combined arms. Acceptance requires both old and new graders to pass. DONE is the agent's own completion signal.",
        "",
        "| Task | Arm | Old | New | Accepted | Edits | DONE | Termination | Thinking observed | Prompt tokens | Generated tokens | Seconds | Shell calls | Failed shell exits | Unknown exits | Truncations |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    mark = lambda value: "yes" if value else "no"
    for name in NAMES:
        for arm in ARMS:
            row = cells[name, arm]
            lines.append(
                f"| {name} | {arm} | {mark(row['checks']['old'])} | {mark(row['checks']['new'])} | "
                f"{mark(row['accepted'])} | {mark(row['did_edits'])} | {mark(row['done'])} | "
                f"{row['termination']} | {mark(row['thinking_seen'])} | "
                f"{row['usage']['prompt_tokens']} | {row['usage']['completion_tokens']} | "
                f"{row['seconds']:.2f} | {row['shell_calls']} | {row['failed_shell_commands']} | "
                f"{row['unknown_shell_exits']} | {row['truncations']} |"
            )
    wins = sum(
        cells[name, "combined"]["accepted"] and not cells[name, "skills"]["accepted"]
        for name in NAMES
    )
    losses = sum(
        cells[name, "skills"]["accepted"] and not cells[name, "combined"]["accepted"]
        for name in NAMES
    )
    ties = len(NAMES) - wins - losses
    lines.extend(
        (
            "",
            f"Combined vs skills: **{wins} wins, {losses} losses, {ties} ties** on paired acceptance.",
        )
    )
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path, help="sanitized maintenance-results.jsonl")
    args = parser.parse_args()
    cells, model = read_rows(args.log)
    print(render(cells, model))


if __name__ == "__main__":
    main()
