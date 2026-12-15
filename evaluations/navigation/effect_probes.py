# SPDX-License-Identifier: Apache-2.0
"""Isolate first-file selection, reading evidence and small function recovery."""
import argparse
import json
from pathlib import Path
from effect import check, send
from extracts import make, SETS
from run import instructions

PATHS = {
    "fifo/axi_fifo_flop2.v": "Check when the second slot in the two-word registered queue becomes available after a pop.",
    "dsp/sign_extend.v": "Trace how the high bits of a widened signed sample are filled.",
    "dsp/cic_decim.v": "Find which integrator feeds the downsampling comb at the output strobe.",
    "fifo/axi_packet_gate.v": "Find where an errored packet rewinds the write address.",
    "dsp/cic_dec_shifter.v": "Find the rate-to-bit-slice table for the decimator.",
    "gpif2/gpif2_to_fifo64.v": "Find the nearly-full threshold on ingress from the FX3.",
    "dsp/cic_interp.v": "Find which stages in the upsampler change on the input strobe.",
    "dsp/round.v": "Check the residual calculation when reducing sample precision.",
    "NONE": "How many bits are in two octets?",
}

# Original arithmetic examples, Intel syntax. All comparisons use signed EAX.
FUNCTIONS = {
    "scale": (
        "movsx eax, dil; lea eax, [rax+rax*2+2]; sar eax, 2; ret",
        [
            "Input 255 returns -1",
            "Input 2 returns 2",
            "Input 128 returns 96",
            "Input 256 returns 192",
            "Input 127 returns 95",
            "Input 0 returns 1",
        ],
        "110010",
    ),
    "clamp": (
        "movzx eax, di; sub eax, 12; xor edx, edx; test eax, eax; cmovs eax, edx; mov edx, 99; cmp eax, edx; cmovg eax, edx; ret",
        [
            "Input 0 returns -12",
            "Input 65535 returns 99",
            "Input 12 returns 1",
            "Input 112 returns 100",
            "Input 65549 returns 1",
            "Input 11 returns 0",
        ],
        "010011",
    ),
}
READ = ("ingress", "carrier", "thumbnail", "audio")
ARMS = ("role", "current")


def keys():
    return (
        [("navigate", k) for k in PATHS]
        + [("research" if n in ("ingress", "carrier") else "review", n) for n in READ]
        + [("reverse", k) for k in FUNCTIONS]
    )


def prompt(root, stage, name, arm, rev):
    if stage == "navigate":
        header = instructions(dict(role="researcher", skill="navigate-project"), arm)
        menu = "\n".join(
            f"{i} {x}" for i, x in enumerate(list(PATHS)[:: -1 if rev else 1])
        )
        return (
            header
            + "\nChoose the first file under UHD fpga/usrp3/lib. Use NONE if no lookup is needed. Return its digit.\n"
            + menu
            + "\n"
            + PATHS[name],
            "root ::= [0-8]",
        )
    if stage == "reverse":
        header = instructions(
            {"role": "reverse-engineer", "skill": "reverse-engineer-anything"}, arm
        )
        program, claims, _ = FUNCTIONS[name]
        text = (
            header
            + "\nNo tools. Recover this x86-64 function. Intel syntax, semicolons separate instructions. Input in EDI, result signed EAX.\n"
            + program
            + "\n"
            + "\n".join(claims[::-1] if rev else claims)
            + "\nReturn six digits in claim order. 1 true, 0 false."
        )
    else:
        text = make(root, name, arm, rev)
    return text, "root ::= [01] [01] [01] [01] [01] [01]"


def score(row):
    stage, n, rev = row["stage"], row["name"], row["reverse"]
    answer = row["answer"].strip()
    if stage == "navigate":
        if len(answer) != 1 or answer not in "012345678":
            raise ValueError(row)
        return [list(PATHS)[:: -1 if rev else 1][int(answer)] == n]
    if len(answer) != 6 or set(answer) - set("01"):
        raise ValueError(row)
    key = (FUNCTIONS if stage == "reverse" else SETS)[n][-1]
    return [x == y for x, y in zip(answer[::-1] if rev else answer, key)]


def collect(root, model, out):
    check(model)
    out.mkdir(parents=True, exist_ok=True)
    for path in list(PATHS)[:-1]:
        if not (root / "uhd/fpga/usrp3/lib" / path).is_file():
            raise FileNotFoundError(path)
    for rev in (False, True):
        for i, (stage, name) in enumerate(keys()):
            for arm in ARMS[:: 1 if (i + rev) % 2 == 0 else -1]:
                f = out / f"{model}-{stage}-{i}-{arm}-{int(rev)}.json"
                if f.exists():
                    continue
                text, grammar = prompt(root, stage, name, arm, rev)
                row = dict(
                    model=model,
                    stage=stage,
                    name=name,
                    arm=arm,
                    reverse=rev,
                    **send(model, [dict(role="user", content=text)], grammar),
                )
                score(row)
                f.write_text(json.dumps(row) + "\n")
                print(f.name, row["answer"], flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("model")
    p.add_argument("out", type=Path)
    a = p.parse_args()
    collect(a.source, a.model, a.out)
