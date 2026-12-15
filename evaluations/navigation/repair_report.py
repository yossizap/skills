# SPDX-License-Identifier: Apache-2.0
"""Replay the repository and repair experiment without starting a model."""
import argparse
import json
from pathlib import Path
from repair import ARCHIVE, LIMIT, WINDOW, TASKS, held, examples
from grade_code import grade


def validate_attempt(r, name, image):
    for stage, values in (("public", examples(name)), ("blind", held(name))):
        result = r[stage]
        correct, total = result["correct"], result["total"]
        if not (0 <= correct <= total == len(values[1])) or (correct == total) != (
            result["status"] == "pass"
        ):
            raise ValueError("Invalid grade")
        if image:
            actual = grade(r, image, examples=values)
            for k in ("status", "correct", "total", "first"):
                if result.get(k) != actual.get(k):
                    raise ValueError(name, stage, k, result.get(k), actual.get(k))


def validate(rows, models, image=None):
    keys = {(m, n, a) for m in models for n in TASKS for a in ("role", "current")}
    for row in rows:
        name = row["name"]
        keys.remove((row["model"], name, row["arm"]))
        if ("none", "fifo", "dsp")[int(row["read"]["answer"])] != row["folder"]:
            raise ValueError("Source selection mismatch")
        attempts = row["attempts"]
        if len(attempts) != 1 + int(attempts[0]["public"]["status"] != "pass"):
            raise ValueError("Repair policy mismatch")
        for r in [row["read"], *attempts]:
            limit = 8 if r is row["read"] else LIMIT
            x, y = r["tokens"]
            if not (0 < x <= WINDOW - limit and 0 < y <= limit):
                raise ValueError("Token budget mismatch")
        for r in attempts:
            validate_attempt(r, name, image)
    if keys:
        raise ValueError("Missing trials", sorted(keys))


def chat_report(rows, chat, image=None):
    failed = {
        (r["model"], r["name"], r["arm"]): r
        for r in rows
        if r["model"] == "qwen9" and len(r["attempts"]) == 2
    }
    for r in chat:
        key = (r["model"], r["name"], r["arm"])
        prior = failed.pop(key)
        answer = r["attempt"]
        validate_attempt(answer, r["name"], image)
        print(
            "chat",
            *key,
            "repeated",
            answer["answer"] == prior["attempts"][0]["answer"],
            "blind",
            answer["blind"]["status"],
            answer["blind"]["correct"],
        )
    if failed:
        raise ValueError("Missing chat retries", sorted(failed))


def report(rows):
    print(
        "model task arm source public-first blind-first blind-final correct/total input output"
    )
    for row in rows:
        attempts = row["attempts"]
        calls = [row["read"], *attempts]
        final = attempts[-1]["blind"]
        print(
            row["model"],
            row["name"],
            row["arm"],
            row["folder"],
            attempts[0]["public"]["status"],
            attempts[0]["blind"]["status"],
            final["status"],
            f"{final['correct']}/{final['total']}",
            *[sum(c["tokens"][i] for c in calls) for i in (0, 1)],
        )
    for difficulty, names in (
        ("control", ("beat", "extend")),
        ("hard", ("fork", "decimate")),
    ):
        for arm in ("role", "current"):
            pairs = [
                r["attempts"] for r in rows if r["name"] in names and r["arm"] == arm
            ]
            print(
                difficulty,
                arm,
                "first/final passes",
                *[
                    sum(p[i]["blind"]["status"] == "pass" for p in pairs)
                    for i in (0, -1)
                ],
                "of",
                len(pairs),
                "repairs",
                sum(len(p) == 2 for p in pairs),
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trials", type=Path)
    p.add_argument("--image", help="Re-execute submissions in the local grading image")
    p.add_argument("--save", type=Path)
    a = p.parse_args()
    if a.trials:
        rows = [json.loads(f.read_text()) for f in sorted(a.trials.glob("*.json"))]
        if not rows:
            p.error("No trials")
        models = {r["model"] for r in rows}
    else:
        rows = json.loads((ARCHIVE / "repair.json").read_text())
        models = json.loads((ARCHIVE / "models.json").read_text())
    validate(rows, models, a.image)
    report(rows)
    if not a.trials:
        chat_report(
            rows, json.loads((ARCHIVE / "chat-repair.json").read_text()), a.image
        )
    if a.save:
        a.save.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
