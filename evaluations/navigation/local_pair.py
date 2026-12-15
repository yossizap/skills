# SPDX-License-Identifier: Apache-2.0
"""Run just one newly staged llama.cpp model against the frozen source tasks."""
import argparse
import json
from pathlib import Path
import re
import time
import urllib.request
from implement import CASES, STRETCH, DSP, prompt

BASE = "http://127.0.0.1:18473/v1/"
LIMIT = 1536


def request(route, body=None):
    req = urllib.request.Request(
        BASE + route,
        data=json.dumps(body).encode() if body else None,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as res:
        return json.load(res)


def plan():
    for i, (name, (skill, _, _)) in enumerate(({**CASES, **STRETCH}).items()):
        arms = ["role", "snapshot" if skill == DSP else "new"]
        for variant in arms[::-1] if i % 2 else arms:
            yield name, variant


def run(src, alias, dest, limit=LIMIT):
    if limit < 1:
        raise ValueError(limit)
    if not re.fullmatch("[a-zA-Z0-9_-]+", alias):
        raise ValueError(alias)
    dest.mkdir(exist_ok=True, parents=True)
    for name, variant in plan():
        arm = "role" if variant == "role" else "current"
        path = dest / f"{alias}-{name}-{arm}.json"
        if path.exists():
            if json.loads(path.read_text()).get("limit", LIMIT) != limit:
                raise ValueError(
                    "Use a separate directory for a different answer limit"
                )
            continue
        if [m["id"] for m in request("models")["data"]] != [alias]:
            raise ValueError("Launch the single model with -a matching the alias")
        text = prompt(src, name, variant)
        start = time.monotonic()
        data = request(
            "chat/completions",
            dict(
                model=alias,
                messages=[dict(role="user", content=text)],
                temperature=0,
                max_tokens=limit,
                seed=123,
            ),
        )
        c = data["choices"][0]
        row = dict(
            name=name,
            rep=0,
            limit=limit,
            model=alias,
            arm=arm,
            variant=variant,
            seconds=round(time.monotonic() - start, 2),
            tokens=[data["usage"][k] for k in ("prompt_tokens", "completion_tokens")],
            finish=c["finish_reason"],
            answer=c["message"]["content"] or "",
        )
        path.write_text(json.dumps(row, ensure_ascii=False) + "\n")
        print(path.name, row["tokens"], row["seconds"], row["finish"], flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("uhd", type=Path)
    p.add_argument("alias")
    p.add_argument("dest", type=Path)
    p.add_argument("--max-tokens", type=int, default=LIMIT)
    a = p.parse_args()
    run(a.uhd, a.alias, a.dest, a.max_tokens)
