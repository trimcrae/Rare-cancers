"""Replay selected published contrasts and counts."""

from collections import Counter
from math import isclose

assert isclose(90.9 - 66, 24.9)  # Brown Table 2
assert round(100 * 35 / 76, 1) == 46.1  # Meis-Kindblom
# Jain Table 1, prior entries in order. A ever amputated, E unspecified excision.
assert Counter("EACAAAAWWAWAAA") == {"A": 9, "E": 1, "C": 1, "W": 3}
assert (4 + 3) / 10 == 0.7 and round(100 * 7 / 11, 1) == 63.6  # Stacchiotti 2013
assert 7000 / 100 / 35 == 2 and 35 / 7 == 5 and 8 * 10 == 80  # Zaki
