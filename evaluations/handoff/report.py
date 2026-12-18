# SPDX-License-Identifier: Apache-2.0
"""Summarize complete trial pairs without executing model output."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if len(sys.argv) > 1:
    root = Path(sys.argv[1])
    rows = {
        f"{case}-{arm}/{stage}": json.loads(
            (root / f"{case}-{arm}" / f"{stage}.json").read_text()
        )
        for case in ("queue", "library", "cli")
        for arm in ("role", "skill")
        for stage in ("create", "use")
    }
    print(json.dumps(rows, indent=2))
else:
    rows = json.loads((HERE / "results.json").read_text())
    for stage in ("create", "use"):
        for arm in ("role", "skill"):
            items = [
                rows[f"{case}-{arm}/{stage}"] for case in ("queue", "library", "cli")
            ]
            usage = [r["usage"] for r in items]
            totals = [u["input_tokens"] + u["output_tokens"] for u in usage]
            uncached = [n - u["cached_input_tokens"] for n, u in zip(totals, usage)]
            print(
                stage,
                arm,
                "tokens",
                sum(totals),
                "uncached + output",
                sum(uncached),
                "seconds",
                round(sum(r["seconds"] for r in items), 1),
                "events",
                sum(r["tools"] for r in items),
            )
            print("queue, library, cli", totals)

    runs = json.loads((HERE / "maintenance.json").read_text())
    for arm in ("plain", "skill"):
        sample = [
            runs[f"{name}-{seed}-{arm}"]
            for name in ("queue", "library", "cli")
            for seed in ("role", "skill")
        ]
        tokens = sum(
            r["usage"]["input_tokens"]
            - r["usage"]["cached_input_tokens"]
            + r["usage"]["output_tokens"]
            for r in sample
        )
        print(
            "Maintenance",
            arm,
            "uncached input plus output",
            tokens,
            "seconds",
            sum(r["seconds"] for r in sample),
        )
