"""Can the median come from another plotted event? Independent image and estimator checks."""

import csv
import hashlib
import json
import sys
from fractions import Fraction
from itertools import pairwise, product
from pathlib import Path

# x=0, x=25, centers of first and last bars, EMC color key (x,y)
spec = {
    "pressfig": (28, 1272, 9, 744, 990, 559),
    "figure": (17, 756, 5, 442, 589, 332),
    "trial.pdf": (36, 997, 30, 597, 782, 455),
}
here = Path(__file__).resolve().parent


def extract(a, key, tol):
    import numpy as np

    z, end, top, bot, kx, ky = spec[key]
    w = (end - z) / 25
    blue = np.median(a[ky - 1 : ky + 2, kx - 1 : kx + 2], axis=(0, 1))
    result = []
    for i, y in enumerate(np.linspace(top, bot, 49).round().astype(int)):
        line = np.median(a[y - 1 : y + 2, :], axis=0)
        ref = np.median(line[z + 4 : z + 9], axis=0)
        # Use interior colors. Exclude the legend in the lower right.
        hi = end if i < 30 else z + round(w * 16)
        matches = np.max(abs(line[z:hi] - ref), axis=1) <= tol
        # Require a contiguous run of at least five matched columns
        # ending before the star. Do not bridge the vertical reference line.
        lengths = np.convolve(matches.astype(int), np.ones(5, dtype=int), "valid")
        x = int(np.flatnonzero(lengths == 5)[-1]) + z + 4
        xedge = x + 0.5
        emc = int(np.max(abs(ref - blue)) < 28)
        result.append(
            (key, i + 1, int(y), x, emc, round((xedge - z) * 25 / (end - z), 4))
        )
    return result


arrows = {1, 2, 4, 5, 8, 12, 14, 15, 16, 17, 27, 29}
stars = {1, 7, 9, 10, 16, 17}
markers = {4, 8, 9, 14}
header = (
    "source",
    "tolerance",
    "rank",
    "center_y",
    "last_x",
    "emc",
    "arrow",
    "star",
    "months",
)


def read_images(raw):
    import numpy as np
    import pymupdf
    from PIL import Image

    with pymupdf.open(raw / "trial.pdf") as doc:
        p = pymupdf.Pixmap(doc, doc[5].get_images()[1][0])
        a = (
            np.frombuffer(p.samples, dtype=np.uint8)
            .reshape(p.height, p.width, 3)
            .astype(int)
        )
    rows = []
    for key in spec:
        if key == "trial.pdf":
            x = a
        else:
            with Image.open(raw / key) as im:
                x = np.array(im).astype(int)
        for tol in (32, 48, 64):
            vals = extract(x, key, tol)
            assert {r[1] for r in vals if r[4]} == markers
            assert all(u[5] + 0.06 >= v[5] for u, v in pairwise(vals))
            for k, i, y, bar, emc, t in vals:
                rows.append(
                    (k, tol, i, y, bar, emc, int(i in arrows), int(i in stars), t)
                )
    return rows


def plateau():
    possible = set()
    for n in range(1, 12):
        for order in product([False, True], repeat=n):
            s = Fraction(1)
            matched = False
            for i, ev in enumerate(order):
                if ev:
                    s *= Fraction(n - i - 1, n - i)
                if Fraction(725, 1000) <= s <= Fraction(735, 1000):
                    matched = True
                    possible.add((n, s))
                if matched:
                    assert s != Fraction(1, 2)
    assert possible == {(n, Fraction(35, 48)) for n in range(8, 12)} | {
        (11, Fraction(8, 11))
    }
    print("4094 possible histories. No exact half plateau after 73%.")


