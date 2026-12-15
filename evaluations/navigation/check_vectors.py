# SPDX-License-Identifier: Apache-2.0
"""Cross-check expected rows with actual UHD modules under Icarus."""
from paired import strict_zip
import subprocess, sys, tempfile
from pathlib import Path
from vectors import vectors


def verify(src):
    lib = src / "fpga/usrp3/lib"
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            [
                "iverilog",
                "-g2012",
                "-s",
                "check",
                "-o",
                Path(tmp) / "sim",
                Path(__file__).parent / "implementation/check.sv",
                lib / "fifo/axi_fifo_flop2.v",
                *[lib / "dsp" / f for f in ["sign_extend.v", "acc.v", "round.v"]],
            ],
            check=True,
        )
        subprocess.run(
            [
                "iverilog",
                "-g2012",
                "-s",
                "stretch",
                "-I",
                lib / "control",
                "-o",
                Path(tmp) / "second",
                Path(__file__).parent / "implementation/stretch.sv",
                lib / "control/ram_2port.v",
                *[
                    lib / "fifo" / f
                    for f in ["axi_packet_gate.v", "axi_fifo.v", "axi_fifo_flop2.v"]
                ],
                *[
                    lib / "dsp" / f
                    for f in [
                        "sign_extend.v",
                        "cic_interp.v",
                        "cic_int_shifter.v",
                        "cic_decim.v",
                        "cic_dec_shifter.v",
                    ]
                ],
            ],
            check=True,
        )
        for name in [
            "interpolate",
            "decimate",
            "rollback",
            "extend",
            "integrate",
            "tandem",
            "fork",
            "quantize",
            "public-fork",
            "public-decimate",
            "public-extend",
        ]:
            label = name
            if name.startswith("public-"):
                from repair import examples

                name = name[len("public-") :]
                inp, expected = examples(name)
            else:
                inp, expected = vectors(name)
            extra = name in ("interpolate", "decimate", "rollback")
            if name == "extend":
                inp = [[0, 0, x] for x in inp]
                expected = [[x] for x in expected]
            (Path(tmp) / "rows").write_text(
                "".join(
                    " ".join(map(str, row + [0] * (5 - len(row)))) + "\n" for row in inp
                )
            )
            lines = subprocess.check_output(
                ["vvp", "second" if extra else "sim", "+" + name], cwd=tmp, text=True
            ).splitlines()
            for i, (line, want) in enumerate(strict_zip(lines, expected)):
                if list(map(int, line.split())) != want:
                    raise ValueError(name, i, line, want)
            print(label, len(lines), "matched")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
