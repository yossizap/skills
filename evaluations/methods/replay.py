#!/usr/bin/env python3
"""Recompute released descriptive contrasts from anonymous aggregate counts."""
import csv
import json
from pathlib import Path


def main():
    data = json.loads(Path(__file__).with_name("aggregate.json").read_text())
    with Path(__file__).with_name("paired.csv").open() as f:
        rows = list(csv.DictReader(f))
    for label, selected in [
        ("scheduled", rows),
        (
            "completed",
            [r for r in rows if "missing" not in (r["default"], r["catalog"])],
        ),
    ]:
        denom = sum(int(r["pairs"]) for r in selected)
        passes = [
            sum(int(r["pairs"]) for r in selected if r[arm] == "pass")
            for arm in ("default", "catalog")
        ]
        print(
            f"{label} pairs: default {passes[0]}/{denom}, catalog {passes[1]}/{denom}"
        )
    layout = data["layout_pilot"]
    assert len(layout["scores"]) == layout["runs"]
    print(
        "layout pilot points:",
        sum(layout["scores"]),
        "/",
        layout["runs"] * layout["criteria_per_run"],
    )
    for arm in ["readme", "readme_plus_pointer"]:
        pts, possible, seen, n = data["hybrid"][arm]
        assert sum(data["hybrid"]["paired_wins_ties_losses"]) == n
        print(f"hybrid {arm}: {pts}/{possible} points, route observed {seen}/{n}")
    four = data["four_way"]
    ablation = data["skill_source_ablation"]
    routing = data["top_routing"]
    public = data["public_task_challenges"]
    assert four["tasks"] * four["runs_per_task_arm"] == 10
    assert ablation["tasks"] * ablation["runs_per_task_arm"] == 12
    assert routing["tasks"] * routing["runs_per_task_arm"] == 12
    for label, arm in four["arms"].items():
        assert 0 <= arm["passed"] <= 10
        print(
            f'four-way {label}: {arm["passed"]}/10 pass; '
            f'{arm["text_score_sum"] / arm["text_score_count"]:.2f}/10 mean text score'
        )
    for label, arm in ablation["arms"].items():
        assert 0 <= arm["passed"] <= 12
        print(
            f'ablation {label}: {arm["passed"]}/12 pass; '
            f'{arm["text_score_sum"] / arm["text_score_count"]:.3f}/10 mean text score'
        )
    diagnostic = ablation["separate_example_diagnostic"]
    print(
        "separate example diagnostic: "
        f'{diagnostic["without_example_passed"]}/{diagnostic["runs_each"]} '
        f'to {diagnostic["with_example_passed"]}/{diagnostic["runs_each"]} passes'
    )
    for label, arm in routing["arms"].items():
        assert 0 <= arm["content_points"] <= arm["possible"] == 96
        exposure = (
            ""
            if "route_seen" not in arm
            else (f'; route observed {arm["route_seen"]}/{arm["route_observed"]}')
        )
        print(
            f'top routing {label}: {arm["content_points"]}/96 content points{exposure}'
        )
    print(
        "same task rankings across routing repeats: "
        f'{routing["identical_task_rankings_between_repeats"]}/{routing["tasks"]}'
    )
    for label, sample in public.items():
        n = sample["tasks"] * sample["runs_per_task_arm"]
        print(
            f'public {label}: default {sample["default_passed"]}/{n}; '
            f'catalog {sample["catalog_passed"]}/{n}'
        )


if __name__ == "__main__":
    main()
