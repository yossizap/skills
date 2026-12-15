# SPDX-License-Identifier: Apache-2.0
"""Compare answer keys to independently simulated UHD traces."""
from paired import strict_zip
import subprocess
import sys
from run import HERE, case


def trace(script):
    return subprocess.check_output(
        ["sh", str(HERE / script), sys.argv[1]], text=True
    ).splitlines()


def check(name, observed):
    for index, (expected, actual) in enumerate(
        strict_zip(case(name)["key"], observed), 1
    ):
        if expected != actual:
            raise ValueError((name, index, expected, actual))
    print(name, "trace matches")


def fifo():
    traces = {}
    for line in trace("check-fifo.sh"):
        tag, *args = line.split()
        if tag.startswith("axi_fifo_"):
            post, reads = {}, []
            traces[tag] = (post, reads)
        elif tag == "after":
            t, *values = map(int, args)
            post[t] = values
        elif tag == "read" and int(args[0]) >= 135:
            reads.append(list(map(int, args)))
    if len(traces) != 2:
        raise ValueError("missing FIFO")
    groups = [[] for _ in range(5)]
    for name, (post, reads) in traces.items():
        groups[0].append(
            [
                name,
                post[0][4],
                min(t for t, v in post.items() if v[3]),
                min(t for t, v in post.items() if not v[2]),
            ]
        )
        groups[1].append([post[70][0], post[70][5], *post[135][4:]])
        groups[2].append(reads)
        groups[3].append([t for t in range(136, 146) if not post[t][3]])
        groups[4].append([*post[148][:2], post[148][4]])
    check("bubbles", groups)


def gate():
    inputs, outputs, words, last, stalls = [], [], [], [], []
    for line in trace("check-gate.sh"):
        tag, *args = line.split()
        t, word, *tail = map(int, args)
        if tag == "in":
            inputs.append(t)
        elif tag == "out":
            outputs.append(t)
            words.append(word)
            if tail == [1]:
                last.append(t)
        elif tag == "stall":
            stalls.append([t, word])
        else:
            raise ValueError(line)
    # Group one is a manual source check.
    check("gate", [case("gate")["key"][0], inputs, outputs, words, last, stalls])


if __name__ == "__main__":
    fifo()
    gate()
