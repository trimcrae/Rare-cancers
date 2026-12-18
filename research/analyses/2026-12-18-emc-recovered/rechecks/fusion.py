"""Recheck aggregate reporting arithmetic only."""

from math import floor

assert [
    floor(100 * a / b + 0.5) for a, b in [(40, 83), (23, 40), (35, 76), (4, 22)]
] == [48, 58, 46, 18]
assert 137 + 113 == 250 and 244 + 8 == 252
assert 46 - 1 + 3 == 48
assert 263 - 1 + 21 * 3 == 325 == 108 * 3 + 1
assert 421 - 1 == 140 * 3
assert [
    round(100 * a / b, 1)
    for a, b in [(69, 264), (86, 264), (94, 263), (47, 258), (43, 256), (53, 259)]
] == [26.1, 32.6, 35.7, 18.2, 16.8, 20.5]
assert round(246 / 560 - 64 / 160, 3) == 0.039
assert [((n - 50) // 10) + 1 for n in (656, 592, 526, 706)] == [61, 55, 48, 66]
assert [round(k / 30, 3) for k in (0, 7, 8, 11)] == [0, 0.233, 0.267, 0.367]
assert 175 - 161 == 14
assert [round(0.028 * k, 2) for k in (50, 160, 95, 75)] == [1.40, 4.48, 2.66, 2.10]
