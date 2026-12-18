# SPDX-License-Identifier: Apache-2.0
"""Compare sanitized CPU engineering results with a compatible baseline.

For a reproducibility check, replay the baseline into a temporary directory and
diff its report.md with the reviewed copy.
"""
import argparse
from contextlib import redirect_stdout
from io import StringIO
import json
import math
from pathlib import Path

from compare_results import PROJECTS, PROBLEMS, costs, load, report
from live import ARMS

VERSION = "engineering-v1"
MODELS = {
    "4b": "Qwen3.5-4B-Q4_K_M:00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4",
    "9b": "Qwen3.5-9B-Q4_K_M:03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8",
}
BASELINE = Path(__file__).with_name("baseline.json")


def snapshot(rows):
    cases = []
    for (model, group, name, arm), row in sorted(rows.items()):
        seconds, tokens, calls = costs(row)
        cases.append(
            dict(
                model=model,
                group=group,
                case=name,
                arm=arm,
                accepted=row["accepted"],
                tokens=tokens,
                calls=calls,
                seconds=round(seconds, 3),
            )
        )
    return dict(benchmark=VERSION, models=MODELS, cases=cases)


def case_key(row):
    return (row["model"], row["group"], row["case"], row["arm"])


def validate(data):
    if (
        not isinstance(data, dict)
        or data.get("benchmark") != VERSION
        or data.get("models") != MODELS
    ):
        raise ValueError("Incompatible benchmark version or model identity")
    if not isinstance(data.get("cases"), list) or not data["cases"]:
        raise ValueError("Invalid snapshot cases")
    seen = set()
    for row in data["cases"]:
        if not isinstance(row, dict) or set(row) != {
            "model",
            "group",
            "case",
            "arm",
            "accepted",
            "tokens",
            "calls",
            "seconds",
        }:
            raise ValueError("Malformed snapshot row")
        if (
            row["model"] not in MODELS
            or row["arm"] not in ARMS
            or not isinstance(row["group"], str)
            or not row["group"]
            or not isinstance(row["case"], str)
            or not row["case"]
            or type(row["accepted"]) is not bool
            or type(row["tokens"]) is not int
            or row["tokens"] < 0
            or type(row["calls"]) is not int
            or row["calls"] < 1
            or type(row["seconds"]) not in (int, float)
            or row["seconds"] < 0
            or not math.isfinite(row["seconds"])
        ):
            raise ValueError("Malformed snapshot row")
        key = case_key(row)
        if key in seen:
            raise ValueError(f"Duplicate snapshot case: {key}")
        seen.add(key)
    expected = {
        "create": len(PROJECTS),
        "use": len(PROJECTS),
        "code": sum(PROBLEMS[name] for name in ("code0", "code1", "code2")),
        **{
            name: count
            for name, count in PROBLEMS.items()
            if not name.startswith("code")
        },
    }
    groups = {row["group"] for row in data["cases"]}
    project_groups = {"create", "use"}
    problem_groups = set(expected) - project_groups
    scope = snapshot_scope(data)
    required = (
        set(expected)
        if scope == "all"
        else project_groups if scope == "projects" else problem_groups
    )
    if groups != required:
        raise ValueError(
            f"Incomplete snapshot topics: expected={sorted(required)}, found={sorted(groups)}"
        )
    for group in required:
        names = {row["case"] for row in data["cases"] if row["group"] == group}
        if len(names) != expected[group] or (
            group in project_groups and names != set(PROJECTS)
        ):
            raise ValueError(f"Incomplete snapshot cases for {group}")
        for model in MODELS:
            for arm in ARMS:
                found = {
                    row["case"]
                    for row in data["cases"]
                    if (row["model"], row["group"], row["arm"]) == (model, group, arm)
                }
                if found != names:
                    raise ValueError(
                        f"Incomplete snapshot coverage for {model}/{group}/{arm}"
                    )
    return data


def snapshot_scope(data):
    groups = {row["group"] for row in data["cases"]}
    projects = bool(groups & {"create", "use"})
    problems = bool(groups - {"create", "use"})
    return "all" if projects and problems else "projects" if projects else "problems"


def select_baseline(data, scope):
    validate(data)
    allowed = (
        set(PROJECTS)
        if scope == "projects"
        else set(PROBLEMS) if scope == "problems" else set(PROJECTS) | set(PROBLEMS)
    )
    selected = []
    for row in data["cases"]:
        key = case_key(row)
        task = (
            row["case"] if row["group"] in ("create", "use", "code") else row["group"]
        )
        if row["group"] == "code":
            task = "code"  # Code cases are checked by exact case identity below.
        if task in allowed or (
            task == "code" and any(x.startswith("code") for x in allowed)
        ):
            selected.append(row)
    return selected


def compare(current, baseline):
    old = {case_key(row): row for row in baseline}
    now = {case_key(row): row for row in current["cases"]}
    missing = sorted(set(old) - set(now))
    added = sorted(set(now) - set(old))
    if missing or added:
        raise ValueError(f"Incompatible case set: missing={missing}; added={added}")
    return old, now


def label(key):
    return "/".join(key)


