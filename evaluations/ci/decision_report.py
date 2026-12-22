# SPDX-License-Identifier: Apache-2.0
"""Compare saved engineering decisions without contacting a provider."""

import argparse
import hashlib
import json
from pathlib import Path

if __package__:
    from .live import engineering_cases
    from .regrade_engineering import grade
else:
    from live import engineering_cases
    from regrade_engineering import grade


def summarize(rows, partial=False):
    models = {r.get("model") for r in rows}
    if len(models) != 1 or not all(models):
        raise ValueError("Expected one named model per file")
    model = models.pop()
    if not isinstance(model, str) or "|" in model or not model.isprintable():
        raise ValueError("Invalid model label")
    scored = {k: (a, b) for k, a, b in grade(rows, partial=partial)}
    metrics = {}
    for arm in ("baseline", "skills"):
        observed = [r for r in rows if r["arm"] == arm]
        usage = [(r.get("usage") or {}).get("total_tokens") for r in observed]
        metrics[arm] = {
            "observed": len(observed),
            "invalid": sum(r["answer"] == "invalid" for r in observed),
            "tokens": sum(usage) if usage and None not in usage else None,
        }

    def group(keys):
        pairs = [scored[k] for k in keys if k in scored]
        return dict(
            planned=len(keys),
            matched=len(pairs),
            baseline=sum(a == 2 for a, b in pairs),
            skills=sum(b == 2 for a, b in pairs),
            gains=sum(a < 2 and b == 2 for a, b in pairs),
            losses=sum(a == 2 and b < 2 for a, b in pairs),
        )

    groups = {}
    all_keys = []
    levels = {}
    for skill, (_, _, questions) in engineering_cases().items():
        keys = [f"{skill}-{i}" for i in range(len(questions))]
        groups[skill] = group(keys)
        all_keys.extend(keys)
        for i, key in enumerate(keys):
            levels.setdefault(i, []).append(key)
    return dict(
        model=model,
        metrics=metrics,
        total=group(all_keys),
        skills=groups,
        levels={str(i): group(keys) for i, keys in levels.items()},
    )


def markdown(report):
    yield "# Engineering decisions"
    yield ""
    yield "Pass requires both answer orders. Only complete four-response cases enter paired scores. Invalid answers count as misses. A dash means unavailable."
    for section in ("total", "levels", "skills"):
        yield ""
        yield (
            "| Model | "
            + section.title()
            + " | Matched / planned | Baseline | Skills | Gains | Losses |"
        )
        yield "|---|---|---:|---:|---:|---:|---:|"
        for run in report["runs"]:
            groups = {"All": run["total"]} if section == "total" else run[section]
            for name, row in groups.items():
                values = [
                    str(row[k]) if row["matched"] else "—"
                    for k in ("baseline", "skills", "gains", "losses")
                ]
                yield (
                    f"| {run['model']} | {name} | {row['matched']}/{row['planned']} | "
                    + " | ".join(values)
                    + " |"
                )
    yield ""
    yield "| Model | Arm | Observed | Missing | Invalid | Observed tokens |"
    yield "|---|---|---:|---:|---:|---:|"
    for run in report["runs"]:
        for arm, m in run["metrics"].items():
            tokens = m["tokens"] if m["tokens"] is not None else "—"
            missing = run["total"]["planned"] * 2 - m["observed"]
            yield f"| {run['model']} | {arm} | {m['observed']} | {missing} | {m['invalid']} | {tokens} |"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path, nargs="+")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--partial", action="store_true")
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    runs = []
    for path in args.inputs:
        data = path.read_bytes()
        run = summarize([json.loads(line) for line in data.splitlines()], args.partial)
        run["sha256"] = hashlib.sha256(data).hexdigest()
        runs.append(run)
    if len({r["model"] for r in runs}) != len(runs):
        parser.error(
            "Duplicate model; use separate output directories for different revisions"
        )
    runs.sort(key=lambda r: r["model"])
    fixture = Path(__file__).with_name("engineering.tsv")
    report = dict(
        fixture_sha256=hashlib.sha256(fixture.read_bytes()).hexdigest(), runs=runs
    )
    args.out.mkdir(parents=True, exist_ok=False)
    (args.out / "report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n"
    )
    (args.out / "report.md").write_text("\n".join(markdown(report)) + "\n")
    if args.plot:
        import plotly.graph_objects as go

        figure = go.Figure()
        for arm in ("baseline", "skills"):
            figure.add_bar(
                name=arm,
                x=[f"{r['model']} ({r['total']['matched']} matched)" for r in runs],
                y=[r["total"][arm] if r["total"]["matched"] else None for r in runs],
            )
        figure.update_layout(
            yaxis_title="Cases correct in both orders", barmode="group"
        )
        figure.write_html(
            str(args.out / "report.html"), include_plotlyjs=True, div_id="decisions"
        )


if __name__ == "__main__":
    main()
