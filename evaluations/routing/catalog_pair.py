"""Opt-in live routing against explicit before/after catalogs; offline regrade."""

import argparse
import csv
import json
from pathlib import Path
import random
import subprocess
import urllib.request

from run import ROOT, PROMPT, cases, engineering_cases, parse, repeated_ids


def snapshots(base):
    manifest = "skills-manifest.json"
    route = "profiles/shared/routing.md"

    def read(path, before):
        return (
            subprocess.check_output(
                ["git", "show", f"{base}:{path}"], cwd=ROOT, text=True
            )
            if before
            else (ROOT / path).read_text()
        )

    result = {}
    for arm in ("before", "after"):
        before = arm == "before"
        catalog = []
        for entry in json.loads(read(manifest, before))["skills"]:
            path = entry["path"] + "/SKILL.md"
            front = read(path, before).split("---", 2)[1]
            desc = next(
                line.partition(":")[2].strip()
                for line in front.splitlines()
                if line.startswith("description:")
            )
            catalog.append(f"{entry['name']}: {desc}")
        result[arm] = read(route, before) + "\nAvailable skills:\n" + "\n".join(catalog)
    return result


def grade(rows, records):
    expected = {r[0]: r[2].split("|") for r in rows}
    predictions = {"before": {}, "after": {}}
    for record in records:
        ids, arm = record["ids"], record["arm"]
        if (
            len(set(ids)) != len(ids)
            or set(ids) - expected.keys()
            or set(ids) & predictions[arm].keys()
        ):
            raise ValueError("unexpected or repeated case")
        state = record.get("state")
        if state == "completed":
            try:
                answers = parse(record["reply"], len(ids))
            except ValueError:
                answers = ["INVALID"] * len(ids)
        elif state in ("failed", "blocked"):
            answers = [state.upper()] * len(ids)
        else:
            raise ValueError("unexpected batch state")
        predictions[arm].update(zip(ids, answers))
    for i, area, labels, _ in rows:
        yield [i, area, labels, *(p.get(i, "MISSING") for p in predictions.values())]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output", type=Path)
    ap.add_argument("--base", default="HEAD")
    ap.add_argument("--seed", type=int, default=173)
    ap.add_argument("--model")
    ap.add_argument("--endpoint", help="OpenAI-compatible base URL for local inference")
    ap.add_argument("--replay", action="store_true")
    args = ap.parse_args()
    if args.replay:
        rows = json.loads((args.output / "plan.json").read_text())["rows"]
    else:
        if not args.model:
            ap.error("live mode requires --model")
        base = subprocess.check_output(
            ["git", "rev-parse", args.base], cwd=ROOT, text=True
        ).strip()
        guidance = snapshots(base)
        challenge = cases(True)
        duplicates = repeated_ids(challenge)
        rows = (
            cases()
            + [r for r in challenge if r[0] not in duplicates]
            + engineering_cases()
        )
        random.Random(args.seed).shuffle(rows)
        args.output.mkdir(parents=True, exist_ok=False)
        (args.output / "plan.json").write_text(
            json.dumps(
                dict(
                    rows=rows,
                    base=base,
                    model=args.model,
                    endpoint=args.endpoint,
                    seed=args.seed,
                    guidance=guidance,
                ),
                indent=2,
            )
        )
        for i in range(0, len(rows), 16):
            batch = rows[i : i + 16]
            for arm in ("before", "after") if i % 32 == 0 else ("after", "before"):
                prompt = (
                    PROMPT
                    + guidance[arm]
                    + "\nRequests:\n"
                    + "".join(f"{n}. {r[3]}\n" for n, r in enumerate(batch, 1))
                )
                record = dict(ids=[r[0] for r in batch], arm=arm, state="completed")
                try:
                    if args.endpoint:
                        request = urllib.request.Request(
                            args.endpoint.rstrip("/") + "/chat/completions",
                            json.dumps(
                                dict(
                                    model=args.model,
                                    messages=[dict(role="user", content=prompt)],
                                    temperature=0,
                                    max_tokens=768,
                                )
                            ).encode(),
                            {"Content-Type": "application/json"},
                        )
                        with urllib.request.urlopen(request, timeout=180) as response:
                            raw = json.load(response)
                        record.update(
                            reply=raw["choices"][0]["message"]["content"],
                            usage=raw.get("usage"),
                        )
                    else:
                        proc = subprocess.run(
                            ["opencode", "run", "-m", args.model, prompt],
                            cwd="/tmp",
                            capture_output=True,
                            text=True,
                            timeout=180,
                            check=True,
                        )
                        record.update(reply=proc.stdout, stderr=proc.stderr)
                except (
                    OSError,
                    subprocess.SubprocessError,
                    ValueError,
                    KeyError,
                    IndexError,
                ) as exc:
                    record.update(state="failed", error=str(exc)[:500])
                (args.output / f"{i:04}-{arm}.json").write_text(
                    json.dumps(record, indent=2)
                )
                print(i, arm, record["state"], flush=True)
    records = [
        json.loads(p.read_text()) for p in sorted(args.output.glob("[0-9]*-*.json"))
    ]
    with (args.output / "scores.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t")
        writer.writerow(["id", "area", "expected", "before", "after"])
        writer.writerows(grade(rows, records))


if __name__ == "__main__":
    main()
