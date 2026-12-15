# SPDX-License-Identifier: Apache-2.0
"""Repeat only Qwen 9B's failed public checks with separate chat turns."""
import argparse
import json
from pathlib import Path
import local_pair
from repair import (
    ARCHIVE,
    CONTRACT,
    ask,
    examples,
    feedback,
    grade,
    held,
    initial,
    setup,
    source,
)


def run(root, rows, dest, image):
    dest.mkdir(parents=True, exist_ok=True)
    for row in rows:
        model, name, arm = row["model"], row["name"], row["arm"]
        if model != "qwen9" or len(row["attempts"]) != 2:
            continue
        path = dest / f"{model}-{name}-{arm}.json"
        if path.exists():
            continue
        if [m["id"] for m in local_pair.request("models")["data"]] != [model]:
            raise ValueError("Expected qwen9")
        first = row["attempts"][0]
        prompt = initial(setup(name, arm), source(root, row["folder"]))
        msg = feedback(name, first["public"]) + "\nFix the submission. " + CONTRACT
        messages = [
            dict(role="user", content=prompt),
            dict(role="assistant", content=first["answer"]),
            dict(role="user", content=msg),
        ]
        result = ask(model, messages)
        result["public"] = grade(result, image, examples=examples(name))
        result["blind"] = grade(result, image, examples=held(name))
        print(
            name,
            arm,
            result["tokens"],
            result["public"]["status"],
            result["blind"]["correct"],
            flush=True,
        )
        path.write_text(
            json.dumps(
                dict(name=name, arm=arm, model=model, attempt=result),
                ensure_ascii=False,
            )
            + "\n"
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("uhd", type=Path)
    p.add_argument("dest", type=Path)
    p.add_argument("--image", required=True)
    p.add_argument("--archive", type=Path, default=ARCHIVE / "repair.json")
    p.add_argument("--port", type=int, default=18473)
    a = p.parse_args()
    local_pair.BASE = f"http://127.0.0.1:{a.port}/v1/"
    run(a.uhd, json.loads(a.archive.read_text()), a.dest, a.image)
