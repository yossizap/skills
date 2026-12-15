# SPDX-License-Identifier: Apache-2.0
"""Matched evidence for code, feature work and evidence probes."""
import argparse
import json
import time
import re
import urllib.request
from pathlib import Path
from grade_code import grade
from implement import CASES, STRETCH
from repair import setup, held, examples, ARCHIVE, CONTRACT
from run import instructions

HOST = "http://127.0.0.1:18473"
WINDOW = 65536
FEATURES = {
    "pack": (
        "implement-wire-format",
        "Extend this unsigned little-endian encoder with a signed 16-bit mode. Input x is a list of [signed_mode, value] pairs. Values are in range. For each pair return [low_byte, high_byte], both unsigned. Preserve unsigned behavior. Existing helper: def encode(v): return [v%256, v//256]",
    ),
    "packets": (
        "axi-stream-verification",
        "Extend this stream counter to report packet lengths. Input x is a list of [valid, ready, last] flags per cycle. Count only transfers (valid and ready both 1). Return a list of lengths, one per completed packet, including its last transfer. Ignore any unfinished tail. Existing counter: sum(v and r for v,r,last in x)",
    ),
}
TASKS = ("beat", "decimate", "fork", "extend", "pack", "packets")


def samples(name, public):
    if name not in FEATURES:
        return examples(name) if public else held(name)
    if name == "pack":
        x = (
            [[1, -2], [0, 256], [1, 0]]
            if public
            else [
                [s, v]
                for s, vs in [
                    (0, [0, 1, 255, 257, 32768, 65535]),
                    (1, [-32768, -1025, -257, -256, -1, 127, 32767]),
                ]
                for v in vs
            ]
        )
        return x, [list(v.to_bytes(2, "little", signed=bool(s))) for s, v in x]
    if public:
        return [[1, 1, 0], [1, 0, 1], [1, 1, 1], [1, 1, 0]], [2]
    lengths = [1, 3, 1, 2, 9, 5, 4, 1, 7]
    x = []
    for n in lengths:
        x += [[0, 1, 1], [1, 0, 0]] + [[1, 1, 0]] * (n - 1) + [[1, 0, 1], [1, 1, 1]]
    return x + [[1, 1, 0], [1, 0, 1]], lengths


def code_prompt(root, name, arm):
    if name in FEATURES:
        skill, task = FEATURES[name]
        row = dict(role="builder", skill=skill)
        prefix = (ARCHIVE / "builder.txt").read_text()
        if arm != "role":
            prefix += instructions(row, arm)[len(instructions(row, "role")) :]
    else:
        prefix, task = setup(name, arm).rsplit("\n", 1)
        files = ({**CASES, **STRETCH})[name][1]
        prefix += "\n" + "\n".join(
            f + "\n" + (root / "uhd/fpga/usrp3/lib" / f).read_text() for f in files
        )
    return prefix + "\n" + task + "\n" + CONTRACT


