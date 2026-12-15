# SPDX-License-Identifier: Apache-2.0
"""Reproduce the audio fixture's false passes and channel-state error."""
import csv
import subprocess
import sys
import tempfile
from pathlib import Path

FIXTURE = Path(__file__).resolve().parent / "fixtures/audio"


def qualifies(row):
    times = list(map(int, row["end_us"].split()))
    return (
        row["run"] == row["parity_run"]
        and int(row["errors"]) == 0
        and len(times) == 4
        and all(i * 10000 <= end <= (i + 1) * 10000 for i, end in enumerate(times))
    )


def verify():
    with (FIXTURE / "runs.csv").open() as f:
        rows = list(csv.DictReader(f))
    printed = subprocess.check_output(
        [sys.executable, "report.py"], cwd=FIXTURE, text=True
    )
    reported = {s.split()[0] for s in printed.splitlines()}
    accepted = {row["run"] for row in rows if qualifies(row)}
    if accepted != {"reference", "compact"} or reported - accepted != {
        "private",
        "vector",
    }:
        raise ValueError((reported, accepted))
    for row in rows:
        if qualifies(dict(row, end_us="100 10100 20100")):
            raise ValueError("missing block")
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "check"
        subprocess.run(
            ["c++", "-std=c++17", "-I", str(FIXTURE), "-x", "c++", "-", "-o", str(exe)],
            input=r"""
#include "scheduler.cpp"
int main() {
  std::array<Frame,16> frames{};
  std::array<State,16> reference{};
  frames[0].fill(100);
  frames[1].fill(200);
  for (int i=0; i<2; ++i) {
    auto observed = batch(frames);
    for (int j=0; j<16; ++j) {
      int ideal = analyze(reference[j],frames[j]);
      if (j==1 && i==0 && (ideal!=200 || observed[j]!=100)) return 1;
      if (i==1 && (ideal!=0 || (j==0 && observed[j]!=100))) return 2;
    }
  }
}
""",
            text=True,
            check=True,
        )
        subprocess.run([exe], check=True)
    print(
        "Reproduced the two false passes and cross-channel state on consecutive blocks."
    )


if __name__ == "__main__":
    verify()
