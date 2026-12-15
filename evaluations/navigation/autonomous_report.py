# SPDX-License-Identifier: Apache-2.0
"""Replay paired tool use and grade the retained submissions independently."""
import argparse
from pathlib import Path
import json
import re
from autonomous import TASKS, MODELS, FACTS, public_pass, evaluate
from repair import ARCHIVE

# Record direct evidence returned by tools. A path match alone does not count.
PATTERNS = {
    "ingress": r"fifo_has_space\s*=\s*space\s*>=",
    "fork": r"i_tready\s*=\s*~i_tvalid_temp",
    "decimate": r"sampler\s*<=\s*integrator",
    "binary": r"\bmovsx\w*\s+[^\n]*dil",
    "thumbnail": r"x_factor\s*>\s*4\)",
    "packets": r"return sum\(v and r for v,r,last in x\)",
}


def trace(row, log):
    calls = []
    if row["model"] == "qwen9":
        pending = None
        for line in log.read_text().splitlines():
            obj = json.loads(line)
            if isinstance(obj, dict):
                pending = obj["answer"].split(maxsplit=1)[0]
            elif isinstance(obj, str):
                calls.append((pending, obj))
    else:
        for line in log.read_text().splitlines():
            if not line.startswith('{"type":'):
                continue
            event = json.loads(line)
            if event["type"] != "item.completed":
                continue
            item = event["item"]
            if item["type"] == "command_execution":
                calls.append((item["command"], item["aggregated_output"]))
            if item["type"] == "file_change":
                calls.append(("edit", ""))
    assert len(calls) == len(row["tools"])
    summary = []
    for tool, (cmd, output) in zip(row["tools"], calls):
        local = row["model"] == "qwen9"
        tested = (
            cmd == "test"
            if local
            else bool(
                re.search(
                    r"\bpython(?:3(?:\.\d+)?)?\s+(?:-[a-zA-Z]+\s+)*(?:\./)?check\.py\b",
                    cmd,
                )
            )
        )
        passed = tool.get("public_pass", False) if local else public_pass(cmd, output)
        evidence = bool(re.search(PATTERNS[row["name"]], output))
        summary.append(
            dict(action=tool["action"], tested=tested, passed=passed, evidence=evidence)
        )
    if row["name"] in FACTS:
        row["answer"] = re.sub(r"/(?:private/)?tmp/tmp[\w-]+/", "", row["answer"])
    row["tools"] = summary
    return row


def load(d):
    rows = []
    for f in sorted(d.glob("*.json")):
        row = json.loads(f.read_text())
        rows.append(trace(row, f.with_suffix(".log")))
    return rows


def validate(rows, models, image=None, tasks=TASKS):
    expected = {(m, n, a) for m in models for n in tasks for a in ("role", "current")}
    for row in rows:
        m, n, a = (row[k] for k in ("model", "name", "arm"))
        expected.remove((m, n, a))
        g = row["grade"]
        if n in FACTS or image:
            actual = evaluate(n, row["answer"], image)
            for field in ("correct", "total", "status", "first"):
                if actual.get(field) != g.get(field):
                    raise ValueError(m, n, a, field)
        if not 0 <= g["correct"] <= g["total"] or (g["status"] == "pass") != (
            g["correct"] == g["total"]
        ):
            raise ValueError(g)
        if any(t["passed"] and not t["tested"] for t in row["tools"]):
            raise ValueError("Invalid test evidence")
    if expected:
        raise ValueError(expected)


def report(rows, tasks=TASKS):
    for m in sorted({r["model"] for r in rows}):
        print(m)
        for n in tasks:
            a, b = [
                next(
                    r for r in rows if (r["model"], r["name"], r["arm"]) == (m, n, arm)
                )
                for arm in ("role", "current")
            ]
            print(
                n,
                *[f"{r['grade']['correct']}/{r['grade']['total']}" for r in (a, b)],
                "tools",
                len(a["tools"]),
                len(b["tools"]),
            )
        costs = []
        residual = []
        for arm in ("role", "current"):
            pairs = [r for r in rows if r["model"] == m and r["arm"] == arm]
            u = [r["usage"] for r in pairs]
            total = sum(x["input_tokens"] + x["output_tokens"] for x in u)
            cached = sum(x.get("cached_input_tokens", 0) for x in u)
            costs.append(total)
            residual.append(total - cached)
            print(
                arm,
                "passes",
                sum(r["grade"]["status"] == "pass" for r in pairs),
                "evidence",
                sum(any(t["evidence"] for t in r["tools"]) for r in pairs),
                "public passes",
                sum(any(t["passed"] for t in r["tools"]) for r in pairs),
                "wall seconds",
                (
                    round(sum(r["seconds"] for r in pairs), 1)
                    if all(r["seconds"] is not None for r in pairs)
                    else "n/a"
                ),
                "tokens",
                total,
                "cached inputs",
                cached,
            )
        print("token change", f"{100*(costs[1]/costs[0]-1):+.1f}%")
        if m != "qwen9":
            print(
                "uncached input + output change",
                f"{100*(residual[1]/residual[0]-1):+.1f}%",
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trials", type=Path, nargs="+")
    p.add_argument("--framed", action="store_true")
    p.add_argument("--image")
    p.add_argument("--save", type=Path)
    a = p.parse_args()
    rows = (
        [r for d in a.trials for r in load(d)]
        if a.trials
        else json.loads(
            (
                ARCHIVE / ("autonomous-framed.json" if a.framed else "autonomous.json")
            ).read_text()
        )
    )
    tasks = [n for n in TASKS if n not in FACTS] if a.framed else TASKS
    validate(rows, ["qwen9"] if a.framed else MODELS, a.image, tasks)
    report(rows, tasks)
    if a.save:
        a.save.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
