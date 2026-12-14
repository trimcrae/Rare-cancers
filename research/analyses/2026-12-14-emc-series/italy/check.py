"""Sensitivity analysis of Figure 4. Group counts only, no observed patient data."""

import hashlib
import json
import math
import sys
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path


@cache
def blocks(s, tied):
    res = set()
    for perm in set(permutations(s)):
        if "m" in s and "".join(ch for ch in perm if ch in "Mm").endswith("M"):
            continue
        for cuts in range(2 ** (len(s) - 1)) if tied else [2 ** (len(s) - 1) - 1]:
            block = [""]
            for k, ch in enumerate(perm):
                if k and cuts & (1 << (k - 1)):
                    block.append("")
                block[-1] += ch
            res.add(tuple("".join(sorted(x)) for x in block))
    return sorted(res)


@cache
def firsthalf(seq):
    n = 26
    s = F(1)
    for j, ev in enumerate(seq):
        d = sum(i.isupper() for i in ev)
        if d:
            s *= F(n - d, n)
            if 2 * s <= 1:
                return (j, 2 * s == 1)
        n -= len(ev)
    return (-1, False)


@cache
def medians_fit(z, late):
    # 4 deaths before year 6 in mixed, then 3 deaths with 7 at risk. Median at second such death.
    m = next(j for j in range(len(z)) if "".join(z[: j + 1]).count("M") >= 2)
    idx, half = firsthalf(
        ("LLO",) + (("MMm", "L") if late else ("LMMm",)) + ("O", "MM") + z
    )
    if idx == -1:
        return False
    idx -= 4 + int(late)
    assert idx >= 0
    # assignment of hypothetical integer months to distinct year-6 blocks
    for dates in combinations(range(66, 78), len(z)):
        if dates[m] != 73:
            continue
        if not half and dates[idx] == 76:
            return True
        if half:
            after = next(
                (dates[i] for i in range(idx + 1, len(z)) if "M" in z[i]), None
            )
            if after and dates[idx] + after == 152:
                return True
            if not after and 83 <= 152 - dates[idx] < 90:
                return True
    return False


# Adapted from 2026-12-13-emc-trials/italy/replay.py, caching the two periods
# independently because the year-six risk set is fixed under this model.
@cache
def score(blocks, start, end):
    """Three-group log-rank. Use two independent score entries and the finite-population
    covariance for tied failures. The chi-square tail with two degrees is exp(-x/2).
    """
    n = list(start)
    s = t = xx = yy = xy = 0.0
    for block in blocks:
        N = sum(n)
        d = sum(block.count(i) for i in "LMO")
        if d and N > 1:
            p, q = n[0] / N, n[1] / N
            s += block.count("L") - p * d
            t += block.count("M") - q * d
            c = d * (N - d) / (N - 1)
            xx += c * p * (1 - p)
            yy += c * q * (1 - q)
            xy -= c * p * q
        for i, ch in enumerate("LMO"):
            n[i] -= block.lower().count(ch.lower())
        assert min(n) >= 0

    assert tuple(n) == end
    return s, t, xx, yy, xy


def probability(early, late):
    a, b, c, d, e = score(early, (10, 12, 4), (7, 7, 2))
    f, g, h, i, j = score(late, (7, 7, 2), (0, 0, 0))
    s, t, xx, yy, xy = a + f, b + g, c + h, d + i, e + j
    return math.exp(
        -0.5 * (s * s * yy + t * t * xx - 2 * s * t * xy) / (xx * yy - xy * xy)
    )


def enumerate_patterns(tied):
    counts = Counter()
    early = [
        (x + y + ("O",) + m4, y[-1] == "L")
        for x, y, m4 in product(*[blocks(s, tied) for s in ("LLO", "LMMm", "MM")])
    ]
    for rep in combinations_with_replacement("abcd", 3):
        a, b, d, e = ["l" * (1 + rep.count(k)) for k in "abcd"]
        tail = ("O", "O", "M", b, "m", d, "M", e)
        year6 = blocks("MMMm" + a, tied)
        counts["total"] += len(early) * len(year6)
        for z in year6:
            later = z + tail
            for pre, late in early:
                if round(probability(pre, later), 3) != 0.137:
                    continue
                counts["P"] += 1
                # The only distinction before year 6 for pooled survival is
                # whether the last lung death follows the mixed censor in year 2.
                if medians_fit(z, late):
                    counts[7 - len(a)] += 1
    return dict(counts)


def example():
    # Invented months for the first matching pattern. Test all medians
    # directly, independently of the fast enumeration above.
    events = "LOLMMLmOMMlllMMMmOOMllmlMl"
    months = (
        10,
        11,
        12,
        20,
        21,
        22,
        23,
        37,
        47,
        48,
        67,
        68,
        69,
        72,
        73,
        76,
        77,
        87,
        96,
        132,
        143,
        144,
        156,
        168,
        180,
        240,
    )
    assert len(events) == len(months) == 26
    assert [(t + 6) // 12 for t in months] == [1] * 3 + [2] * 4 + [3, 4, 4] + [
        6
    ] * 7 + [7, 8, 11, 12, 12, 13, 14, 15, 20]
    for group, expected in [("L", None), ("M", 73), ("O", 62), ("LMO", 76)]:
        data = [
            (t, e) for t, e in zip(months, events, strict=True) if e.upper() in group
        ]
        n = len(data)
        surv = F(1)
        flat = None
        median = None
        for t, e in data:
            if e.isupper():
                surv *= F(n - 1, n)
                if 2 * surv < 1:
                    median = (flat + t) / 2 if flat else t
                    break
                if 2 * surv == 1:
                    flat = t
            n -= 1
        assert median == expected
    assert abs(probability(events[:10], events[10:]) - 0.137191261625) < 1e-10


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    if len(sys.argv) > 1:
        for key, item in json.loads(
            Path(__file__).with_name("sources.json").read_text()
        ).items():
            data = (Path(sys.argv[1]) / key).read_bytes()
            assert hashlib.sha256(data).hexdigest() == item["sha256"], key
    example()
    point = 0.7
    halfwidth = 1.96 * math.sqrt(3 / (10 * 7)) / abs(math.log(point))
    ci = [round(100 * point ** math.exp(x), 1) for x in (halfwidth, -halfwidth)]
    print("Lung-only conditional log-log limits (%)", ci)
    distinct = enumerate_patterns(False)
    ties = enumerate_patterns(True)
    print(
        "Patterns, P matches, then joint matches keyed by lung risk count",
        distinct,
        ties,
    )
    assert ci == [32.9, 89.2]
    assert ties == {"total": 2112000, "P": 17504, 3: 32, 4: 448}
    assert distinct == {"total": 3780, "P": 17, 4: 4}


if __name__ == "__main__":
    main()