def test_plot(rows):
    assert len(rows) == 441
    allsets = []
    for key, (z, end, *_) in spec.items():
        for tol in (32, 48, 64):
            data = [r for r in rows if r[:2] == (key, tol)]
            assert [r[2] for r in data] == list(range(1, 50))
            for col, target in [(5, markers), (6, arrows), (7, stars)]:
                assert {r[2] for r in data if r[col]} == target
            assert stars & markers == {9} and 9 not in arrows
            intervals = {}
            for r in data:
                x = r[4] + 0.5
                assert abs(25 * (x - z) / (end - z) - r[-1]) < 0.000051
                times = [
                    25 * (x + i - z - j) / (end + k - z - j)
                    for i, j, k in product((-3, 3), repeat=3)
                ]
                intervals[r[2]] = min(times), max(times)
            near = {
                i for i, (lo, hi) in intervals.items() if lo <= 15.55 and hi >= 15.45
            }
            assert near == {9}
            assert round(data[8][-1], 1) == 15.5
            assert all(
                not (intervals[i][0] <= 11.75 and intervals[i][1] >= 11.65)
                for i in stars
            )
            s = Fraction(1)
            for k, i in enumerate(sorted(stars, reverse=True)):
                if i not in arrows:
                    s *= Fraction(5 - k, 6 - k)
                if s <= Fraction(1, 2):
                    break
            assert s == Fraction(1, 2) and i == 9
            allsets.append(
                {
                    m
                    for m in (4.5, 6.5, 4.3, 6.1, 7.3, 4.1, 3.8, 5.6, 4.4, 15.5)
                    if any(
                        lo <= m + 0.05 and hi >= m - 0.05
                        for i, (lo, hi) in intervals.items()
                        if i not in arrows
                    )
                }
            )
    print(
        "Baseline median candidates across nine readings",
        sorted(set.intersection(*allsets)),
    )
    print("Only rank 9 near 15.5. No unshifted star near landmark median of 11.7.")


def witnesses():
    from math import erfc, sqrt

    for subset in [
        {3, 5, 6, 9, 12, 16, 19, 22, 37, 40, 43},
        {4, 7, 8, 9, 14, 16, 20, 22, 36, 45, 47},
    ]:
        counts = [49 - len(subset), len(subset)]
        obs = exp = var = 0
        survival = [Fraction(1), Fraction(1)]
        med = [None, None]
        for i in range(49, 0, -1):
            g = int(i in subset)
            if i not in arrows:
                s = counts[1] / i
                obs += g
                exp += s
                var += s * (1 - s)
                survival[g] *= Fraction(counts[g] - 1, counts[g])
                if survival[g] <= Fraction(1, 2) and med[g] is None:
                    med[g] = i
            counts[g] -= 1
            if i == 23:
                assert [round(100 * p) for p in survival] == [41, 73]
        prob = erfc(abs(obs - exp) / sqrt(2 * var))
        assert med == [26, 9] and round(prob, 2) == 0.27
        print("Synthetic overlap", len(subset & markers), "log-rank", round(prob, 5))


def evidence(raw):
    import pymupdf
    from lxml import etree

    for k, m in json.loads((here / "sources.json").read_text()).items():
        if m.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == m["sha256"]
    doc = etree.parse(raw / "trial.xml")
    body = " ".join(" ".join(doc.find("body").itertext()).split())
    for x in [
        "from the date of enrollment",
        "Kaplan-Meier method",
        "a landmark analysis was performed",
        "Previous antiangiogenic lines, n (%) 0 14 (88) 41 (79) 1 2 (12) 10 (19) 2 0 1 (2)",
        "15.5 (4.3 to 26.7) 73 (59 to 86)",
        "11.7 (10.9 to 12.4) 100",
        "The stars represent patients achieving RECIST objective responses.",
        "extraskeletal myxoid chondrosarcoma (n=1)",
    ]:
        assert x in body, x
    with pymupdf.open(raw / "supplement.pdf") as d:
        t = " ".join(" ".join(p.get_text() for p in d).split())
        for s in ["SPSS Statistics (version 26)", "11 of 52 patients (21%)"]:
            assert s in t, s
    assert "horizontal segment" in (raw / "r.html").read_text()
    assert not etree.parse(raw / "pub").xpath("//CommentsCorrections")
    assert not json.loads((raw / "cr").read_text())["message"].get("update-to")
    assert "searchsorted([-q])" in (raw / "lifelinescode").read_text()


if __name__ == "__main__":
    with (here / "measurements.csv").open() as f:
        c = csv.reader(f)
        assert next(c) == list(header)
        rows = [(r[0], *map(int, r[1:-1]), float(r[-1])) for r in c]
    plateau()
    test_plot(rows)
    witnesses()
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        evidence(raw)
        assert rows == read_images(raw)
