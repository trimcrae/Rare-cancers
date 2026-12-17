"""Integer fixed-margin sum, including a split search for sparse 2 x K tables."""

from bisect import bisect_right
from collections import defaultdict
from itertools import accumulate
from math import comb, factorial, log, pi, prod


def frequency(table):
    """Mehta and Patel, Exact Tests, equations 10.5–10.6."""
    rows = [sum(row) for row in table]
    cols = list(map(sum, zip(*table, strict=True)))
    r, c, n = len(rows), len(cols), sum(rows)
    q = prod(map(factorial, rows + cols)) / (
        factorial(n) * prod(factorial(x) for row in table for x in row)
    )
    gamma_sq = (
        (2 * pi) ** ((r - 1) * (c - 1))
        * prod(rows) ** (c - 1)
        * prod(cols) ** (r - 1)
        / n ** (r * c - 1)
    )
    return -2 * log(q) - log(gamma_sq), q


def two_rows(a, b):
    """Sum each equally or less likely table, comparing integer masses without epsilon."""
    columns = [x + y for x, y in zip(a, b, strict=True) if x + y]
    total = min(sum(a), sum(b))
    limit = prod(comb(x + y, y) for x, y in zip(a, b, strict=True))
    den = comb(sum(columns), total)

    def partial(cols, k, weight=1):
        if not cols:
            yield total - k, weight
            return
        for u in range(min(k, cols[0]) + 1):
            yield from partial(cols[1:], k - u, weight * comb(cols[0], u))

    # Pair opposite subtotals. For each left mass w, accept right masses <= limit/w.
    groups = defaultdict(list)
    order = sorted(columns, reverse=True)
    for count, w in partial(order[1::2], total):
        groups[count].append(w)
    index = {}
    for k, items in groups.items():
        items.sort()
        index[k] = items, list(accumulate(items, initial=0))
    num = check = 0
    for k, w in partial(order[::2], total):
        if total - k in index:
            items, cumulative = index[total - k]
            num += w * cumulative[bisect_right(items, limit // w)]
            check += w * cumulative[-1]
    assert check == den
    return num / den
