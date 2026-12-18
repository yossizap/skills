# SPDX-License-Identifier: Apache-2.0
"""Validate complete four-way CPU blocks and compare matched outcomes."""
import argparse
import json
from pathlib import Path
from live import ARMS

PROJECTS = dict(queue=2, library=2, ranges=2, cli=2)
PROBLEMS = dict(
    code0=4,
    code1=4,
    code2=4,
    architecture=8,
    writing=8,
    navigation=10,
    routing=30,
    debug=8,
)


def load(root, scope):
    tasks = (
        {**PROJECTS, **PROBLEMS}
        if scope == "all"
        else PROJECTS if scope == "projects" else PROBLEMS
    )
    rows = {}
    for model in ("4b", "9b"):
        for task, count in tasks.items():
            source = root / f"{model}-{task}" / "results.jsonl"
            cases = set()
            for line in source.read_text().splitlines():
                r = json.loads(line)
                if task in PROJECTS:
                    if r["case"] != task or r["stage"] not in ("create", "use"):
                        raise ValueError(source)
                    name, group = task, r["stage"]
                else:
                    if r["group"] != task:
                        raise ValueError(source)
                    name, group = r["case"], "code" if task.startswith("code") else task
                ar = r["arm"]
                key = (model, group, name, ar)
                if (
                    key in rows
                    or ar not in ARMS
                    or model != r["model"]
                    or type(r["accepted"]) is not bool
                ):
                    raise ValueError(f"Invalid or duplicate result {key}")
                cases.add((group, name))
                rows[key] = r
            if len(cases) != count:
                raise ValueError(f"Incomplete case set in {source}")
    for model, group, name, arm in rows:
        for m in ("4b", "9b"):
            for a in ARMS:
                if (m, group, name, a) not in rows:
                    raise ValueError(f"Missing {m} {group} {name} {a}")
    return rows


def costs(row):
    trace = row.get("trace", row)
    calls = trace.get("calls", [trace])
    return trace["seconds"], sum(c["usage"]["total_tokens"] for c in calls), len(calls)


def report(rows):
    print(
        "| Model | Task | Cases | Baseline | Skills | Persona | Both | Skills wins/losses vs baseline | Both wins/losses vs baseline |"
    )
    print("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for m, g in sorted({k[:2] for k in rows}):
        names = {name for model, group, name, _ in rows if (model, group) == (m, g)}
        scores = [{n for n in names if rows[m, g, n, a]["accepted"]} for a in ARMS]
        deltas = [
            f"{len(s-scores[0])}/{len(scores[0]-s)}" for s in (scores[1], scores[3])
        ]
        print("", m, g, len(names), *map(len, scores), *deltas, "", sep=" | ")
    print("\n| Model | Arm | Accepted | Total tokens | Calls | Summed trial seconds |")
    print("|---|---|---:|---:|---:|---:|")
    for m in ("4b", "9b"):
        for a in ARMS:
            subset = [
                r for (model, _, _, arm), r in rows.items() if (model, arm) == (m, a)
            ]
            seconds, tokens, calls = map(sum, zip(*map(costs, subset)))
            print(
                f"| {m} | {a} | {sum(r['accepted'] for r in subset)}/{len(subset)} | {tokens} | {calls} | {seconds:.1f} |"
            )
    if any(k[1] == "create" for k in rows):
        print(
            "\n| Model | Arm | Use passed after passing creation | Use passed after failing creation | Empty starting listings | First action truncated during creation |"
        )
        print("|---|---|---:|---:|---:|---:|")
        for model in ("4b", "9b"):
            for arm in ARMS:
                pairs = [
                    (rows[model, "create", name, arm], rows[model, "use", name, arm])
                    for name in PROJECTS
                ]
                rates = []
                for ok in (True, False):
                    subset = [u for c, u in pairs if c["accepted"] == ok]
                    rates.append(
                        f"{sum(u['accepted'] for u in subset)}/{len(subset)}"
                        if subset
                        else "—"
                    )
                empty = sum(
                    u["trace"]["messages"][1]["content"].startswith(
                        "Initial /project listing:\nExit 0\n\nActive request:"
                    )
                    for _, u in pairs
                )
                truncated = sum(
                    c["calls"] == 1 and c["trace"]["last_action"] == "truncated"
                    for c, _ in pairs
                )
                print("", model, arm, *rates, empty, truncated, "", sep=" | ")
    print(
        "\nCreation and use share a project. Scores describe this workload. Times exclude staging and independent grading."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument(
        "scope", choices=["all", "projects", "problems"], default="all", nargs="?"
    )
    args = parser.parse_args()
    report(load(args.folder, args.scope))
