# SPDX-License-Identifier: Apache-2.0
"""Run isolated tasks against real source files with autonomous tool selection."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time

from effect import FEATURES, samples
from effect_probes import FUNCTIONS
from grade_code import grade
from implement import CASES, STRETCH
from run import instructions

MODELS = {"gpt-5.6-sol": "low", "gpt-6.3-astra": "ultra", "qwen9": None}
TASKS = {
    "packets": ("builder", "axi-stream-verification", FEATURES["packets"][1]),
    "ingress": (
        "researcher",
        "navigate-project",
        "Locate the GPIF2-to-64-bit FIFO ingress in UHD. MTU=12. Return a JSON list [first space value that admits a burst, largest space that asserts nearly full, min_read_buff WIDTH, min_read_buff SIZE parameter value]. Include the owning filename and line in your evidence.",
    ),
    "fork": (
        "builder",
        "axi-stream-verification",
        "Find axi_fifo_flop2 in UHD. " + CASES["fork"][2],
    ),
    "binary": (
        "reverse-engineer",
        "reverse-engineer-anything",
        "Recover the behavior of the two arithmetic functions in sample.o (x86-64, argument EDI, signed result EAX). Return a JSON list of eight integers: scale(255), scale(128), scale(127), scale(256), clamp(11), clamp(13), clamp(112), clamp(65549). Cite instruction evidence for both functions.",
    ),
    "decimate": ("builder", "bit-exact-verification", STRETCH["decimate"][2]),
    "thumbnail": (
        "reviewer",
        "review-software-change",
        "Trace ImageMagick ThumbnailImage with undefined filter, successful calls, target 200 by 100. Return a JSON list of four integers: does 999x501 call SampleImage, does 1001x501 call SampleImage, does 999x501 call the BoxFilter resize, final bit depth for a 200x100 input initially at 16 bits. Use 1 for yes and 0 for no. Cite file and line evidence.",
    ),
}
FACTS = {
    "ingress": [4096, 5, 33, 12],
    "binary": [-1, -96, 95, 0, 0, 1, 99, 1],
    "thumbnail": [0, 1, 1, 8],
}
OWNERS = {
    "ingress": "gpif2_to_fifo64.v",
    "fork": "axi_fifo_flop2.v",
    "decimate": "cic_decim.v",
    "thumbnail": "resize.c",
    "binary": "sample.o",
}
CHECK = """import solution
x,y=DATA
out=solution.solve(x)
assert isinstance(out,list) and len(out)==len(y), ('expected list length',len(y),'got',repr(out)[:150])
for i,(got,want) in enumerate(zip(out,y)):
    assert got==want,(i,got,want)
