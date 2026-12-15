#!/usr/bin/env python3
"""Emit deterministic, matched agent-evaluation orders as CSV."""
import argparse
import csv
import hashlib
import random
import sys

PAIR = ('ABBA', 'BAAB')
WILLIAMS = ('ABDC', 'BCAD', 'CDBA', 'DACB')
THREE_CONDITION = ('ABC', 'ACB', 'BAC', 'BCA', 'CAB', 'CBA')


def schedule(tasks, blocks, design, seed=None):
    if not tasks or len(set(tasks)) != len(tasks):
        raise ValueError('Provide distinct nonempty task identifiers')
    if blocks < 1:
        raise ValueError('blocks must be positive')
    if design == 'randomized-block' and seed is None:
        raise ValueError('randomized-block requires an explicit seed')
    rows = {'pair': PAIR, 'williams': WILLIAMS,
            'three-condition': THREE_CONDITION}.get(design)
    if rows is None and design != 'randomized-block':
        raise ValueError(f'Unknown design: {design}')
    for task_index, task in enumerate(tasks):
        if not task:
            raise ValueError('Task identifiers cannot be empty')
        for block in range(blocks):
            if design == 'randomized-block':
                digest = hashlib.sha256(f'{seed}\0{task}\0{block}'.encode()).digest()
                order_list = list('ABCD')
                random.Random(int.from_bytes(digest, 'big')).shuffle(order_list)
                order = ''.join(order_list)
            else:
                order = rows[(task_index + block) % len(rows)]
            for position, condition in enumerate(order, 1):
                yield dict(task=task, block=block + 1, position=position,
                           condition=condition, order=order)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--design', choices=('pair', 'williams', 'three-condition',
                                            'randomized-block'), required=True)
    parser.add_argument('--blocks', type=int, required=True)
    parser.add_argument('--seed', type=int, help='Required for randomized-block')
    parser.add_argument('tasks', nargs='+', help='Stable task IDs in declared order')
    args = parser.parse_args(argv)
    try:
        rows = list(schedule(args.tasks, args.blocks, args.design, args.seed))
    except ValueError as error:
        parser.error(str(error))
    writer = csv.DictWriter(sys.stdout, fieldnames=('task','block','position','condition','order'))
    writer.writeheader()
    writer.writerows(rows)


if __name__ == '__main__':
    main()
