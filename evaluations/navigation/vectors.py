# SPDX-License-Identifier: Apache-2.0
"""Hidden vectors for implementation tasks. No candidate code is imported."""
import itertools
import random


def queues(fork, seed=2671):
    rng = random.Random(seed)
    left, right = [], []
    rows = []
    expected = []
    pending = None
    for i in range(768):
        clear = int(i in (4, 17, 18, 377, 619))
        if pending is None and i < 750 and (i < 45 or rng.randrange(5)):
            pending = rng.randrange(256)
        valid = int(pending is not None)
        byte = pending if valid else rng.randrange(256)
        a, b = (
            (int(i >= 8), int(i >= 15))
            if i < 29
            else (rng.randrange(2), rng.randrange(2))
        )
        if i >= 750:
            a = b = 1
        ready = int(len(left) < 2 and (not fork or len(right) < 2))
        push = ready * valid
        pop = int(bool(left) and (a if fork else len(right) < 2))
        drain = int(bool(right) and b)
        rows.append([clear, valid, byte] + ([a, b] if fork else [b]))
        out = right.pop(0) if drain else -1
        mid = left.pop(0) if pop else -1
        if push:
            left.append(byte)
            pending = None
        if fork and push:
            right.append(byte)
        if not fork and pop:
            right.append(mid)
        if clear:
            left.clear()
            right.clear()
        if fork:
            expected.append([push, mid, out, 2 - len(left), 2 - len(right)])
        else:
            expected.append(
                [ready, pop, out, len(left) + len(right), right[0] if right else -1]
            )
    assert not left and not right
    return rows, expected


def rounded(x, n, width, nearest, trunc, zero):
    step = 1 << (width - n)
    signed = x if x < 1 << (width - 1) else x - (1 << width)
    q, r = divmod(signed, step)
    if nearest:
        if r * 2 >= step and (step == 2 or q != (1 << (n - 1)) - 1):
            q += 1
    elif zero and not trunc and signed < 0 and r:
        q += 1
    return [q % (1 << n), (signed - q * step) % (2 * step)]


def vectors(name):
    if name == "interpolate":
        return interpolate()
    if name == "decimate":
        return decimate()
    if name == "rollback":
        return rollback()
    if name == "beat":
        rows = [list(row) for row in itertools.product((0, 1), (1, 0), (0, 255, 7, 7))]
        return rows, [b for v, r, b in rows if v and r]
    if name == "extend":
        return list(range(256)), [i if i < 128 else i + 8192 - 256 for i in range(256)]
    if name in ("fork", "tandem"):
        return queues(name == "fork")
    if name == "quantize":
        rows = [
            [x, n, a, b, c]
            for n in range(2, 9)
            for a, b, c in itertools.product((0, 1), repeat=3)
            for x in range(512)
        ]
        return rows, [rounded(x, n, 9, a, b, c) for x, n, a, b, c in rows]
    if name != "integrate":
        raise KeyError(name)
    rows = (
        [[1, 1, 127]]
        + [[0, 1, 127]] * 18
        + [[1, 0, 42], [1, 1, 128]]
        + [[0, 1, 128]] * 17
    )
    rng = random.Random(501)
    rows.extend(
        [
            [int(rng.randrange(29) == 0), rng.randrange(2), rng.randrange(256)]
            for _ in range(730)
        ]
    )
    acc = reg = 0
    expected = []
    for clear, en, byte in rows:
        if en:
            reg = rounded(acc, 6, 11, 1, 0, 0)[0]
        if clear:
            acc = 0
        if en:
            acc = (acc + (byte if byte < 128 else byte - 256)) % 2048
        expected.append([acc, *rounded(acc, 6, 11, 1, 0, 0), reg])
    return rows, expected


