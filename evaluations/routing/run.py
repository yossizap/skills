"""Paired first-skill selection trial. No repository access or task execution needed."""

import argparse
import collections
import concurrent.futures
import json
import os
from pathlib import Path
import random
import re
import subprocess
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ROUTE = ROOT / "profiles/shared/routing.md"
GUIDANCE = {
    "current": ROUTE,
    "first": HERE / "results/first.md",
    "revision": HERE / "results/revision.md",
}
MODEL = "gpt-5.6-sol"
PROMPT = """Do not use tools or perform the tasks. Using only your initially visible skills,
choose the best first skill for each independent request. Return NONE if no skill
is warranted. Output one numbered bare skill name per line without explanations.
"""
# Equivalent native office providers are acceptable for format-level tasks.
ALIASES = {"documents": "docx", "presentations": "pptx", "spreadsheets": "xlsx"}


def cases(challenge=False):
    names = {
        s["name"]
        for s in json.loads((ROOT / "skills-manifest.json").read_text())["skills"]
    }
    rows = []
    files = ["challenge.tsv"] if challenge else ["a.tsv", "b.tsv"]
    for filename in files:
        path = HERE / filename
        for i, line in enumerate(path.read_text().splitlines(), 1):
            area, labels, prompt = line.split("\t")
            if not prompt.strip() or set(labels.split("|")) - names - {"NONE"}:
                raise ValueError(f"Invalid entry {path.name}:{i}")
            rows.append((f"{path.stem}{i:02}", area, labels, prompt))
    counts = collections.Counter(r[1] for r in rows)
    size = 6 if challenge else 20
    if (
        len(counts) != 8
        or set(counts.values()) != {size}
        or len({r[3].casefold() for r in rows}) != 8 * size
    ):
        raise ValueError(
            f"Expected {8*size} distinct cases across eight equal groups: {counts}"
        )
    return rows


def engineering_cases():
    names = {x["name"] for x in json.loads((ROOT / "skills-manifest.json").read_text())["skills"]}
    rows = []
    for line in (HERE / "engineering-changes.tsv").read_text().splitlines():
        label, prompt = line.split("\t")
        if label not in names | {"NONE"} or not prompt.strip():
            raise ValueError(f"Invalid engineering route: {line}")
        rows.append((f"eng{len(rows)+1:02}", "engineering-changes", label, prompt))
    if len({row[3] for row in rows}) != len(rows):
        raise ValueError("Duplicate engineering prompt")
    return rows


def repeated_ids(rows):
    primary = {r[3].casefold() for r in cases()}
    return {r[0] for r in rows if r[0].startswith("c") and r[3].casefold() in primary}


def parse(text, size):
    answers = {}
    for line in text.strip().splitlines():
        m = re.fullmatch(r"\s*(\d+)[.)]?\s+`?([\w.:-]+)`?\s*", line)
        if not m or int(m[1]) in answers:
            raise ValueError(f"Unexpected answer {line!r}")
        name = m[2].split(":")[-1].lower()
        answers[int(m[1])] = ALIASES.get(name, name if name != "none" else "NONE")
    if sorted(answers) != list(range(1, size + 1)):
        raise ValueError("Missing or extra answer")
    return [answers[i + 1] for i in range(size)]


def trial(rows, routed, folder, model, guidance=ROUTE):
    prompt = PROMPT + "".join(f"{i}. {r[3]}\n" for i, r in enumerate(rows, 1))
    with tempfile.TemporaryDirectory(prefix="selection-") as tmp:
        subprocess.run(["git", "init", "-q"], cwd=tmp, check=True)
        if routed:
            (Path(tmp) / "AGENTS.md").write_text(guidance.read_text())
        cmd = [
            "codex",
            "exec",
            "-s",
            "read-only",
            "--ephemeral",
            "-m",
            model,
            "-c",
            'model_reasoning_effort="low"',
            "--json",
            "-",
        ]
        start = time.monotonic()
        p = subprocess.run(
            cmd, input=prompt, text=True, capture_output=True, cwd=tmp, timeout=120
        )
        elapsed = round(time.monotonic() - start, 2)
    folder.with_suffix(".jsonl").write_text(p.stdout)
    if p.returncode:
        raise RuntimeError(p.stderr[-500:] or p.stdout[-500:])
    events = [json.loads(l) for l in p.stdout.splitlines()]
    items = [e["item"] for e in events if e["type"] == "item.completed"]
    if any(i["type"] not in ("agent_message", "reasoning") for i in items):
        raise ValueError("Tool use invalidates a selection trial")
    answers = parse(
        [i["text"] for i in items if i["type"] == "agent_message"][-1], len(rows)
    )
    usage = next(e["usage"] for e in events if e["type"] == "turn.completed")
    return dict(
        seconds=elapsed, usage=usage, answers=dict(zip([r[0] for r in rows], answers))
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        type=Path,
        help="New results directory. Omit for offline fixture checks.",
    )
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--seed", type=int, default=173)
    parser.add_argument("--challenge", action="store_true")
    parser.add_argument(
        "--guidance", choices=GUIDANCE, default="current",
        help="Guidance for B: current shared route or archived first/revision text.",
    )
    args = parser.parse_args()
    guidance = GUIDANCE[args.guidance]
    rows = cases(args.challenge)
    random.Random(args.seed).shuffle(rows)
    print("Validated", len(rows), "cases", flush=True)
    if not args.out:
        return
    home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    for path in home.glob("AGENTS*.md"):
        if (
            "engineering-skills:routing" in path.read_text()
            or guidance.read_text().strip() in path.read_text()
        ):
            parser.error(
                "Use a baseline Codex home without the installed routing block."
            )
    args.out.mkdir(parents=True, exist_ok=False)

    def pair(n):
        batch = rows[n * 16 : n * 16 + 16]
        result = {}
        for variant in ["A", "B"] if n % 2 == 0 else ["B", "A"]:
            result[variant] = trial(
                batch, variant == "B", args.out / f"{n}-{variant}", args.model,
                guidance,
            )
            print(n, variant, result[variant]["seconds"], flush=True)
        (args.out / f"{n}.json").write_text(json.dumps(result, indent=2))
        return result

    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        pairs = list(pool.map(pair, range(len(rows) // 16)))
    predictions = {
        k: {i: v for p in pairs for i, v in p[k]["answers"].items()} for k in "AB"
    }
    report = ["id\tarea\texpected\tbaseline\trouted"]
    for i, area, labels, _ in sorted(rows):
        report.append(
            "\t".join([i, area, labels, predictions["A"][i], predictions["B"][i]])
        )
    (args.out / "scores.tsv").write_text("\n".join(report) + "\n")
    repeated = repeated_ids(rows)
    print(
        "Scored",
        len(rows) - len(repeated),
        "excluding repeated cases",
        sorted(repeated),
    )
    for k in "AB":
        print(
            k,
            sum(
                predictions[k][i] in labels.split("|")
                for i, _, labels, _ in rows
                if i not in repeated
            ),
            "input",
            sum(p[k]["usage"]["input_tokens"] for p in pairs),
        )
    (args.out / "run.json").write_text(
        json.dumps(
            dict(
                model=args.model,
                seed=args.seed,
                challenge=args.challenge,
                guidance_source=args.guidance,
                codex=subprocess.check_output(
                    ["codex", "--version"], text=True
                ).strip(),
                guidance=guidance.read_text(),
            ),
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
