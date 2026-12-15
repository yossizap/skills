"""Recompute paired results from the published predictions, without a model."""

import collections
import csv
import sys
from pathlib import Path
from run import cases, repeated_ids


def report(path, challenge=False):
    expected = {i: (area, labels) for i, area, labels, _ in cases(challenge)}
    repeated = repeated_ids(cases(challenge))
    groups = collections.defaultdict(collections.Counter)
    with path.open() as file:
        for r in csv.DictReader(file, delimiter="\t"):
            area, labels = expected.pop(r["id"])
            if (area, labels) != (r["area"], r["expected"]):
                raise ValueError("Case definitions changed")
            if r["id"] in repeated:
                continue
            a, b = [int(r[k] in labels.split("|")) for k in ("baseline", "routed")]
            for group in [area, "total"] + (["trivial"] if labels == "NONE" else []):
                groups[group].update(
                    n=1, baseline=a, routed=b, gains=int(b > a), losses=int(b < a)
                )
    if expected:
        raise ValueError("Incomplete results")
    print("area n baseline routed gains losses")
    for name, counts in sorted(groups.items()):
        print(
            name,
            *(counts[key] for key in ("n", "baseline", "routed", "gains", "losses"))
        )


if __name__ == "__main__":
    report(Path(sys.argv[1]), "--challenge" in sys.argv)