def repeating(text):
    # Only stop on a verbatim cycle. Long answers can keep making progress.
    tail = text[-8192:]
    for n in range(1, min(1024, len(tail) // 8) + 1):
        copies = max(8, (1024 + n - 1) // n)
        if n * copies <= len(tail) and tail.endswith(tail[-n:] * copies):
            return True
    return False


def cycling(answer):
    # The task requires code only. Stop a comment loop with no executable progress.
    comments = []
    for line in reversed(answer.splitlines()):
        if not line.strip():
            continue
        if not line.strip().startswith("#"):
            break
        comments.append(line.strip())
        if len(comments) == 384:
            if len(set(comments)) < 256:
                return True
            break
    if repeating(answer):
        return True
    # Catch enumerations such as an indefinitely expanding literal lookup table.
    return len(answer) > 4096 and repeating(re.sub(r"[0-9]+", "0", answer[-16384:]))


def send(model, messages, grammar=None, progress=None):
    body = dict(
        model=model,
        messages=messages,
        temperature=0,
        seed=123,
        max_tokens=-1,
        stream=True,
        stream_options=dict(include_usage=True),
    )
    if grammar:
        body["grammar"] = grammar
    start = time.monotonic()
    req = urllib.request.Request(
        HOST + "/v1/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    answer = ""
    finish = None
    usage = None
    chunks = 0
    with urllib.request.urlopen(req, timeout=7200) as f:
        for line in f:
            if not line.startswith(b"data: "):
                continue
            if line.strip() == b"data: [DONE]":
                break
            obj = json.loads(line[6:])
            if obj.get("usage"):
                usage = obj["usage"]
            if not obj.get("choices"):
                continue
            c = obj["choices"][0]
            finish = c.get("finish_reason") or finish
            answer += c["delta"].get("content") or ""
            chunks += 1
            if progress and chunks % 256 == 0:
                progress.write_text(answer)
            if not finish and chunks % 128 == 0 and cycling(answer):
                finish = "cycle"
                usage = None
                break
    if finish is None or (not usage and finish != "cycle"):
        raise RuntimeError("Incomplete stream")
    tokens = (
        [usage[k] for k in ("prompt_tokens", "completion_tokens")] if usage else None
    )
    return dict(
        answer=answer,
        finish=finish,
        tokens=tokens,
        seconds=round(time.monotonic() - start, 2),
    )


def hint(name, result):
    x, y = samples(name, True)
    i = result.get("first")
    if i is not None:
        reason = f"First wrong output at index {i}. Expected {y[i]}, got {result['observed']}."
    elif result["status"] == "length":
        reason = f"Return a list with exactly {len(y)} entries for this test."
    else:
        reason = result.get("diagnostic", result["status"])
    return f"""Public test failed. {reason}
solve receives the entire list in one call. Iterate over x. The first input item is {x[0]}.
Test input: {x}
Required result: {y}
Identify the faulty operation and replace it. Generalize to other input lengths and values. {CONTRACT}"""


def run_code(root, model, out, image):
    for i, name in enumerate(TASKS):
        for arm in ("role", "current")[:: 1 if i % 2 == 0 else -1]:
            f = out / f"{model}-{name}-{arm}.json"
            if f.exists():
                continue
            messages = [dict(role="user", content=code_prompt(root, name, arm))]
            attempts = []
            for j in range(2):
                progress = f.with_suffix(".partial")
                if j == 0 and progress.exists() and cycling(progress.read_text()):
                    r = dict(
                        answer=progress.read_text(),
                        finish="cycle",
                        tokens=None,
                        seconds=None,
                    )
                else:
                    r = send(model, messages, progress=progress)
                progress.unlink(missing_ok=True)
                r["public"] = grade(r, image, examples=samples(name, True))
                attempts.append(r)
                print(
                    model,
                    name,
                    arm,
                    j,
                    r["tokens"],
                    r["finish"],
                    r["public"]["status"],
                    flush=True,
                )
                if r["public"]["status"] == "pass":
                    break
                messages.extend(
                    [
                        dict(role="assistant", content=r["answer"]),
                        dict(role="user", content=hint(name, r["public"])),
                    ]
                )
            for r in attempts:
                r["blind"] = grade(r, image, examples=samples(name, False))
            f.write_text(
                json.dumps(dict(model=model, name=name, arm=arm, attempts=attempts))
                + "\n"
            )


def check(model):
    with urllib.request.urlopen(HOST + "/props") as f:
        if json.load(f)["default_generation_settings"]["n_ctx"] != WINDOW:
            raise ValueError("Wrong slot size")
    with urllib.request.urlopen(HOST + "/v1/models") as f:
        if [m["id"] for m in json.load(f)["data"]] != [model]:
            raise ValueError("Wrong model")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument(
        "model", choices=list(json.loads((ARCHIVE / "models.json").read_text()))
    )
    p.add_argument("out", type=Path)
    p.add_argument("--image", required=True)
    a = p.parse_args()
    check(a.model)
    a.out.mkdir(exist_ok=True, parents=True)
    run_code(a.source, a.model, a.out, a.image)
