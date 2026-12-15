# SPDX-License-Identifier: Apache-2.0
"""Replay saved grades or run candidate functions in disposable containers."""
import argparse
import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path

from implement import CASES, HERE, STRETCH, FOLLOWUP
from vectors import vectors

WORKER = """
import json,sys,contextlib,io
code,rows=json.load(sys.stdin)
namespace={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(code,'submission','exec'),namespace)
    result=namespace['solve'](rows)
json.dump(result,sys.stdout,allow_nan=False)
"""


def candidate(text):
    # Accept one fenced block, retaining the unmodified answer in the record.
    blocks = re.findall(r"```(?:python|py)?[ \t]*\n(.*?)```", text, re.S | re.I)
    return blocks[0] if len(blocks) == 1 else text


def matches(x, y):
    if isinstance(y, list):
        return (
            isinstance(x, list)
            and len(x) == len(y)
            and all(matches(a, b) for a, b in zip(x, y))
        )
    return type(x) is int and x == y


def grade(row, image, *, examples=None):
    inputs, expected = vectors(row["name"]) if examples is None else examples
    score = dict(total=len(expected), correct=0, status="failed")
    cmd = [
        "docker",
        "run",
        "--rm",
        "--pull=never",
        "--network=none",
        "--read-only",
        "--user=65534:65534",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges",
        "--pids-limit=16",
        "--memory=128m",
        "--cpus=1",
        "--ulimit",
        "cpu=3:4",
        "-i",
        "--entrypoint",
        "python3",
        image,
        "-I",
        "-B",
        "-c",
        WORKER,
    ]
    try:
        result = subprocess.run(
            cmd,
            input=json.dumps([candidate(row["answer"]), inputs]),
            text=True,
            capture_output=True,
            timeout=15,
        )
    except subprocess.TimeoutExpired:
        return dict(score, status="timeout")
    if result.returncode in [125, 126, 127]:
        raise RuntimeError(result.stderr)
    if result.returncode:
        last = result.stderr.strip().splitlines()
        reason = last[-1].split(":")[0] if last else "exit"
        if examples is not None:
            score["diagnostic"] = result.stderr.strip()[-350:]
        return dict(
            score, status=reason if re.fullmatch("[A-Za-z]+Error", reason) else "exit"
        )
    try:
        got = json.loads(result.stdout)
    except (ValueError, RecursionError):
        return dict(score, status="invalid")
    if not isinstance(got, list) or len(got) != len(expected):
        return dict(score, status="length")
    wrong = [i for i, (x, y) in enumerate(zip(got, expected)) if not matches(x, y)]
    if examples is not None and wrong:
        score["observed"] = repr(got[wrong[0]])[:150]
    return dict(
        score,
        status="wrong" if wrong else "pass",
        correct=len(expected) - len(wrong),
        first=wrong[0] if wrong else None,
    )


def report(records):
    names = [
        n for n in {**CASES, **STRETCH, **FOLLOWUP} if any(r["name"] == n for r in records)
    ]
    print(
        "model arm",
        *names,
        "main_hard_rows syntax_errors output_limit seconds input output",
    )
    grouped = defaultdict(list)
    seen = set()
    for r in records:
        key = (r["model"], r["rep"], r["name"], r["arm"])
        if key in seen:
            raise ValueError(key)
        seen.add(key)
        grouped[r["model"], r["arm"]].append(r)
    for key, rows in sorted(grouped.items()):
        counts = []
        for name in names:
            subset = [r for r in rows if r["name"] == name]
            counts.append(
                str(sum(r["status"] == "pass" for r in subset)) + "/" + str(len(subset))
            )
        hard = [
            r
            for r in rows
            if r["name"] in CASES and r["name"] not in ("beat", "extend")
        ]
        coverage = (
            sum(r["correct"] / r["total"] for r in hard) / len(hard) if hard else 0
        )
        print(
            *key,
            *counts,
            f"{coverage:.1%}" if hard else "-",
            sum(r["status"] == "SyntaxError" for r in rows),
            sum(
                r.get("finish") == "length"
                or (
                    r.get("finish") is None
                    and r["model"] == "qwen"
                    and r["tokens"][1] == 640
                )
                for r in rows
            ),
            round(sum(r["seconds"] for r in rows), 1),
            *[sum(r["tokens"][i] for r in rows) for i in range(2)],
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    group = p.add_mutually_exclusive_group()
    group.add_argument("--trials", type=Path)
    group.add_argument(
        "--local", action="store_true", help="Replay added paired local models"
    )
    group.add_argument(
        "--extended",
        action="store_true",
        help="Replay the 3072-token answer comparison",
    )
    p.add_argument(
        "--block",
        choices=["main", "stretch"],
        help="Limit reported cost and scores to this block",
    )
    p.add_argument("--image", help="Locally staged Docker image with Python 3.12")
    p.add_argument("--save", type=Path)
    group.add_argument(
        "--followup", action="store_true", help="Replay the additional DSP comparison"
    )
    a = p.parse_args()
    if a.trials:
        records = [json.loads(f.read_text()) for f in sorted(a.trials.glob("*.json"))]
    else:
        archive = "followup.json" if a.followup else "results.json"
        if a.extended:
            archive = "extended.json"
        if a.local:
            archive = "local.json"
        records = json.loads((HERE / "implementation" / archive).read_text())
    if a.trials and not a.image:
        p.error("Specify --image to execute new candidates")
    if a.image:
        for r in records:
            result = grade(r, a.image)
            if "status" in r and any(r[k] != v for k, v in result.items()):
                raise ValueError(r["model"], r["name"], r["arm"])
            r.update(result)
    if a.block and a.followup:
        p.error("--block is only for the main and stretch archive")
    scope = CASES if a.block == "main" else STRETCH
    report([r for r in records if not a.block or r["name"] in scope])
    if a.save:
        a.save.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n")
