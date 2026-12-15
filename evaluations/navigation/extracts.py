# SPDX-License-Identifier: Apache-2.0
"""Identical supplied evidence for local and hosted models. No tools."""
import argparse, json, subprocess, tempfile, time, os, urllib.request
from pathlib import Path
from run import case, instructions

SETS = {
    "audio": (
        [("runs.csv", 1, 6), ("report.py", 1, 9)],
        "Releases every 10000 us from zero, deadline inclusive at next release. Errors belong only to parity_run.",
        [
            "private meets every deadline",
            "compact exactly meets its last deadline",
            "vector has demonstrated parity",
            "reference has 100 us worst slack",
            "report prints PASS for private",
            "shared has zero parity errors",
        ],
        "010110",
    ),
    "gate": (
        [("fpga/usrp3/lib/fifo/axi_packet_gate.v", 144, 177)],
        "Start with both pointers zero. Accept words 1 to 7 without stalls. Last on 3,6,7. Error on 2,6. No reset. Evaluate after each specified edge.",
        [
            "After 2 wr_addr is 2",
            "After 3 wr_head_addr is 0",
            "Word 3 enqueues address 2",
            "After 6 wr_addr is 3",
            "Word 6 enqueues address 5",
            "After 7 wr_head_addr is 7",
        ],
        "101100",
    ),
    "thumbnail": (
        [("MagickCore/resize.c", 4592, 4644)],
        "All calls succeed. Undefined filter. Target 200 by 100.",
        [
            "999x501 invokes SampleImage",
            "1001x501 invokes SampleImage",
            "999x501 invokes BoxFilter",
            "200x100 invokes ResizeImage",
            "200x100 keeps 16 bit depth",
            "1001x501 ends with LanczosSharpFilter",
        ],
        "011001",
    ),
    "product": (
        [("src/cpu.rs", 2743, 2805)],
        "Rust with checked overflow. src1=0xffff0002, src2=0x0003ffff. Evaluate separately.",
        [
            "0x07 overflows",
            "0x0f overflows",
            "0x17 produces 6",
            "0x1f overflows",
            "0x07 produces 196605",
            "0x01 produces positive 3",
        ],
        "011010",
    ),
    "ingress": (
        [("fpga/usrp3/lib/gpif2/gpif2_to_fifo64.v", 44, 72)],
        "MTU=12. All counts decimal.",
        [
            "space 5 asserts nearly full",
            "space 6 asserts nearly full",
            "space 4095 grants admission",
            "space 4096 grants admission",
            "min_read_buff width is 33",
            "min_read_buff SIZE is 4096",
        ],
        "100110",
    ),
    "carrier": (
        [
            (
                "kernel/nvidia/platform/t18x/common/kernel-dts/t18x-common-plugin-manager/tegra186-quill-p3310-1000-a00-plugin-manager.dtsi",
                206,
                242,
            )
        ],
        "Module 3310-1000-600. Padcontrol version 2. This fragment runs after static DTS.",
        [
            "Module matches the >= id",
            "Host lists usb3-1 in v2",
            "Host lists usb2-2 in v2",
            "Pad override enables usb3-1",
            "usb3-0 companion is 1",
            "Editing only static DTS ensures usb3-1 stays enabled",
        ],
        "101010",
    ),
}


def make(source, n, arm, reverse):
    paths, context, claims, _ = SETS[n]
    row = case(n)
    fragments = []
    for path, lo, hi in paths:
        lines = (source / row["tree"] / path).read_text().splitlines()
        assert hi <= len(lines)
        fragments.append(path + "\n" + "\n".join(lines[lo - 1 : hi]))
    return (
        instructions(row, arm)
        + "\nNo tools. Use only these excerpts.\n"
        + "\n".join(fragments)
        + "\n"
        + context
        + "\n"
        + "\n".join(claims[::-1] if reverse else claims)
        + "\nReturn exactly six digits in claim order. Use 1 for true and 0 for false. No explanation."
    )


def query(model, text, max_tokens=48):
    if model in ("qwen", "qwen-format"):
        body = dict(
            model="qwen",
            messages=[dict(role="user", content=text)],
            temperature=0,
            max_tokens=max_tokens,
        )
        if model == "qwen-format":
            body["grammar"] = "root ::= [01] [01] [01] [01] [01] [01]"
        with urllib.request.urlopen(
            urllib.request.Request(
                "http://127.0.0.1:18473/v1/chat/completions",
                data=json.dumps(body).encode(),
                headers={"Content-Type": "application/json"},
            ),
            timeout=180,
        ) as f:
            d = json.load(f)
        return d["choices"][0]["message"]["content"], [
            d["usage"][k] for k in ["prompt_tokens", "completion_tokens"]
        ]
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp) / "codex"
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
            "--ephemeral",
            "-s",
            "read-only",
            "-m",
            model,
            "-c",
            'model_reasoning_effort="low"',
            "--json",
            "-",
        ]
        p = subprocess.run(
            cmd,
            cwd=tmp,
            input=text,
            text=True,
            capture_output=True,
            env=dict(os.environ, HOME=tmp, CODEX_HOME=str(home)),
            timeout=180,
            check=True,
        )
        events = [json.loads(l) for l in p.stdout.splitlines() if l.startswith("{")]
        items = [e["item"] for e in events if e["type"] == "item.completed"]
        if any(i["type"] != "agent_message" for i in items):
            raise ValueError("unexpected tool")
        u = next(e["usage"] for e in events if e["type"] == "turn.completed")
        return items[-1]["text"], [u["input_tokens"], u["output_tokens"]]


def run(source, model, out):
    done = (
        {
            (r["name"], r["arm"], r["reverse"])
            for r in map(json.loads, out.read_text().splitlines())
        }
        if out.exists()
        else set()
    )
    for i, n in enumerate(SETS):
        for rev in [False, True]:
            for arm in ["role", "cues"] if (i + rev) % 2 == 0 else ["cues", "role"]:
                if (n, arm, rev) in done:
                    continue
                text = make(source, n, arm, rev)
                start = time.monotonic()
                answer, tokens = query(model, text)
                r = dict(
                    name=n,
                    arm=arm,
                    reverse=rev,
                    model=model,
                    answer=answer,
                    tokens=tokens,
                    seconds=round(time.monotonic() - start, 2),
                )
                with out.open("a") as f:
                    print(json.dumps(r, ensure_ascii=False), file=f)
                print(n, arm, rev, answer[:24], flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("source", type=Path)
    p.add_argument(
        "model", choices=["qwen", "qwen-format", "gpt-5.6-sol", "gpt-6.2-sol"]
    )
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    a.out.mkdir(exist_ok=True, parents=True)
    run(a.source, a.model, a.out / (a.model + ".jsonl"))
