# SPDX-License-Identifier: Apache-2.0
"""Retokenize retained text when a repetition stop preempts usage reporting."""
import json
import argparse
from pathlib import Path
import urllib.request
from effect import check, HOST, code_prompt, hint


def post(path, **body):
    req = urllib.request.Request(
        HOST + "/" + path,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as f:
        return json.load(f)


def measure(source, model, out):
    check(model)
    for f in sorted(out.glob(model + "-*.json")):
        row = json.loads(f.read_text())
        messages = [
            dict(role="user", content=code_prompt(source, row["name"], row["arm"]))
        ]
        for r in row["attempts"]:
            prompt = post("apply-template", messages=messages)["prompt"]
            n = len(
                post("tokenize", content=prompt, add_special=True, parse_special=True)[
                    "tokens"
                ]
            )
            m = len(
                post(
                    "tokenize",
                    content=r["answer"],
                    add_special=False,
                    parse_special=False,
                )["tokens"]
            )
            print(f.name, r["tokens"], n, m, flush=True)
            if r["tokens"] is None:
                r["retokenized"] = [n, m]
            messages.extend(
                [
                    dict(role="assistant", content=r["answer"]),
                    dict(role="user", content=hint(row["name"], r["public"])),
                ]
            )
        f.write_text(json.dumps(row) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("model")
    p.add_argument("out", type=Path)
    a = p.parse_args()
    measure(a.source, a.model, a.out)
