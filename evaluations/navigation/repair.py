# SPDX-License-Identifier: Apache-2.0
"""Paired UHD repository reads, public test feedback and blind grading."""
import argparse
import json
from pathlib import Path
import re
import time
import urllib.request

from grade_code import grade
from implement import HERE, CASES, STRETCH, COMMON, DSP
from local_pair import request
from vectors import queues, decimate, vectors

FILES = {
    "fifo": "axi_fifo axi_fifo_bram axi_fifo_cascade axi_fifo_flop axi_fifo_flop2 axi_fifo_short axi_packet_gate axi_fifo_2clk",
    "dsp": "acc round sign_extend cic_dec_shifter cic_decim cic_int_shifter cic_interp cic_strober ddc_chain duc_chain",
}
TASKS = ("beat", "decimate", "fork", "extend")
LIMIT = 4096
WINDOW = 32768
ARCHIVE = HERE / "implementation"


def examples(name):
    if name == "beat":
        return [[1, 0, 31], [1, 1, 42], [0, 1, 8], [1, 1, 42]], [42, 42]
    if name == "extend":
        return [3, 129, 254], [3, 8065, 8190]
    x, y = queues(True, seed=723) if name == "fork" else decimate(seed=724)
    return x[:48], y[:48]


def held(name):
    x, y = vectors(name)
    if name == "extend":
        excluded = examples(name)[0]
        pairs = [(i, j) for i, j in zip(x, y) if i not in excluded]
        return [i for i, j in pairs], [j for i, j in pairs]
    return x, y


def source(root, folder):
    if folder == "none":
        return ""
    lib = root / "fpga/usrp3/lib"
    return "\n".join(
        f"--- {folder}/{f}.v ---\n" + (lib / folder / (f + ".v")).read_text()
        for f in FILES[folder].split()
    )


def setup(name, arm):
    skill, _, task = ({**CASES, **STRETCH})[name]
    if name == "fork":
        task = "Use UHD axi_fifo_flop2. " + task
    role = (ARCHIVE / "builder.txt").read_text()
    if arm == "current":
        suffix = "snapshot" if skill == DSP else "new"
        role += "\n" + (ARCHIVE / f"{skill}-{suffix}.txt").read_text()
    return role + "\n" + COMMON + task


CONTRACT = "Return complete executable Python 3 code defining solve(x). Use only lists, integers and builtins. No imports, I/O, comments, markdown or explanations. Every invocation starts fresh."


def initial(base, bundle):
    return base + "\n" + bundle + "\n" + base.splitlines()[-1] + "\n" + CONTRACT


def ask(model, prompt, select=False):
    start = time.monotonic()
    params = dict(
        model=model,
        messages=(
            [dict(role="user", content=prompt)] if isinstance(prompt, str) else prompt
        ),
        temperature=0,
        seed=123,
        max_tokens=8 if select else LIMIT,
    )
    if select:
        params["grammar"] = "root ::= [012]"
    data = request("chat/completions", params)
    choice = data["choices"][0]
    tokens = [data["usage"][k] for k in ("prompt_tokens", "completion_tokens")]
    if tokens[0] + params["max_tokens"] > WINDOW:
        raise ValueError(tokens)
    return dict(
        answer=choice["message"]["content"] or "",
        finish=choice["finish_reason"],
        tokens=tokens,
        seconds=round(time.monotonic() - start, 2),
    )


def feedback(name, check):
    x, y = examples(name)
    msg = "Public test: " + check["status"] + " " + check.get("diagnostic", "")
    if check["status"] == "wrong":
        i = check["first"]
        msg += f"\nFirst mismatch at index {i}: expected {y[i]}, observed {check['observed']}."
    return msg + f"\nPublic input {x}\nExpected output {y}"


def collect(root, model, dest, image):
    if not re.fullmatch("[A-Za-z0-9_-]+", model):
        raise ValueError(model)
    if (
        json.load(urllib.request.urlopen("http://127.0.0.1:18473/props", timeout=10))[
            "default_generation_settings"
        ]["n_ctx"]
        != WINDOW
    ):
        raise ValueError("Expected a 32768-token server slot")
    dest.mkdir(parents=True, exist_ok=True)
    bundles = {k: source(root, k) for k in (*FILES, "none")}
    menu = (
        "\nSelect one UHD source bundle to read. Return just its digit.\n0 none (simple arithmetic or handshake)\n1 fifo: "
        + FILES["fifo"]
        + "\n2 dsp: "
        + FILES["dsp"]
    )
    for i, name in enumerate(TASKS):
        for arm in ("role", "current")[:: 1 if i % 2 == 0 else -1]:
            path = dest / f"{model}-{name}-{arm}.json"
            if path.exists():
                continue
            if [m["id"] for m in request("models")["data"]] != [model]:
                raise ValueError(model)
            base = setup(name, arm)
            read = ask(model, base + menu, True)
            folder = ("none", "fifo", "dsp")[int(read["answer"])]
            prompt = initial(base, bundles[folder])
            attempts = []
            for attempt in range(2):
                submission = ask(model, prompt)
                check = grade(submission, image, examples=examples(name))
                attempts.append(dict(**submission, public=check))
                print(
                    model,
                    name,
                    arm,
                    folder,
                    attempt,
                    submission["tokens"],
                    check["status"],
                    flush=True,
                )
                if check["status"] == "pass":
                    break
                prompt += (
                    "\nPrevious submission:\n"
                    + submission["answer"]
                    + "\n"
                    + feedback(name, check)
                    + "\nFix the submission. "
                    + CONTRACT
                )
            for r in attempts:
                r["blind"] = (
                    grade(dict(name=name, **r), image)
                    if name != "extend"
                    else grade(r, image, examples=held(name))
                )
            row = dict(
                model=model,
                name=name,
                arm=arm,
                folder=folder,
                read=read,
                attempts=attempts,
            )
            path.write_text(json.dumps(row, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("uhd", type=Path)
    p.add_argument("model")
    p.add_argument("dest", type=Path)
    p.add_argument("--image", required=True)
    a = p.parse_args()
    collect(a.uhd, a.model, a.dest, a.image)
