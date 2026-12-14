"""Stress-test a bound on the first post-landmark step without rounding assumptions."""

import hashlib
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from statistics import median

# Older audit calibration. Original pixel columns are zero-based.
levels = (F("627.5"), F("393.5"), F("419.5"))


def ratio(z, y1, y2):
    assert z > y2 > y1
    return (z - y2) / (z - y1)


def lowest(delta):
    # Extremes are attained at the corners since the ratio is monotone in each coordinate.
    return min(
        ratio(*(v + d for v, d in zip(levels, ds, strict=True)))
        for ds in product((-delta, delta), repeat=3)
    )


def source(jpeg):
    from PIL import Image

    assert (
        hashlib.sha256(jpeg.read_bytes()).hexdigest()
        == "ec1c88f4e1d3464572a711061763b385914feab3ce8c35462c86ce72e0313154"
    )
    im = Image.open(jpeg).convert("L")
    assert im.size == (712, 774)

    def midpoint(x, lo, hi, b):
        return median(y for y in range(lo, hi) if im.getpixel((x, y)) < b)

    for cut in (64, 110, 128, 172):
        actual = (
            midpoint(97, 618, 638, cut),
            midpoint(428, 380, 430, cut),
            midpoint(451, 380, 430, cut),
        )
        print("Gray cutoff", cut, actual)
        assert all(abs(a - b) <= 0.5 for a, b in zip(actual, levels, strict=True))

    def xs(y, start, stop):
        return [x for x in range(start, stop) if im.getpixel((x, y)) < 110]

    assert xs(388, 409, 423) == list(range(413, 418))
    assert xs(414, 449, 469) == list(range(456, 461))
    assert xs(433, 449, 469) == list(range(459, 464))
    assert min(xs(406, 437, 450)) > 430


if __name__ == "__main__":
    if len(sys.argv) > 1:
        source(Path(sys.argv[1]))
    assert ratio(*levels) == F(8, 9)
    assert lowest(F(3, 2)) == F(205, 234) > F(7, 8)
    assert lowest(F(2)) <= F(7, 8)
    print(
        "Nominal ratio",
        ratio(*levels),
        "minimum at ±1.5 px",
        lowest(F(3, 2)),
        "minimum at ±2 px",
        lowest(F(2)),
    )
