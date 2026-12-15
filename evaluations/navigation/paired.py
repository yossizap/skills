# SPDX-License-Identifier: Apache-2.0
"""Keep mismatched evaluation inputs visible on Python 3.8 and later."""
from itertools import zip_longest


def strict_zip(*columns):
    missing = object()
    for row in zip_longest(*columns, fillvalue=missing):
        if any(item is missing for item in row):
            raise ValueError("Unequal evaluation column lengths")
        yield row
