# SPDX-License-Identifier: Apache-2.0
"""Make blind, editable packets and join reviewed scores to private run metadata."""
import argparse
import json
import random
from pathlib import Path
from score import case, packet


def create(records, dest):
    if dest.with_name(dest.name + ".key.json").exists():
        raise FileExistsError("Keep the existing key with its review sheets")
    dest.mkdir(parents=True, exist_ok=False)
    index = {}
    random.SystemRandom().shuffle(records)
    for r in records:
        row = case(r["case"])
        if "rubric" not in row:
            continue
        name = f"{len(index)+1:03}.json"
        index[name] = {
            k: r.get(k, 0)
            for k in ["case", "model", "arm", "stage", "status", "seconds", "usage"]
        }
        sheet = packet(r)
        sheet.update(
            ratings=[dict(score=None, support="") for _ in row["rubric"]],
            contradictions=[],
            reviewer="",
        )
        (dest / name).write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + "\n")
    dest.with_name(dest.name + ".key.json").write_text(
        json.dumps(index, indent=2) + "\n"
    )


def summarize(dest):
    index = json.loads(dest.with_name(dest.name + ".key.json").read_text())
    print("case model arm stage status score elapsed_s input output reviewer")
    for name, r in sorted(
        index.items(),
        key=lambda pair: tuple(
            str(pair[1][k]) for k in ["case", "model", "arm", "stage"]
        ),
    ):
        sheet = json.loads((dest / name).read_text())
        ratings = sheet["ratings"]
        if len(ratings) != len(case(r["case"])["rubric"]):
            raise ValueError(name)
        scores = []
        for item in ratings:
            v = item["score"]
            if v is None:
                continue
            if (
                type(v) != int
                or v not in (0, 1, 2)
                or not item["support"].strip()
                or not sheet["reviewer"].strip()
            ):
                raise ValueError(name)
            scores.append(v)
        total = (
            f"{sum(scores)}/{len(scores)*2}"
            if len(scores) == len(ratings)
            else "unresolved"
        )
        if r["status"] != 0:
            total = "failed"
        print(
            r["case"],
            r["model"],
            r["arm"],
            r["stage"],
            r["status"],
            total,
            r["seconds"],
            *[r["usage"].get(k, "?") for k in ["input_tokens", "output_tokens"]],
            sheet["reviewer"],
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    p.add_argument("--from-trials", type=Path)
    p.add_argument("--pilot", action="store_true")
    a = p.parse_args()
    if a.pilot:
        create(
            json.loads(Path(__file__).with_name("answers.json").read_text()),
            a.directory,
        )
    elif a.from_trials:
        create(
            [json.loads(f.read_text()) for f in a.from_trials.glob("*.json")],
            a.directory,
        )
    else:
        summarize(a.directory)
