#!/usr/bin/env python3
"""Recompute descriptive aggregates from the public, anonymized case records."""
import csv
import pathlib
import statistics

data = pathlib.Path(__file__).with_name("cases.csv")
rows = list(csv.DictReader(data.open(newline="")))
assert len(rows) == 22
assert len({(r["case"], r["method"]) for r in rows}) == len(rows)
for r in rows:
    for key in (
        "completed",
        "valid",
        "full_pass",
        "passed",
        "tests",
        "input_tokens",
        "cached_input_tokens",
        "output_tokens",
        "peak_input_tokens",
    ):
        r[key] = int(r[key])
    r["seconds"] = float(r["seconds"])
    assert r["completed"] == r["valid"] == 1
    assert 0 <= r["passed"] <= r["tests"]
    assert 0 <= r["cached_input_tokens"] <= r["input_tokens"]
    assert r["full_pass"] == int(r["passed"] == r["tests"])

print("method,cases,full_passes,seconds,input,cached,uncached,output,median_peak")
for method in ("baseline", "ours", "superpowers", "task-specific"):
    group = [r for r in rows if r["method"] == method]
    assert len(group) == (4 if method == "task-specific" else 6)
    values = [
        method,
        len(group),
        sum(r["full_pass"] for r in group),
        f'{sum(r["seconds"] for r in group):.1f}',
        sum(r["input_tokens"] for r in group),
        sum(r["cached_input_tokens"] for r in group),
        sum(r["input_tokens"] - r["cached_input_tokens"] for r in group),
        sum(r["output_tokens"] for r in group),
        int(statistics.median(r["peak_input_tokens"] for r in group)),
    ]
    print(*values, sep=",")
