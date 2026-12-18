"""Aggregate reporting checks only. Optional positional argument is the public preprint cache."""

import csv
import sys
from pathlib import Path

assert (87 + 19 - 93, 190 - 93, 183 - 47) == (13, 97, 136)
assert round((46 * 12 / 15 + 9) * 100 / 58, 1) == 79.0
assert [round(100 * k / n, 1) for k, n in [(87, 190), (88, 266), (87, 342)]] == [
    45.8,
    33.1,
    25.4,
]
p, z, n = 87 / 190, 1.96, 190
assert [
    round(
        100
        * (p + z * z / (2 * n) + s * z * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5)
        / (1 + z * z / n),
        1,
    )
    for s in [-1, 1]
] == [38.9, 52.9]
assert 4 + 16 + 2 == 22 and 23 - 1 == 22
if len(sys.argv) > 1:
    for i in range(258, 262):
        with (Path(sys.argv[1]) / f"{i}-s1").open() as f:
            assert [
                len(r)
                for r in csv.reader(line for line in f if not line.startswith("#"))
            ] == [17] * 783
