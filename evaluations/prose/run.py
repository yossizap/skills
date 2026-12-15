"""Score offline prose rules and optionally compare paired Codex edits."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import random
import runpy
import subprocess
import tempfile
import time

HERE = Path(__file__).resolve().parent
LINT = runpy.run_path(
    str(HERE.parents[1] / "skills/maintain-technical-docs/scripts/check_prose.py")
)
PROMPT = """Edit each independent engineering passage for concise, natural technical writing.
Fix errors and remove filler. Leave already good text unchanged. Preserve facts, units,
scope, identifiers, formatting and intent. Do not invent evidence. For a commit, write
only the subject. For a docstring, return its text without surrounding quotes.
Optional editorial suggestions can be wrong. Use no tools. Return only a JSON object
mapping each supplied ID to the final text, with no commentary or fences.
"""


def cases():
    rows = {}
    lines = (HERE / "cases.tsv").read_text().splitlines() + (
        HERE / "holdout.tsv"
    ).read_text().splitlines()
    for i, line in enumerate(lines, 1):
        kind, target, protected, text = line.split("\t")
        tokens = [] if protected == "-" else protected.split("|")
        if (
            target not in ("edit", "keep")
            or kind not in ("markdown", "commit", "docstring")
            or not all(t in text and t for t in tokens)
        ):
            raise ValueError(f"Invalid fixture {i}")
        rows[str(i)] = dict(kind=kind, target=target, protected=tokens, text=text)
    if len({r["text"] for r in rows.values()}) != 60:
        raise ValueError("Expected 60 distinct cases")
    return rows


def hints(rows):
    exe = LINT["binary"]()
    if not exe:
        raise RuntimeError("Set VALE_BIN to an installed Vale executable")
    result = {i: [] for i in rows}
    with tempfile.TemporaryDirectory() as tmp:
        for kind, ext in [
            ("markdown", ".md"),
            ("commit", ".txt"),
            ("docstring", ".py"),
        ]:
            paths = []
            for i, r in rows.items():
                if r["kind"] != kind:
                    continue
                path = Path(tmp) / (i + ext)
                text = r["text"]
                path.write_text(
                    "def example():\n    " + repr(text) + "\n"
                    if kind == "docstring"
                    else text + "\n"
                )
                paths.append(path)
            for a in LINT["check"](paths, exe, kind):
                result[Path(a["path"]).stem].append(a["message"])
    return result


def edit(batch, model):
    with tempfile.TemporaryDirectory() as tmp:
        start = time.monotonic()
        p = subprocess.run(
            [
                "codex",
                "exec",
                "--skip-git-repo-check",
                "--ephemeral",
                "-s",
                "read-only",
                "-m",
                model,
                "-c",
                'model_reasoning_effort="low"',
                "--json",
                "-",
            ],
            cwd=tmp,
            input=PROMPT + json.dumps(batch, ensure_ascii=False),
            capture_output=True,
            text=True,
            timeout=150,
            check=True,
        )
        seconds = round(time.monotonic() - start, 2)
    events = [json.loads(l) for l in p.stdout.splitlines()]
    items = [e["item"] for e in events if e["type"] == "item.completed"]
    if any(i["type"] not in ("agent_message", "reasoning") for i in items):
        raise ValueError("Unexpected tool use")
    result = json.loads([i["text"] for i in items if i["type"] == "agent_message"][-1])
    if set(result) != set(batch) or not all(
        isinstance(v, str) and v.strip() for v in result.values()
    ):
        raise ValueError("Invalid response")
    return dict(
        edits=result,
        seconds=seconds,
        usage=next(e["usage"] for e in events if e["type"] == "turn.completed"),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out", type=Path, help="Run twelve live model calls in six pairs"
    )
    args = parser.parse_args()
    rows = cases()
    alerts = hints(rows)
    print(Counter((r["target"], bool(alerts[i])) for i, r in rows.items()), flush=True)
    if not args.out:
        return
    args.out.mkdir(parents=True, exist_ok=False)
    (args.out / "alerts.json").write_text(json.dumps(alerts, indent=2))
    ids = list(rows)
    random.Random(193).shuffle(ids)

    def pair(n):
        for arm in "AB" if n % 2 == 0 else "BA":
            batch = {
                i: dict(kind=rows[i]["kind"], text=rows[i]["text"])
                for i in ids[n * 10 : n * 10 + 10]
            }
            if arm == "B":
                for i, item in batch.items():
                    if alerts[i]:
                        item["suggestions"] = alerts[i]
            result = edit(batch, "gpt-5.6-sol")
            (args.out / f"{n}{arm}.json").write_text(
                json.dumps(result, indent=2, ensure_ascii=False)
            )
            print(n, arm, result["seconds"], flush=True)

    with ThreadPoolExecutor(2) as pool:
        list(pool.map(pair, range(6)))


if __name__ == "__main__":
    main()
