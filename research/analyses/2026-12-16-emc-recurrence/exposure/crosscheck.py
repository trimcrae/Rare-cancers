"""Independent AI check based only on the two original JPEGs and their axes.

Assume an ordinary unweighted Kaplan-Meier (KM) plot, declines as events, ticks as
censoring, a closed cohort and complete visual accounting. The unit-jump scenario
is not unique without those assumptions. No subject-level event dates inferred.
Pass a directory containing fig1.jpg and fig2.jpg for a pixel check with Pillow.
"""

import hashlib
import sys
from fractions import Fraction as F
from pathlib import Path

# Ordinate centers at 100%, 0%, and successive post-step levels, from top.
# Final 0 coincides with the baseline in fig1. Censor marks are recorded as
# counts BEFORE each drop plus the terminal count after the final drop.
Y = [
    (81.5, 439.5, [114.5, 146.5, 179.5, 211.5, 249.5, 287.5, 325.5, 363.5, 439.5]),
    (67, 454, [102, 137.5, 182.5]),
]
C = [[0, 0, 0, 0, 1, 0, 0, 0, 1, 0], [0, 0, 2, 6]]
X = [
    (
        141.5,
        731.5,
        1500,
        [158.5, 163.5, 182.5, 204.5, 351.5, 417.5, 422.5, 515.5, 632.5],
    ),
    (118, 757, 2000, [183.5, 199, 386]),
]
TICKS = [[318.5, 593.5], [216.5, 261.5, 434, 485, 520.5, 605, 667.5, 687]]
SHA = [
    "039dd78743c5463e262086f5f411fda9e195834f41de2d668f17f18afde1976e",
    "9670b928f8118f0244113084933b7c2e39d15161d46456a92cdf95cbe2fb5815",
]


def extract(path, i):
    from PIL import Image

    f = path / f"fig{i + 1}.jpg"
    assert hashlib.sha256(f.read_bytes()).hexdigest() == SHA[i]
    img = Image.open(f).convert("L")
    top, base, levels = Y[i]
    left, right, _, steps = X[i]

    def ink(x, y):
        return img.getpixel((int(x), int(y))) < 128

    # Measure vertical drop centers from horizontal cross sections at mid-height.
    for a, b, x in zip([top, *levels[:-1]], levels, steps, strict=True):
        mid = (a + b) / 2
        line = [q for q in range(int(x) - 5, int(x) + 6) if ink(q, mid)]
        assert len(line) in (6, 7) and abs((line[0] + line[-1]) / 2 - x) <= 0.5
    # Horizontal centerlines. Two short connecting steps are less than a line
    # width apart, so use the full-width overlap of the two vertical strokes.
    for a, b, y in zip([left, *steps], [*steps, right], [top, *levels], strict=True):
        if b - a < 7:
            segment = [
                q
                for q in range(int(y) - 6, int(y) + 7)
                if ink(a - 2, q) and ink(b + 2, q)
            ]
        else:
            segment = [q for q in range(int(y) - 6, int(y) + 7) if ink((a + b) / 2, q)]
        assert 6 <= len(segment) <= 7 and abs((segment[0] + segment[-1]) / 2 - y) <= 0.5
    # Threshold runs of 8–15 pixels distinguish short ticks from flat lines and drops.
    marks = []
    for x in range(int(left) + 6, min(661, int(right)) if i == 0 else int(right)):
        longest = current = 0
        for y in range(int(top) - 4, int(base) - 4):
            current = current + 1 if ink(x, y) else 0
            longest = max(longest, current)
        if 8 <= longest <= 15:
            if not marks or x != marks[-1][-1] + 1:
                marks.append([])
            marks[-1].append(x)
    mid = [(r[0] + r[-1]) / 2 for r in marks if len(r) >= 4]
    assert len(mid) == len(TICKS[i]) and all(
        abs(a - b) <= 1 for a, b in zip(mid, TICKS[i], strict=True)
    ), mid


def matches(i, n, px=1, stack=False):
    # Every allowed event multiplicity and censor multiplicity at the plotted
    # locations. No unmarked censoring. Returns feasible total event counts.
    top, base, levels = Y[i]
    states = {(n, F(1), 0)}
    for j, y in enumerate(levels):
        possible = set()
        for remaining, p, failures in states:
            ticks = C[i][j]
            removals = range(ticks, remaining) if stack and ticks else [ticks]
            for z in removals:
                risk = remaining - z
                if risk < 1:
                    continue
                for d in range(1, risk + 1) if stack else [1]:
                    q = p * F(risk - d, risk)
                    if abs(base - (base - top) * float(q) - y) <= px:
                        possible.add((risk - d, q, failures + d))
        states = possible
    return sorted(
        {
            f
            for nleft, _, f in states
            if nleft == C[i][-1] or (stack and C[i][-1] and nleft >= C[i][-1])
        }
    )


def main():
    for i in (0, 1):
        if len(sys.argv) > 1:
            extract(Path(sys.argv[1]), i)
        left, right, days, steps = X[i]
        top, base, levels = Y[i]
        assert [
            sum(a < t < b for t in TICKS[i])
            for a, b in zip([left, *steps], [*steps, right], strict=True)
        ] == C[i]
        e = len(steps)
        n = e + sum(C[i])
        assert n == 11 and matches(i, n) == [e]
        entry = [r for r in range(1, 45) if matches(i, r)]
        assert entry == [n]
        # Counterexamples by scaling every event and censor count equally.
        for k in (2, 3, 4):
            assert k * e in matches(i, k * n, stack=True)
        print("Figure", i + 1, "unit jumps: n", n, "events", e, "ticks", sum(C[i]))
        for tol in (1, 2):
            feasible = {
                k: test for k in range(1, 34) if (test := matches(i, k, tol, True))
            }
            print("Allow ties, no invisible losses, n<=33, pixels", tol, feasible)
        half = [x for x, y in zip(steps, levels, strict=True) if y >= (top + base) / 2]
        print(
            "Approx median days",
            round((half[0] - left) * days / (right - left)) if half else "not reached",
        )


if __name__ == "__main__":
    main()
