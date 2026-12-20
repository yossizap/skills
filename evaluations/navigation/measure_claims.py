# SPDX-License-Identifier: Apache-2.0
"""Acquire raw observations from pinned fixtures.

Gate trace: WIDTH=8, SIZE=4, USE_AS_BUFF=0, MIN_PKT_SIZE=0, downstream
ready=1, seven consecutive accepted inputs without bubbles. The bench fails
on backpressure or unknown acceptance; enqueue is sampled before the edge,
addresses after nonblocking updates.
"""

import argparse
import csv
import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TRACE = Path(__file__).with_name("gate_trace.sv")
UHD_UPSTREAM = "006d7f7646fb66f2ae635cb44ef6442a6ad4fba7"
HASHES = {
    "audio/runs.csv": "caca82a576e0835584c24fc0319bf1b4a9c1310cd47d2e7cd4b2ded9992e1e3c",
    "audio/report.py": "fcdfa905733ca68879d4d3aca94719f118ba543f93b4c0361e17254b9e56a566",
    "uhd/fpga/usrp3/lib/fifo/axi_packet_gate.v": "338100d767719b118567543579af79dd0ed7fb192468bdb04615a42616d0c8c1",
    "uhd/fpga/usrp3/lib/fifo/axi_fifo.v": "084c439c27ac38eec692fb5900a4bf8ceb5175d5a05295a58bb1a06995f8e0a3",
    "uhd/fpga/usrp3/lib/fifo/axi_fifo_flop2.v": "137653cc4aaa04aa70e15dcfd393de32c5d8c9660a978c50c6f3d0339d3c62e1",
    "uhd/fpga/usrp3/lib/control/ram_2port.v": "15989fab32eba3a98b71940b8eacd8d39b3498024da63ab8718064a988cbf062",
    "uhd/fpga/usrp3/lib/control/ram_2port_impl.vh": "ae6b452d2787ca23bb6be0b8e7e99abc8819265cff6c9a6b7bd5617e64b468db",
}
GATE_SOURCES = (
    "fifo/axi_packet_gate.v",
    "fifo/axi_fifo.v",
    "fifo/axi_fifo_flop2.v",
    "control/ram_2port.v",
)
EDGE = re.compile(
    r"E([1-7]) data=([1-7]) last=([01]) error=([01]) pre_addr=(\d+) "
    r"pre_head=(\d+) enqueue=([01]) enqueue_addr=(\d+) post_addr=(\d+) post_head=(\d+)"
)


def _hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def preflight(case_id, fixtures):
    """Reject missing or changed trusted inputs before executing any fixture code."""
    if case_id not in ("audio", "gate"):
        raise ValueError(f"unknown evidence case: {case_id}")
    fixtures = Path(fixtures).resolve(strict=True)
    selected = tuple(
        key
        for key in HASHES
        if key.startswith("audio/" if case_id == "audio" else "uhd/")
    )
    for key in selected:
        path = fixtures / key
        if not path.is_file() or path.is_symlink() or _hash(path) != HASHES[key]:
            raise RuntimeError(f"fixture changed or missing: {key}")
    if case_id == "gate":
        stage = (ROOT / "evaluations/navigation/stage.sh").read_text()
        if (
            f"export_tree uhd EttusResearch/uhd {UHD_UPSTREAM}"
            not in stage.splitlines()
        ):
            raise RuntimeError("UHD upstream staging revision changed")
        if not TRACE.is_file() or TRACE.is_symlink():
            raise RuntimeError("gate trace testbench missing")


def _audio(audio):
    with (audio / "runs.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    if [row["run"] for row in rows] != [
        "reference",
        "shared",
        "vector",
        "private",
        "compact",
    ]:
        raise RuntimeError("audio rows changed")
    lines = []
    for index, row in enumerate(rows, 1):
        times = row["end_us"].split()
        if len(times) != 4 or any(not value.isdecimal() for value in times):
            raise RuntimeError("audio timestamp format changed")
        lines.append(
            f"A{index}: runs.csv:{index + 1} run={row['run']} parity_run={row['parity_run']} "
            f"errors={row['errors']} end_us={' '.join(times)}"
        )
    result = subprocess.run(
        [sys.executable, "-I", "report.py"],
        cwd=audio,
        capture_output=True,
        text=True,
        timeout=10,
    )
    if result.returncode != 0 or result.stderr:
        raise RuntimeError("pinned audio report failed")
    output = result.stdout.strip().replace("\n", "; ")
    lines.append(f"A6: report.py stdout={output}")
    return "\n".join(lines)


def _gate(hdl):
    with tempfile.TemporaryDirectory(prefix="gate-trace-") as temporary:
        output = Path(temporary) / "gate.vvp"
        command = [
            "iverilog",
            "-g2012",
            "-I",
            str(hdl / "control"),
            "-s",
            "gate_trace",
            "-o",
            str(output),
            str(TRACE),
        ]
        command += [str(hdl / name) for name in GATE_SOURCES]
        compiled = subprocess.run(command, capture_output=True, text=True, timeout=30)
        if compiled.returncode != 0:
            raise RuntimeError(f"HDL compile failed: {compiled.stderr[-400:]}")
        result = subprocess.run(
            ["vvp", str(output)], capture_output=True, text=True, timeout=30
        )
        if result.returncode != 0 or result.stderr:
            raise RuntimeError(f"HDL simulation failed: {result.stderr[-400:]}")
    lines = result.stdout.strip().splitlines()
    if len(lines) != 7:
        raise RuntimeError("expected seven accepted-edge observations")
    for index, line in enumerate(lines, 1):
        match = EDGE.fullmatch(line)
        if (
            match is None
            or int(match.group(1)) != index
            or int(match.group(2)) != index
        ):
            raise RuntimeError(f"unexpected accepted-edge trace at E{index}")
    return "\n".join(
        f"{line.replace('E' + str(index) + ' ', 'E' + str(index) + ': ', 1)} "
        f"source=axi_packet_gate.v"
        for index, line in enumerate(lines, 1)
    )


def measure(case_id, fixtures):
    """Return deterministic, line-ID-tagged observations without interpretation."""
    preflight(case_id, fixtures)
    fixtures = Path(fixtures).resolve(strict=True)
    return (
        _audio(fixtures / "audio")
        if case_id == "audio"
        else _gate(fixtures / "uhd/fpga/usrp3/lib")
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=("audio", "gate"))
    parser.add_argument("--fixtures", required=True, type=Path)
    args = parser.parse_args()
    print(measure(args.case, args.fixtures))


if __name__ == "__main__":
    main()
