# SPDX-License-Identifier: Apache-2.0
"""Follow-up on local answer formatting, one decision and only the openings per request."""

import argparse
import json
from pathlib import Path
import re
import time
import urllib.request

from run import ORDER, cases, guidance


def opening(case, arm):
    # Keep the role's opening and English application, and the skill's opening.
    role, skill, _, _, _ = case
    context = guidance(case, arm)
    # Locate the last skill lead before its markdown heading, regardless of quotes.
    before = context.split("\n# ", 1)[0].strip()
    parts = [p.strip() for p in before.split("\n\n") if p.strip()]
    if parts[0].startswith("You can serve"):
        parts.pop(0)
    count = 1 if arm == "B" else 2
    assert len(parts) > 2 * count
    selected = parts[:count] + parts[-count:]
    if arm != "B":
        assert selected[0].startswith("> **") and selected[-2].startswith("> **")
    return f"{role} / {skill}\n" + "\n\n".join(selected)


def collect(dest, reverse):
    with dest.open("x") as f:
        for i, case in enumerate(cases(reverse)):
            for arm in ORDER[i % 4]:
                prefix = opening(case, arm)
                for j, question in enumerate(case[3]):
                    text = (
                        prefix
                        + "\n\n"
                        + question
                        + "\nReturn only the best option letter A, B, C or D."
                    )
                    data = dict(
                        messages=[dict(role="user", content=text)],
                        temperature=0,
                        cache_prompt=True,
                        max_tokens=8,
                    )
                    req = urllib.request.Request(
                        "http://127.0.0.1:18474/v1/chat/completions",
                        data=json.dumps(data).encode(),
                        headers={"Content-Type": "application/json"},
                    )
                    start = time.monotonic()
                    with urllib.request.urlopen(req, timeout=60) as response:
                        out = json.load(response)
                    answer = out["choices"][0]["message"]["content"].strip()
                    usage = out["usage"]
                    row = dict(
                        skill=case[1],
                        reverse=reverse,
                        arm=arm,
                        index=j,
                        model=Path(out["model"]).name,
                        answer=answer,
                        seconds=round(time.monotonic() - start, 2),
                        tokens=[
                            usage["prompt_tokens"],
                            usage["completion_tokens"],
                            usage.get("prompt_tokens_details", {}).get(
                                "cached_tokens", 0
                            ),
                        ],
                    )
                    print(json.dumps(row), file=f, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--collect", action="store_true")
    parser.add_argument(
        "--reverse",
        action="store_true",
        help="Reverse shuffled options during collection",
    )
    args = parser.parse_args()
    if args.collect:
        collect(args.path, args.reverse)
    rows = [json.loads(line) for line in args.path.read_text().splitlines()]
    (reverse,) = {r.get("reverse", False) for r in rows}
    targets = {
        (c[1], i): letter for c in cases(reverse) for i, letter in enumerate(c[-1])
    }
    outcomes = {}
    for arm in "ABCD":
        subset = [r for r in rows if r["arm"] == arm]
        observed = {(r["skill"], r["index"]): r["answer"] for r in subset}
        if len(subset) != len(targets) or observed.keys() != targets.keys():
            raise ValueError("Missing or duplicate trials")
        matches = {k: observed[k] == v for k, v in targets.items()}
        outcomes[arm] = matches
        print(
            arm,
            sum(matches.values()),
            len(matches),
            "invalid",
            sum(not re.fullmatch("[A-D]", v) for v in observed.values()),
            list(map(sum, zip(*(r["tokens"] for r in subset)))),
            round(sum(r["seconds"] for r in subset), 2),
        )
    if len(rows) != 4 * len(targets):
        raise ValueError("Unexpected trials")
    for a, b in ("AC", "BC", "CD"):
        print(
            a,
            b,
            "gains",
            sum(outcomes[b][k] > v for k, v in outcomes[a].items()),
            "losses",
            sum(outcomes[b][k] < v for k, v in outcomes[a].items()),
        )
