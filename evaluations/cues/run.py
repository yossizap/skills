# SPDX-License-Identifier: Apache-2.0
"""Replay or collect four-way, fixed-choice prompt comparisons."""

import argparse
import json
import os
from pathlib import Path
import random
import re
import subprocess
import tempfile
import time
import urllib.request

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ARMS = "ABCD"
ORDER = ("ABDC", "BCAD", "CDBA", "DACB")
MODEL = "gpt-5.6-sol"


def cases(reverse=False):
    lines = (HERE / "tasks.tsv").read_text().splitlines()
    keys = (HERE / "key.txt").read_text().splitlines()
    if len(lines) != 5 * len(keys) or any(
        not re.fullmatch("[A-D]{4}", k) for k in keys
    ):
        raise ValueError("Expected one four-letter key per group")
    for i, key in enumerate(keys):
        role, skill, analogy = lines[5 * i].split("\t")
        questions, answers = [], ""
        for j, line in enumerate(lines[5 * i + 1 : 5 * i + 5]):
            task, *opts = line.split("\t")
            if len(opts) != 4:
                raise ValueError("Expected four options")
            order = list(range(4))
            random.Random(100 * i + j).shuffle(order)
            if reverse:
                order.reverse()
            answers += ARMS[order.index(ARMS.index(key[j]))]
            questions.append(
                task + " " + " ".join(f"{k}) {opts[n]}" for k, n in zip(ARMS, order))
            )
        yield role, skill, analogy, questions, answers


def guidance(case, arm):
    role, skill, analogy, _, _ = case

    if arm == "A":
        return json.loads((HERE / "baseline.json").read_text())[f"{role}/{skill}"]

    agent = (ROOT / f"profiles/codex/agents/{role}.toml").read_text().split("'''")[1]
    body = next(ROOT.glob(f"plugins/*/skills/{skill}/SKILL.md")).read_text().split(
        "\n---\n", 1
    )[1]
    # Hold out the documentation rule added after the first experiment.
    if skill == "maintain-technical-docs" and arm != "A":
        rule = (HERE / "rule.txt").read_text().strip()
        body = body.replace(rule + "\n\n", "", 1)
    if arm == "B":
        agent, body = [
            re.sub(r"(?m)^> \*\*[^\n]+\n(?:>\n> \*\*[^\n]+\n)?\n", "", s)
            for s in (agent, body)
        ]
    if arm == "D":
        body = body.replace("\n\n", "\n\n" + analogy + " ", 1)
    return agent + "\n" + body


def prompt(case, arm):
    questions = case[3]
    return (
        guidance(case, arm) + "\nFor these four independent cases, use no tools. "
        "Choose the single best answer per case. Return ONLY four uppercase letters "
        "A-D in order, without spaces or explanation.\n" + "\n".join(questions)
    )


def call(text, engine):
    start = time.monotonic()
    if engine == "local":
        req = urllib.request.Request(
            "http://127.0.0.1:18473/v1/chat/completions",
            data=json.dumps(
                dict(
                    messages=[dict(role="user", content=text)],
                    temperature=0,
                    max_tokens=64,
                    cache_prompt=False,
                )
            ).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=150) as f:
            out = json.load(f)
        reply = out["choices"][0]["message"]["content"]
        usage = out["usage"]
        tokens = [
            usage["prompt_tokens"],
            usage["completion_tokens"],
            usage.get("prompt_tokens_details", {}).get("cached_tokens", 0),
        ]
        model = Path(out["model"]).name
    else:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp) / "codex"
            home.mkdir()
            auth = (
                Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "auth.json"
            )
            (home / "auth.json").symlink_to(auth.resolve(strict=True))
            subprocess.run(["git", "init", "-q"], cwd=tmp, check=True)
            out = subprocess.run(
                [
                    "codex",
                    "exec",
                    "--ignore-user-config",
                    "--ephemeral",
                    "-s",
                    "read-only",
                    "-m",
                    MODEL,
                    "-c",
                    'model_reasoning_effort="low"',
                    "--json",
                    "-",
                ],
                env=dict(os.environ, HOME=tmp, CODEX_HOME=str(home)),
                cwd=tmp,
                text=True,
                capture_output=True,
                input=text,
                timeout=150,
                check=True,
            )
        events = [json.loads(line) for line in out.stdout.splitlines()]
        items = [e["item"] for e in events if e["type"] == "item.completed"]
        if any(i["type"] not in ("reasoning", "agent_message") for i in items):
            raise ValueError("Tool use in a closed response test")
        reply = [i["text"] for i in items if i["type"] == "agent_message"][-1]
        usage = next(e["usage"] for e in events if e["type"] == "turn.completed")
        tokens = [
            usage[k] for k in ("input_tokens", "output_tokens", "cached_input_tokens")
        ]
        model = MODEL
    return dict(
        model=model,
        answer=reply.strip(),
        tokens=tokens,
        seconds=round(time.monotonic() - start, 2),
    )


def scores(path):
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    keys = {case[1]: case[-1] for case in cases()}
    if len(rows) != 4 * len(keys) or len({(r["arm"], r["skill"]) for r in rows}) != len(
        rows
    ):
        raise ValueError("Incomplete or duplicated trials")
    by_arm = {}
    for arm in ARMS:
        subset = [r for r in rows if r["arm"] == arm]
        hits = {}
        invalid = 0
        compact_hits = 0
        for row in subset:
            answer = row["answer"]
            compact = "".join(answer.split())
            if re.fullmatch("[A-D]{4}", compact):
                compact_hits += sum(x == y for x, y in zip(compact, keys[row["skill"]]))
            if not re.fullmatch("[A-D]{4}", answer):
                answer = "----"
                invalid += 1
            for i, expected in enumerate(keys[row["skill"]]):
                hits[row["skill"], i] = answer[i] == expected
        if len(hits) != 4 * len(keys):
            raise ValueError("Expected one trial per group in each arm")
        by_arm[arm] = hits
        print(
            arm,
            sum(hits.values()),
            len(hits),
            "invalid",
            invalid,
            "ignoring spaces",
            compact_hits,
            "tokens",
            list(map(sum, zip(*(r["tokens"] for r in subset)))),
            "seconds",
            round(sum(r["seconds"] for r in subset), 2),
        )
    for a, b in ("AC", "BC", "CD"):
        left, right = by_arm[a], by_arm[b]
        print(
            a,
            b,
            "gains",
            sum(right[k] > v for k, v in left.items()),
            "losses",
            sum(right[k] < v for k, v in left.items()),
        )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", type=Path)
    ap.add_argument("--collect", choices=["local", "codex"])
    args = ap.parse_args()
    if args.collect:
        with args.path.open("x") as f:
            for i, case in enumerate(cases()):
                for arm in ORDER[i % 4]:
                    result = call(prompt(case, arm), args.collect)
                    print(
                        json.dumps(dict(skill=case[1], arm=arm, **result)),
                        file=f,
                        flush=True,
                    )
    scores(args.path)
