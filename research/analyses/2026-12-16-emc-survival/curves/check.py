"""Read survival and confidence crossings independently of risk-set reconstruction."""

import csv
import hashlib
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent


def implied(lo, hi):
    return [
        100
        * math.exp(-math.sqrt(math.log((lo + err) / 100) * math.log((hi + err) / 100)))
        for err in (-0.005, 0.005)
    ]


def inside(x, interval):
    return interval[0] <= x <= interval[1]


six = implied(55.90, 87.75)
twelve = implied(33.93, 71.59)
late = implied(2.22, 32.15)
assert inside(75.9085, six) and not any(inside(x, six) for x in (72.9, 76.4))
assert inside(54.82, twelve) and not inside(12.46, late)
print("Inferred point bounds from rounded limits", six, twelve, late)
with (here / "checks.csv").open() as f:
    assert len(list(csv.DictReader(f))) == 4
# (panel, column, crossing, row on vertical stroke, half width in pixels).
cuts = [
    (1, 1051, 0.75, 948, 7),
    (1, 1102, 0.50, 1715, 4),
    (1, 1619, 0.50, 1610, 7),
    (1, 2452, 0.50, 1680, 4),
    (1, 2452, 0.25, 2275, 7),
    (2, 3938, 0.50, 1700, 7),
]


def month(i, x):
    return (x - 436) * (42 if i == 1 else 48) / (4429 - 436)


def height(y):
    return (3092.5 - y) / (3092.5 - 210)


for i, x, q, y, h in cuts:
    print(i, x, q, month(i, x), [month(i, x + a) for a in (-h, h)])
assert month(1, 1051 + 9) < 6.6 and month(1, 1102 - 6) > 6.93
assert all(
    abs(month(i, x) - m) < 0.025
    for (i, x, *_), m in zip(cuts, [6.47, 7, 12.43, 21.2, 21.2, 42.1], strict=True)
)
assert height(904 + 9) > 0.75 > height(1026 - 9)
assert height(1621 + 9) > 0.50 > height(1754 - 9)
assert height(1500 + 9) > 0.5 > height(2296 - 9)
assert abs(height(1500) * 0.5 - height(2296)) < 0.001
assert height(1500) * 0.5 < 0.5 < height(1500)
if len(sys.argv) > 1:
    import numpy as np
    from PIL import Image

    original = Path(sys.argv[1]) / "paper"
    assert (
        hashlib.sha256(original.read_bytes()).hexdigest()
        == json.loads((here / "sources.json").read_text())["paper"]["sha256"]
    )
    with tempfile.TemporaryDirectory() as temp:
        subprocess.run(
            ["pdfimages", "-f", "5", "-l", "6", "-j", str(original), temp + "/graph"],
            check=True,
        )
        for i in [1, 2]:
            img = np.array(Image.open(Path(temp) / f"graph-00{i}.jpg"), dtype=np.int16)
            assert img.shape == (3771, 4499, 3)
            r, g, b = img.transpose(2, 0, 1)
            colored = (b - r > 40) & (b - g > 12) & (r < 184)
            ticks = np.flatnonzero(img[3171, 400:, :].min(1) < 165) + 400
            groups = [
                g.mean()
                for g in np.split(ticks, np.where(np.diff(ticks) > 1)[0] + 1)
                if len(g) > 3
            ]
            assert len(groups) == (15 if i == 1 else 17)
            assert all(abs(month(i, x) - 3 * j) < 0.04 for j, x in enumerate(groups))
            marks = (
                np.flatnonzero((img[150:3130, 334:359, :].min(2) < 170).sum(1) > 17)
                + 150
            )
            ys = [
                v.mean()
                for v in np.split(marks, np.where(np.diff(marks) > 1)[0] + 1)
                if len(v) > 1
            ]
            assert len(ys) == 11 and all(
                abs(height(y) - (1 - 0.1 * k)) < 0.001 for k, y in enumerate(ys)
            )
            for f, x, _, y, w in cuts:
                if i != f:
                    continue
                line = np.where(colored[y, x - 12 : x + 13])[0] - 12
                assert (
                    len(line) > 2
                    and abs(line.mean()) < 1.8
                    and abs(len(line) / 2 - w) < 2
                ), (x, y, line)
            levels = (
                [
                    (965, 995, 904),
                    (1069, 1096, 1026),
                    (1069, 1096, 1621),
                    (1118, 1240, 1754),
                    (2340, 2425, 1598),
                ]
                if i == 1
                else [(3012, 3390, 1500), (3990, 4250, 2296)]
            )
            for start, end, level in levels:
                assert colored[level - 2 : level + 3, start:end].mean() > 0.23, level
print("Landmarks and conditional intervals verified")
