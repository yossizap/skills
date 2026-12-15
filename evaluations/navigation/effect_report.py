# SPDX-License-Identifier: Apache-2.0
"""Compare paired results by task, never combine stages into one score."""
import argparse
import json
from pathlib import Path
from effect import ARCHIVE, TASKS, WINDOW, samples, grade
from effect_probes import ARMS, keys, score
from collections import defaultdict
from effect_clarity import CASES as WORDING

BLOCKS = {
    "controls": ("beat", "extend"),
    "hard": ("fork", "decimate"),
    "features": ("pack", "packets"),
}


def validate(code, probes, models, image=None):
    expected = {(m, n, a) for m in models for n in TASKS for a in ARMS}
    seen = {
        (m, s, n, a, b)
        for m in models
        for s, n in keys()
        for a in ARMS
        for b in [False, True]
    }
    for r in probes:
        seen.remove((r["model"], r["stage"], r["name"], r["arm"], r["reverse"]))
        score(r)
    for r in code:
        name = r["name"]
        expected.remove((r["model"], name, r["arm"]))
        attempts = r["attempts"]
        if len(attempts) != 1 + int(attempts[0]["public"]["status"] != "pass"):
            raise ValueError("retry")
        for t in attempts:
            for k in ("public", "blind"):
                data = samples(name, k == "public")
                g = t[k]
                if (
                    g["total"] != len(data[1])
                    or not 0 <= g["correct"] <= g["total"]
                    or (g["correct"] == g["total"]) != (g["status"] == "pass")
                ):
                    raise ValueError(g)
                if image:
                    result = grade(t, image, examples=data)
                    if any(
                        g.get(field) != result.get(field)
                        for field in ("correct", "total", "status", "first")
                    ):
                        raise ValueError(name, k, g, result)
    for t in probes + [a for r in code for a in r["attempts"]]:
        if t["finish"] == "cycle" and t["tokens"] is None:
            continue
        if not 0 < sum(t["tokens"]) <= WINDOW:
            raise ValueError(t["tokens"])
    if expected or seen:
        raise ValueError("Missing records", expected, seen)


def wording_report(rows, image):
    expected = {(n, a, c) for n in WORDING for a in ARMS for c in (True, False)}
    for r in rows:
        expected.remove((r["name"], r["arm"], r["clear"]))
        if image:
            result = grade(r, image, examples=WORDING[r["name"]][2])
            if any(
                r["blind"].get(k) != result.get(k)
                for k in ("correct", "total", "status", "first")
            ):
                raise ValueError("Wording check", r["name"])
    if expected:
        raise ValueError(expected)
    for clear in (False, True):
        print(
            "Clarified" if clear else "Original",
            sum(r["blind"]["status"] == "pass" for r in rows if r["clear"] == clear),
            "of 4",
        )


def report(code, probes):
    answers = defaultdict(lambda: defaultdict(dict))
    cost = defaultdict(lambda: defaultdict(dict))
    for r in code:
        block = next(k for k, v in BLOCKS.items() if r["name"] in v)
        pair = (r["model"], r["name"])
        arm = r["arm"]
        for i, k in [(0, "initial"), (-1, "final")]:
            answers[block + " " + k][arm][pair] = (
                r["attempts"][i]["blind"]["status"] == "pass"
            )
        calls = r["attempts"]
        cost[block + " final"][arm][pair] = (
            None
            if any(not (t["tokens"] or t.get("retokenized")) for t in calls)
            else sum(sum(t["tokens"] or t["retokenized"]) for t in calls)
        )
    for r in probes:
        k, arm = r["stage"], r["arm"]
        for i, correct in enumerate(score(r)):
            pair = (r["model"], r["name"], i)
            answers[k][arm][pair] = answers[k][arm].get(pair, True) and correct
        cost[k][arm][r["model"], r["name"], r["reverse"]] = sum(r["tokens"])
    for block, data in answers.items():
        a, b = [data[key] for key in ARMS]
        if a.keys() != b.keys():
            raise ValueError("unpaired")
        wins = sum(b[k] and not a[k] for k in a)
        losses = sum(a[k] and not b[k] for k in a)
        print(
            block,
            sum(a.values()),
            sum(b.values()),
            "of",
            len(a),
            "gain/loss",
            wins,
            losses,
            f"{100*(wins-losses)/len(a):+.1f}pp",
            end=" ",
        )
        if block in cost:
            c, d = [cost[block][key] for key in ARMS]
            matched = [k for k in c if c[k] is not None and d[k] is not None]
            x, y = [sum(s[k] for k in matched) for s in (c, d)]
            print(
                "tokens",
                x,
                y,
                f"{100*(y/x-1):+.1f}%" if x else "-",
                len(matched),
                "of",
                len(c),
                "cost pairs",
                end="",
            )
        print()


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dir", type=Path)
    p.add_argument("--image")
    p.add_argument("--save", type=Path)
    a = p.parse_args()
    if a.dir:
        code, probes = [
            [json.loads(f.read_text()) for f in sorted((a.dir / k).glob("*.json"))]
            for k in ("code", "probes")
        ]
        wording = [
            json.loads(f.read_text())
            for f in sorted((a.dir / "clarity").glob("*.json"))
        ]
        models = {r["model"] for r in code}
        if not models:
            p.error("Empty run")
    else:
        data = json.loads((ARCHIVE / "effect.json").read_text())
        code, probes, wording = data["code"], data["probes"], data["wording"]
        models = json.loads((ARCHIVE / "models.json").read_text())
    validate(code, probes, models, a.image)
    report(code, probes)
    if wording:
        wording_report(wording, a.image)
    if a.save:
        a.save.write_text(
            json.dumps(
                dict(code=code, probes=probes, wording=wording),
                ensure_ascii=False,
                indent=2,
            )
            + "\n"
        )