print('PUBLIC PASS')
"""


def prepare(src, root, n):
    if n == "binary":
        asm = ".intel_syntax noprefix\n.text\n" + "".join(
            f".global {k}\n{k}:\n{v[0]}\n" for k, v in FUNCTIONS.items()
        )
        subprocess.run(
            ["cc", "-c", "-x", "assembler", "-", "-o", root / "sample.o"],
            input=asm,
            text=True,
            check=True,
        )
    elif n != "packets":
        folder = (
            src / "ImageMagick/MagickCore"
            if n == "thumbnail"
            else src / "uhd/fpga/usrp3/lib"
        )
        for p in folder.rglob("*"):
            if (
                p.suffix not in (".v", ".sv", ".vh", ".c", ".h")
                or p.is_symlink()
                or not p.is_file()
            ):
                continue
            target = root / folder.name / p.relative_to(folder)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, target)
    if n not in FACTS:
        (root / "check.py").write_text(CHECK.replace("DATA", repr(samples(n, True))))
        (root / "solution.py").write_text(
            "def solve(x):\n    return sum(v and r for v,r,last in x)\n"
            if n == "packets"
            else "def solve(x):\n    raise NotImplementedError\n"
        )


def prompt(n, arm):
    role, skill, task = TASKS[n]
    prefix = instructions(dict(role=role, skill=skill), arm)
    if n in FACTS:
        goal = "Use local tools to inspect the artifact. Do not edit. End with the requested JSON array on its own line."
    else:
        goal = """Edit only solution.py. Implement solve(x) for arbitrary future calls. The caller supplies x later. Use Python 3 builtins only. No imports or I/O. Run python3 check.py after editing. If the test fails inspect the first mismatch, revise the implementation and retest. Report the result briefly."""
    return (
        prefix
        + "\nWork only in this isolated task directory. No internet, delegation, external paths or installing tools. Use the available local files and tools.\n"
        + task
        + "\n"
        + goal
    )


def public_pass(cmd, output):
    return bool(
        re.search(
            r"\bpython(?:3(?:\.\d+)?)?\s+(?:-[a-zA-Z]+\s+)*(?:\./)?check\.py\b", cmd
        )
        and "PUBLIC PASS" in output.splitlines()
    )


def codex(root, n, model, text, log):
    with tempfile.TemporaryDirectory() as td:
        home = Path(td) / "codex"
        home.mkdir()
        (home / "auth.json").symlink_to(
            (
                Path(os.getenv("CODEX_HOME", Path.home() / ".codex")) / "auth.json"
            ).resolve(strict=True)
        )
        cmd = [
            "codex",
            "exec",
            "--skip-git-repo-check",
            "--ignore-user-config",
            "-c",
            'web_search="disabled"',
            "-c",
            'approval_policy="never"',
            "--ephemeral",
            "-s",
            "read-only" if n in FACTS else "workspace-write",
            "-m",
            model,
            "-c",
            f'model_reasoning_effort="{MODELS[model]}"',
            "--json",
            "-",
        ]
        with log.open("w") as output:
            p = subprocess.run(
                cmd,
                input=text,
                text=True,
                cwd=root,
                stdout=output,
                stderr=subprocess.STDOUT,
                env=dict(os.environ, HOME=td, CODEX_HOME=str(home)),
                timeout=1200,
            )
        events = [
            json.loads(l)
            for l in log.read_text().splitlines()
            if l.startswith('{"type":') and l.endswith("}")
        ]
        done = [e for e in events if e["type"] == "turn.completed"]
        if p.returncode or not done:
            raise RuntimeError(log)
        items = [e["item"] for e in events if e["type"] == "item.completed"]
        messages = [r["text"] for r in items if r["type"] == "agent_message"]
        tools = []
        for r in items:
            if r["type"] == "command_execution":
                cmd = r["command"]
                tools.append(
                    dict(
                        action="shell",
                        command=cmd.replace(str(root), "."),
                        success=r["exit_code"] == 0,
                        public_pass=public_pass(cmd, r["aggregated_output"]),
                    )
                )
            if r["type"] == "file_change":
                tools.append(dict(action="edit"))
        return messages[-1] if messages else "", tools, done[-1]["usage"]


def evaluate(n, answer, image):
    if n in FACTS:
        matches = re.findall(r"\[\s*-?\d+(?:\s*,\s*-?\d+)+\s*\]", answer)
        got = json.loads(matches[-1]) if matches else []
        expected = FACTS[n]
        return dict(
            correct=(
                sum(a == b for a, b in zip(expected, got))
                if len(got) == len(expected)
                else 0
            ),
            total=len(expected),
            status="pass" if got == expected else "wrong",
        )
    return grade(dict(answer=answer), image, examples=samples(n, False))


def run(src, out, model, image, framed=False):
    if framed and model != "qwen9":
        raise ValueError("Local grammar applies to Qwen only")
    out.mkdir(exist_ok=True, parents=True)
    for i, n in enumerate(TASKS):
        if framed and n in FACTS:
            continue
        for arm in ("role", "current")[:: 1 if i % 2 == 0 else -1]:
            stem = f"{model}-{n}-{arm}" + ("-framed" if framed else "")
            file = out / (stem + ".json")
            if file.exists():
                continue
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                prepare(src, root, n)
                text = prompt(n, arm)
                start = time.monotonic()
                if model == "qwen9":
                    from autonomous_local import local

                    final, tools, usage = local(
                        root, n, text, image, out / (stem + ".log"), framed=framed
                    )
                else:
                    final, tools, usage = codex(
                        root, n, model, text, out / (stem + ".log")
                    )
                seconds = round(time.monotonic() - start, 2)
                answer = final if n in FACTS else (root / "solution.py").read_text()
                result = evaluate(n, answer, image)
                row = dict(
                    model=model,
                    name=n,
                    arm=arm,
                    answer=answer,
                    tools=tools,
                    usage=usage,
                    seconds=seconds,
                    grade=result,
                )
                file.write_text(json.dumps(row, ensure_ascii=False) + "\n")
                print(
                    stem,
                    result["status"],
                    result["correct"],
                    len(tools),
                    seconds,
                    flush=True,
                )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("model", choices=MODELS)
    p.add_argument("--image", required=True)
    p.add_argument(
        "--framed",
        action="store_true",
        help="Local coding follow-up using indented function bodies",
    )
    a = p.parse_args()
    run(a.source, a.out, a.model, a.image, a.framed)
