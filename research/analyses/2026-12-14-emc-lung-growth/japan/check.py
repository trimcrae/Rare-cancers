"""Recheck plot centers, interval changes and ordering in Morioka Figure 2."""

import csv
import hashlib
import sys
from itertools import pairwise, product
from pathlib import Path

BASE = Path(__file__).resolve().parent


def points(kind):
    with (BASE / "points.csv").open() as f:
        return [
            (int(x["x"]), int(x["y"])) for x in csv.DictReader(f) if x["kind"] == kind
        ]


def check_ink(path, scans, doses):
    from PIL import Image

    assert hashlib.sha256(path.read_bytes()).hexdigest() == (
        "595a1ce9d1d0ddb873d2a63f2e507af3f188632f11605e0093a2e553b308edc5"
    )
    image = Image.open(path).convert("L")
    assert image.size == (775, 574)
    # Highest column of dark ink in a local crop of the diamond.
    for x, y in scans:
        heights = {}
        for u in range(x - 7, x + 8):
            occupied = [v for v in range(y - 7, y + 8) if image.getpixel((u, v)) < 90]
            if occupied:
                heights[u] = (len(occupied), (min(occupied) + max(occupied)) / 2)
        h = max(n for n, center in heights.values())
        assert h >= 9 and all(
            abs(u - x) <= 1 and abs(center - y) <= 1
            for u, (n, center) in heights.items()
            if n == h
        )
    # All isolated downward triangles in the strip below the chart.
    xs = [
        x
        for x in range(53, 682)
        if any(image.getpixel((x, y)) < 90 for y in range(237, 246))
    ]
    runs = []
    for x in xs:
        if not runs or x > runs[-1][-1] + 1:
            runs.append([])
        runs[-1].append(x)
    assert len(runs) == 8
    for run, (x, _) in zip(runs, doses, strict=True):
        assert 10 <= len(run) <= 16 and abs((run[0] + run[-1]) / 2 - x) <= 1
    print("Figure 2 hash, diamond centers and eight administration markers verified.")


def elapsed(x):
    return (x - 51) * 9 / (677 - 51)


def diameter(y):
    return 20 + (249 - y) * 40 / (249 - 129)


def interval(a, b):
    # Enumerate both extrema of every independently displaced point and tick.
    x0, y0 = a
    x1, y1 = b
    values = []
    for px, py, qx, qy in product([-2, 2], repeat=4):
        for tx, ty, ux, uy in product([-1, 1], repeat=4):
            months = (x1 + qx - x0 - px) * 9 / (677 + ux - 51 - tx)
            change = (y0 + py - y1 - qy) * 40 / (249 + ty - 129 - uy)
            assert months > 0
            values.append((change, change / months))
    d = diameter(y1) - diameter(y0)
    rate = d / (elapsed(x1) - elapsed(x0))
    return [
        d,
        min(row[0] for row in values),
        max(row[0] for row in values),
        rate,
        min(row[1] for row in values),
        max(row[1] for row in values),
    ]


def main():
    scans, doses = points("scan"), points("dose")
    assert len(scans) == len(doses) == 8
    assert all(b[0] > a[0] + 4 for pairs in [scans, doses] for a, b in pairwise(pairs))
    if len(sys.argv) > 1:
        check_ink(Path(sys.argv[1]), scans, doses)
    # Compare with Table 1 and the first two captioned follow-up scans.
    for idx, t, change in [(0, 0, 0), (4, 4, -0.27), (7, 9.2, 0.50)]:
        x, y = scans[idx]
        assert abs(elapsed(x) - t) < 0.1 and abs(diameter(y) - 38.4 * (1 + change)) < 1
    # Earliest, low and next estimates each separated from adjacent dose symbols.
    for idx, n in [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (7, 8)]:
        x = scans[idx][0]
        assert all(abs(x - u) > 4 for u, v in doses)
        assert sum(u < x for u, v in doses) == n
    # The sixth and last administration symbols bracket scan 6, but scan 6
    # nearly coincides with the seventh symbol, whose order is unresolved.
    assert doses[5][0] + 4 < scans[6][0] < doses[7][0] - 4
    # Equivalently, every reading puts the first increase from the low
    # below both RECIST progression thresholds for summed target diameters.
    assert interval(scans[4], scans[5])[2] < 5
    assert (
        max(
            (2 * z - t - a) / (2 * z - t - b)
            for z, t, a, b in product([248, 250], [128, 130], [215, 219], [222, 226])
        )
        < 1.20
    )
    print("Months and sum in mm from plotted positions")
    for i, (x, y) in enumerate(scans):
        print(i, f"{elapsed(x):.2f} {diameter(y):.1f}")
    print("From to, change (min max), mm/month (min max)")
    for a, b in [*zip(range(7), range(1, 8)), (0, 2), (0, 4), (4, 6), (4, 7)]:
        d, lo, hi, rate, rlo, rhi = interval(scans[a], scans[b])
        if (a, b) in [(0, 1), (2, 3)]:
            assert lo <= 0 <= hi
        elif b <= 4:
            assert hi < 0
        else:
            assert lo > 0
        print(a, b, f"{d:.2f} ({lo:.2f} {hi:.2f}) {rate:.2f} ({rlo:.2f} {rhi:.2f})")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    main()