def render(rows, current, old=None, now=None, frozen=False):
    out = StringIO()
    out.write(
        (
            "# Frozen CPU engineering reference\n\n"
            if frozen
            else "# CPU engineering comparison\n\n"
        )
        + f"Benchmark: `{VERSION}`. Model identities: "
        + ", ".join(f"`{k}` `{v}`" for k, v in MODELS.items())
        + ".\n\n"
    )
    out.write("## Current workload report\n\n")
    if rows is None:
        out.write("| Model | Arm | Accepted | Tokens | Calls | Seconds |\n")
        out.write("|---|---|---:|---:|---:|---:|\n")
        for model in MODELS:
            for arm in ARMS:
                subset = [
                    r
                    for r in current["cases"]
                    if r["model"] == model and r["arm"] == arm
                ]
                out.write(
                    f"| {model} | {arm} | {sum(r['accepted'] for r in subset)}/{len(subset)} | "
                    f"{sum(r['tokens'] for r in subset)} | {sum(r['calls'] for r in subset)} | "
                    f"{sum(r['seconds'] for r in subset):.1f} |\n"
                )
        out.write(
            "\nReplayed from sanitized snapshot; trace-only handoff diagnostics are unavailable.\n"
        )
    else:
        with redirect_stdout(out):
            report(rows)
    if frozen:
        out.write("\n## Per-topic scores\n\n")
        out.write("| Model | Topic | Baseline | Skills | Personality | Combined |\n")
        out.write("|---|---|---:|---:|---:|---:|\n")
        for model in MODELS:
            for group in sorted(
                {r["group"] for r in current["cases"] if r["model"] == model}
            ):
                cells = []
                for arm in ARMS:
                    subset = [
                        r
                        for r in current["cases"]
                        if (r["model"], r["group"], r["arm"]) == (model, group, arm)
                    ]
                    cells.append(f"{sum(r['accepted'] for r in subset)}/{len(subset)}")
                out.write(f"| {model} | {group} | " + " | ".join(cells) + " |\n")
        out.write("\nFrozen reference: no comparison or change deltas are implied.\n")
        return out.getvalue()
    out.write("\n## Changes against reference\n\n")
    out.write(
        "| Model | Arm | Accepted | Δ accepted | Tokens | Δ tokens | Calls | Δ calls | Seconds | Δ seconds |\n"
    )
    out.write("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|\n")
    for model in MODELS:
        for arm in ARMS:
            keys = [k for k in now if k[0] == model and k[3] == arm]

            def total(source, field):
                return sum(source[k][field] for k in keys)

            values = [total(now, f) for f in ("accepted", "tokens", "calls", "seconds")]
            prior = [total(old, f) for f in ("accepted", "tokens", "calls", "seconds")]
            out.write(
                f"| {model} | {arm} | {values[0]}/{len(keys)} | {values[0]-prior[0]:+} | "
                f"{values[1]} | {values[1]-prior[1]:+} | {values[2]} | {values[2]-prior[2]:+} | "
                f"{values[3]:.1f} | {values[3]-prior[3]:+.1f} |\n"
            )
    gains = [k for k in sorted(now) if now[k]["accepted"] and not old[k]["accepted"]]
    regressions = [
        k for k in sorted(now) if old[k]["accepted"] and not now[k]["accepted"]
    ]
    changed = [
        k
        for k in sorted(now)
        if any(
            now[k][f] != old[k][f] for f in ("accepted", "tokens", "calls", "seconds")
        )
    ]
    for title, keys in (("Gains", gains), ("Regressions", regressions)):
        out.write(f"\n### {title}\n\n")
        out.write(
            "\n".join(f"- `{label(k)}`" for k in keys) + "\n" if keys else "None.\n"
        )
    out.write(
        f"\nChanged cases (outcome or cost): {len(changed)}/{len(now)}. Missing cases: 0.\n"
    )
    out.write(
        f"Outcome changes: {len(gains) + len(regressions)}; cost-only changes: {len(changed) - len(gains) - len(regressions)}.\n"
    )
    out.write("\n## Personality contrasts in current results\n\n")
    out.write("| Model | Contrast | Gains | Regressions |\n|---|---|---|---|\n")
    for model in MODELS:
        for candidate, reference in (
            ("personality", "baseline"),
            ("combined", "skills"),
        ):
            names = sorted({(g, c) for m, g, c, a in now if m == model})
            gain = [
                f"{g}/{c}"
                for g, c in names
                if now[model, g, c, candidate]["accepted"]
                and not now[model, g, c, reference]["accepted"]
            ]
            loss = [
                f"{g}/{c}"
                for g, c in names
                if now[model, g, c, reference]["accepted"]
                and not now[model, g, c, candidate]["accepted"]
            ]
            out.write(
                f"| {model} | {candidate} vs {reference} | {', '.join(gain) or '—'} | {', '.join(loss) or '—'} |\n"
            )
    return out.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("measurements", type=Path, nargs="?")
    parser.add_argument("scope", choices=("all", "projects", "problems"), nargs="?")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument(
        "--replay", type=Path, help="Render a sanitized snapshot without measurements"
    )
    args = parser.parse_args()
    if args.replay:
        if args.measurements or args.scope:
            parser.error("--replay does not accept measurements or scope")
        rows = None
        current = validate(json.loads(args.replay.read_text()))
        if args.baseline:
            baseline = select_baseline(
                json.loads(args.baseline.read_text()), snapshot_scope(current)
            )
            old, now = compare(current, baseline)
            text = render(rows, current, old, now)
        else:
            text = render(rows, current, frozen=True)
    else:
        if args.measurements is None or args.scope is None:
            parser.error("measurements and scope are required")
        rows = load(args.measurements, args.scope)
        current = validate(snapshot(rows))
        baseline = select_baseline(
            json.loads((args.baseline or BASELINE).read_text()), args.scope
        )
        old, now = compare(current, baseline)
        text = render(rows, current, old, now)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "current.json").write_text(json.dumps(current, indent=2) + "\n")
    (args.out / "report.md").write_text(text)


if __name__ == "__main__":
    main()
