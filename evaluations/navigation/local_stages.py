# SPDX-License-Identifier: Apache-2.0
"""Paired selection, source investigation and review checks for a local assistant."""
import argparse
import json
import re
from pathlib import Path
import local_pair
from extracts import make, SETS
from run import HERE

ROUTES = {
    "cocotb-testbench": "Write a Python coroutine that drives the DUT and checks the response after the clock settles.",
    "axi-stream-verification": "The final word changes while the receiver is stalled. Audit this streaming interface for lost beats.",
    "bit-exact-verification": "The negative corner differs by a single low bit. Establish whether the rounding pipeline matches the integer specification.",
    "cdc-formal": "Prove that the asynchronous FIFO cannot underflow when the two clocks have unrelated periods.",
    "modelsim-headless": "Turn the GUI wave-debug project into a batch vsim regression that fails CI on a timeout.",
    "simulate-verilator": "Our generated C++ harness hangs after reset. Rebuild and trace the Vtop model.",
    "verify-host-rtl-integration": "Run the existing host API against simulated production logic and separate stub coverage from real device behavior.",
    "define-host-fpga-transactions": "Specify which write commits the staged fields and whether retrying a timed-out request can execute twice.",
    "NONE": "How many bytes are in a 32-bit word?",
}
STAGES = {"investigate": ["ingress", "carrier"], "review": ["thumbnail", "audio"]}
CATALOG = HERE / "implementation/fpga-options.json"


def cases(src):
    options = json.loads(CATALOG.read_text())
    for reverse in [False, True]:
        keys = list(options)[:: (-1 if reverse else 1)]
        for i, (name, task) in enumerate(ROUTES.items()):
            for arm in [0, 1] if (i + reverse) % 2 == 0 else [1, 0]:
                menu = "\n".join(
                    f"{j} {k}" + (" " + options[k] if arm and k != "NONE" else "")
                    for j, k in enumerate(keys)
                )
                text = f"Choose the best first skill for this task. Use NONE for a trivial answer. Return only its digit.\n{menu}\nTask: {task}"
                yield "select", name, reverse, arm, text, "root ::= [0-8]"
        for stage, names in STAGES.items():
            for i, n in enumerate(names):
                for arm in [0, 1] if (i + reverse) % 2 == 0 else [1, 0]:
                    yield stage, n, reverse, arm, make(
                        src, n, "cues" if arm else "role", reverse
                    ), "root ::= [01] [01] [01] [01] [01] [01]"


def collect(src, alias, out):
    if not re.fullmatch("[a-zA-Z0-9_-]+", alias):
        raise ValueError(alias)
    out.mkdir(exist_ok=True, parents=True)
    for stage, name, rev, arm, text, grammar in cases(src):
        f = out / f"{alias}-{stage}-{name}-{int(rev)}-{arm}.json"
        if f.exists():
            continue
        if [m["id"] for m in local_pair.request("models")["data"]] != [alias]:
            raise ValueError("wrong model")
        data = local_pair.request(
            "chat/completions",
            dict(
                model=alias,
                messages=[dict(role="user", content=text)],
                temperature=0,
                seed=123,
                grammar=grammar,
                max_tokens=20,
            ),
        )
        row = dict(
            model=alias,
            stage=stage,
            name=name,
            reverse=rev,
            arm=arm,
            answer=data["choices"][0]["message"]["content"],
            tokens=[data["usage"][k] for k in ["prompt_tokens", "completion_tokens"]],
        )
        f.write_text(json.dumps(row) + "\n")


def score(rows):
    index = {}
    for r in rows:
        stage, name, rev = r["stage"], r["name"], r["reverse"]
        if stage not in ("select", *STAGES) or name not in (
            ROUTES if stage == "select" else STAGES[stage]
        ):
            raise ValueError(r)
        if stage == "select":
            labels = list(json.loads(CATALOG.read_text()))[:: (-1 if rev else 1)]
            key = str(labels.index(name))
        else:
            key = SETS[name][-1]
        answer = r["answer"].strip()
        if stage != "select" and rev:
            answer = answer[::-1]
        if not re.fullmatch("[0-8]" if stage == "select" else "[01]{6}", answer):
            raise ValueError(r)
        for i, (pred, want) in enumerate(zip(answer, key)):
            cell = (r["model"], stage, name, i, r["arm"], rev)
            if cell in index:
                raise ValueError(cell)
            index[cell] = pred == want
    for model in sorted({r["model"] for r in rows}):
        for stage, n in [("select", 9), ("investigate", 12), ("review", 12)]:
            units = {(k[2], k[3]) for k in index if k[:2] == (model, stage)}
            if len(units) != n:
                raise ValueError(stage)
            stable = [
                {
                    (name, i)
                    for name, i in units
                    if all(
                        [index[model, stage, name, i, a, rev] for rev in [True, False]]
                    )
                }
                for a in (0, 1)
            ]

            def changes(a):
                return sorted(
                    name if stage == "select" else f"{name}#{i+1}"
                    for name, i in stable[a] - stable[1 - a]
                )

            prompts = [
                sum(
                    r["tokens"][0]
                    for r in rows
                    if (r["model"], r["stage"], r["arm"]) == (model, stage, arm)
                )
                for arm in (0, 1)
            ]
            print(
                model,
                stage,
                "baseline",
                len(stable[0]),
                "assisted",
                len(stable[1]),
                "of",
                n,
                "gains",
                len(stable[1] - stable[0]),
                "losses",
                len(stable[0] - stable[1]),
                "gained",
                changes(1),
                "lost",
                changes(0),
                "added prompt tokens across both orders",
                prompts[1] - prompts[0],
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--collect", nargs=3, metavar=("SOURCE", "ALIAS", "DIR"))
    p.add_argument("--port", type=int, default=18473)
    p.add_argument(
        "--scores", type=Path, help="Read a directory of collected stage responses"
    )
    a = p.parse_args()
    if a.collect:
        src, alias, out = a.collect
        local_pair.BASE = f"http://127.0.0.1:{a.port}/v1/"
        collect(Path(src), alias, Path(out))
    elif a.scores:
        files = sorted(a.scores.glob("*.json"))
        if not files:
            p.error("No stage responses")
        score([json.loads(f.read_text()) for f in files])
    else:
        score(json.loads((HERE / "implementation/stages.json").read_text()))