def decimate(seed=331):
    rng = random.Random(seed)
    inputs = []
    outputs = []
    mask = (1 << 40) - 1
    acc = [0] * 4
    comb = [0] * 4
    delay = [0] * 4
    sample = 0
    for i in range(2048):
        rate = 1 + i // 16
        reset = int(i % 41 == 17)
        enabled = int(i % 257 != 234)
        take = int(rng.randrange(8) > 0)
        emit = int(i % 3 == 0 or rng.randrange(5) == 2)
        x = rng.randrange(4096)
        inputs.append([reset, enabled, rate, take, emit, x])
        shift = (rate**4 - 1).bit_length()
        out = (comb[-1] >> shift) & 4095
        if not enabled:
            sample = 0
            acc = [0] * 4
            comb = [0] * 4
            delay = [0] * 4
        else:
            if emit:
                new = [sample] + comb[:-1]
                sample = acc[-1]
                comb = [(a - b) & mask for a, b in zip(new, delay)]
                delay = new
            if take:
                signed = x if x < 2048 else x - 4096
                acc = [(a + b) & mask for a, b in zip(acc, [signed] + acc)]
        outputs.append([out, sample, comb[-1]])
    return inputs, outputs


def rollback():
    rng = random.Random(529)
    rows = []
    expected = []
    memory = [None] * 16
    queue, pipe = [], []
    full = False
    empty = True
    front = write = read = 0
    output = ram = pending = None
    remaining = 0
    for i in range(1024):
        clear = int(i in (1, 18, 95, 218, 555, 891))
        ready = int(i % 39 > 10 and rng.randrange(5) != 0)
        if pending is None and rng.randrange(8) > 0:
            if remaining == 0:
                remaining = rng.choice([1, 1, 1, 2, 3, 4, 6])
            pending = (
                rng.randrange(256),
                int(remaining == 1),
                int(rng.randrange(7) == 0),
            )
        byte, last, error = pending or (0, 0, 0)
        valid = int(pending is not None)
        rows.append([clear, valid, byte, last, error, ready])
        accept = int(not full and len(queue) < 2)
        result = [accept, *(output or (-1, -1))]
        send = valid and accept
        replace = ready or output is None
        advance = replace or ram is None
        fetch = bool(advance and not empty and pipe)
        if replace:
            output = ram
        if advance:
            ram = memory[read] if fetch else None
        move = queue and len(pipe) < 2
        if fetch and pipe[0] == read:
            pipe.pop(0)
        if move:
            pipe.append(queue.pop(0))
        if send and last and not error:
            queue.append(write)
        if send:
            memory[write] = (byte, last)
            pending = None
            remaining -= 1
        if send and not fetch:
            full = write == (read - 1) % 16 or full
            if write != (read + 1) % 16:
                empty = False
        if fetch and not send:
            empty = write == (read + 1) % 16 or empty
            if write != (read - 1) % 16:
                full = False
        if fetch:
            read = (read + 1) % 16
        if send:
            write = front if last and error else (write + 1) % 16
            if last:
                front = write
        if clear:
            full = False
            empty = True
            queue, pipe = [], []
            ram = output = pending = None
            remaining = front = write = read = 0
        expected.append(result + [write, read])
    return rows, expected


def interpolate():
    rng = random.Random(744)
    inputs = []
    outputs = []
    mask = (1 << 31) - 1
    acc = [0] * 4
    comb = [0] * 4
    delay = [0] * 4
    for i in range(2048):
        rate = 1 + i // 16
        reset = int(i % 509 == 44)
        enabled = int(i % 257 != 113)
        take = int(i % 3 == 0 or rng.randrange(6) == 1)
        emit = int(rng.randrange(8) > 0)
        x = rng.randrange(1024)
        inputs.append([reset, enabled, rate, take, emit, x])
        shift = (rate**3 - 1).bit_length()
        out = (acc[-1] >> shift) & 1023
        if reset or not enabled:
            acc = [0] * 4
            comb = [0] * 4
            delay = [0] * 4
        else:
            if emit:
                acc = [
                    (a + b) & mask for a, b in zip(acc, [comb[-1] if take else 0] + acc)
                ]
            if take:
                signed = x if x < 512 else x - 1024
                new = [signed] + comb[:-1]
                comb = [(a - b) & mask for a, b in zip(new, delay)]
                delay = new
        outputs.append([out, acc[0], comb[-1]])
    return inputs, outputs
