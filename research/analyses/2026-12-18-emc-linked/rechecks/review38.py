"""Run with a local copy of the PMC8274330.1 PDF. Markers are not patient counts."""

import hashlib
import sys
from collections import Counter

import fitz


def plotted_markers(path):
    with open(path, "rb") as f:
        data = f.read()
    assert (
        hashlib.sha256(data).hexdigest()
        == "92ad3197493c1d1d1425e570d9ddd766959c0b0c7b65e1261a04dbb9a6cf07bc"
    )
    with fitz.open(stream=data, filetype="pdf") as doc:
        fig2 = doc[5].get_drawings()
        # Printed 0–1 ticks. Each terminal plateau includes the 60 month tick.
        ticks = sorted(
            p["rect"].y0
            for p in fig2
            if p["type"] == "s"
            and 213.5 < p["rect"].x0 < 213.8
            and p["rect"].width < 3.1
            and 70 < p["rect"].y0 < 233
        )
        assert (
            len(ticks) == 11
            and abs(ticks[0] - 77.468) < 0.01
            and abs(ticks[-1] - 232.366) < 0.01
        ), ticks
        tails = [
            a["items"][-1]
            for a in fig2
            if a["rect"].width > 200 and a["rect"].y0 < 130 and a["color"]
        ]
        assert len(tails) == 2
        for (_, a, b), expected in zip(tails, [79.2, 90.7]):
            assert a.x < 439.274 < b.x and a.y == b.y
            assert (
                round(100 * (ticks[-1] - a.y) / (ticks[-1] - ticks[0]), 1) == expected
            )
            if expected == 79.2:
                assert (
                    min(
                        100 * (z - y) / (z - t)
                        for z in [ticks[-1] - 1, ticks[-1] + 1]
                        for y in [a.y - 1, a.y + 1]
                        for t in [ticks[0] - 1, ticks[0] + 1]
                    )
                    > 76.55
                )
        drawings = doc[3].get_drawings()
    # Panel a uses differently shaped filled symbols. Panel b uses black dots.
    upper = [
        d["rect"]
        for d in drawings
        if d["type"] == "f"
        and 60 < d["rect"].y1 < 235
        and d["rect"].x0 > 177
        and len(d["items"]) <= 6
        and d["rect"].width < 8
    ]
    lower = [
        d["rect"]
        for d in drawings
        if d["type"] == "f"
        and 300 < d["rect"].y1 < 555
        and len(d["items"]) == 6
        and sum(d["fill"]) == 0
    ]

    def group(r):
        return round(((r.x0 + r.x1) / 2 - 187.5) / 22)

    print(sorted(Counter(map(group, upper)).items()))
    print(Counter("HRR" if r.x0 < 300 else "CRR" for r in lower))
    # Pixel-independent PDF coordinates from the RSI 0 and 1 ticks.
    for markers, zero, one in [
        (upper, 232.723, 67.948),
        (lower, 549.037, 350.892),
        ([r for r in upper if group(r) == 2], 232.723, 67.948),
    ]:
        line = zero - 0.375 * (zero - one)
        counts = [
            sum(y(r) <= line for r in markers)
            for y in (lambda r: r.y1, lambda r: (r.y0 + r.y1) / 2, lambda r: r.y0)
        ]
        print(len(markers), counts, round(100 * counts[1] / len(markers), 1))
    assert (len(upper), len(lower)) == (215, 229)
    assert (
        sum([1, 19, 9, 1, 1, 5, 32, 7, 29, 2, 7, 2, 3, 88, 2, 6, 32, 32, 9, 24, 21])
        == 332
    )
    assert sum([349, 188, 148, 125, 140, 158, 72, 60]) == 1240


if __name__ == "__main__":
    plotted_markers(sys.argv[1])
