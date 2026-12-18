"""Reproduce supporting source comparisons for guideline 95."""

from math import comb


def local_events(k):
    return comb(27, k) * comb(46, 22 - k)


assert (
    round(
        sum(local_events(k) for k in range(23) if local_events(k) <= local_events(9))
        / comb(73, 22),
        3,
    )
    == 0.792
)
assert [
    round(100 * a / n)
    for a, n in [(9, 22), (18, 51), (4, 22), (9, 26), (6, 26), (5, 26)]
] == [41, 35, 18, 35, 23, 19]
assert 18 + 2 + 1 == 24 - 3 and 18 - (26 - 23) == 15
assert round(4.6 - 1.6, 1) == 3.0
