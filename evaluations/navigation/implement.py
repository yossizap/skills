# SPDX-License-Identifier: Apache-2.0
"""One-shot implementations from fixed UHD sources, without access to tests."""
import argparse, itertools, json, time
from pathlib import Path
from extracts import query
from run import HERE

AXI = "axi-stream-verification"
SIM = "simulate-verilator"
DSP = "bit-exact-verification"
FIFO = "fifo/axi_fifo_flop2.v"
ACC = "dsp/acc.v"
ROUND = "dsp/round.v"
COMMON = "All streams use unsigned raw bit patterns. Trace arrays are chronological, starting from empty or zero state before row zero. Every row drives one rising edge. Treat flags as 0 or 1. "
ROWS = "Input x is a list of [clear, valid, byte, sink_ready] rows. Reset tied low. WIDTH=8. "
CASES = {
    "beat": (
        AXI,
        [],
        "Easy control. x contains rows [valid, ready, byte]. Return a list of the accepted bytes, including duplicates.",
    ),
    "extend": (
        DSP,
        ["dsp/sign_extend.v"],
        "Easy control. Model bits_in=8, bits_out=13. x is a list of raw input bytes. Return the list of raw outputs.",
    ),
    "tandem": (
        SIM,
        [FIFO],
        ROWS
        + "Cascade two instances, wiring all three handshake and payload signals directly, same clear. Return one list per edge [upstream ready before, internal transfer before, downstream byte transferred or -1 before, total occupied after, downstream byte if valid else -1 after]. Count pre-edge transfers even on clear.",
    ),
    "fork": (
        AXI,
        [FIFO],
        "Feed two WIDTH=8 instances from a single atomic broadcaster with NO extra storage. Each FIFO sees input valid only when source valid AND both input readies. x contains [clear,valid,byte,left_ready,right_ready]. Clear both together. Return rows [source accepted, left transferred byte or -1, right transferred byte or -1, left space after, right space after]. Count handshakes from pre-edge values even on clear.",
    ),
    "quantize": (
        DSP,
        [ROUND],
        "x contains rows [raw_9_bit_input, bits_out, round_to_nearest, trunc, round_to_zero], bits_out in 2..8. Model combinational round exactly with bits_in=9. Return [raw out, raw err] per row for all flag combinations.",
    ),
    "integrate": (
        SIM,
        [ACC, "dsp/sign_extend.v", ROUND],
        "x contains rows [clear,enable,raw_byte]. Wire acc IWIDTH=8 OWIDTH=11 with enable driving acc. Feed its output through round 11 to 6 with defaults. A separate register samples the rounded output at each edge only when enable=1, otherwise holds, no clear connection. Return rows [raw accumulator after, raw rounded output after, raw err after, raw register after].",
    ),
}


STRETCH = {
    "decimate": (
        DSP,
        ["dsp/cic_decim.v", "dsp/cic_dec_shifter.v", "dsp/sign_extend.v"],
        "Model cic_decim with bw=12, other parameters default. Input x is a list of [reset, enable, rate, strobe_in, strobe_out, raw_12bit_sample]. Both strobes are external. Rates range from 1 to 128. Return [raw signal_out, raw sampler, raw final pipeline stage] after every edge.",
    ),
    "rollback": (
        AXI,
        ["fifo/axi_packet_gate.v", FIFO],
        "Model axi_packet_gate WIDTH=8 SIZE=4 USE_AS_BUFF=0. Both axi_fifo instances resolve to axi_fifo_flop2. RAM port B samples old memory on enabled edges and otherwise holds. Start just after synchronous reset with empty queues, reset stays low. Input x contains [clear, valid, byte, last, error, sink_ready]. Return rows [i_tready before edge, presented o_tdata before edge or -1 if invalid, presented o_tlast before edge or -1 if invalid, wr_addr after, rd_addr after].",
    ),
}


FOLLOWUP = {
    "interpolate": (
        DSP,
        ["dsp/cic_interp.v", "dsp/cic_int_shifter.v", "dsp/sign_extend.v"],
        "Model cic_interp with bw=10, other parameters default. Input x is a list of [reset, enable, rate, strobe_in, strobe_out, raw_10bit_sample]. Both strobes are external. Rates range from 1 to 128. Return [raw signal_out, raw first integrator, raw final pipeline stage] after every edge.",
    )
}


def prompt(src, name, arm):
    skill, files, task = ({**CASES, **STRETCH, **FOLLOWUP})[name]
    role = (HERE / "implementation/builder.txt").read_text()
    body = (
        ""
        if arm == "role"
        else "\n" + (HERE / "implementation" / f"{skill}-{arm}.txt").read_text()
    )
    rtl = "\n".join((src / "fpga/usrp3/lib" / f).read_text() for f in files)
    return (
        role
        + body
        + "\n"
        + rtl
        + "\n"
        + COMMON
        + task
        + "\nReturn only Python 3 code defining solve(x). Use lists, integers and standard builtins. No imports, tools, I/O, markdown, tests or explanation. Each invocation is independent."
    )


def schedule(rep, stretch=False, followup=False):
    if followup:
        for name, arms in [
            ("interpolate", ["new", "role", "snapshot"]),
            ("decimate", ["snapshot", "role", "new"]),
        ]:
            for arm in arms[:: (-1 if rep % 2 else 1)]:
                yield name, arm
        return
    if stretch:
        for name, arms in [
            ("decimate", ["new", "role", "old"]),
            ("rollback", ["old", "role", "new"]),
        ]:
            for arm in arms:
                yield name, arm
        return
    orders = list(itertools.permutations(["role", "old", "new"]))
    for i, name in enumerate(CASES):
        order = orders[i] if rep % 2 == 0 else orders[i][::-1]
        for arm in order:
            yield name, arm


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("uhd", type=Path)
    p.add_argument("model", choices=["qwen", "gpt-5.6-sol", "gpt-6.2-sol"])
    p.add_argument("out", type=Path)
    p.add_argument("--repeat", type=int, default=1)
    p.add_argument("--stretch", action="store_true")
    p.add_argument("--followup", action="store_true")
    a = p.parse_args()
    if a.followup and a.stretch:
        p.error("Select one block")
    a.out.mkdir(parents=True, exist_ok=True)
    for rep in range(a.repeat):
        for name, arm in schedule(rep, a.stretch, a.followup):
            path = a.out / f"{a.model}-{rep}-{name}-{arm}.json"
            if path.exists():
                continue
            text = prompt(a.uhd, name, arm)
            t = time.monotonic()
            answer, tokens = query(a.model, text, 640)
            row = dict(
                model=a.model,
                rep=rep,
                name=name,
                arm=arm,
                seconds=round(time.monotonic() - t, 2),
                tokens=tokens,
                answer=answer,
            )
            path.write_text(json.dumps(row) + "\n")
            print(path.name, flush=True)
