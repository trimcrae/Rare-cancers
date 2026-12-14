"""What follows from the three post-six-month steps of Drilon Figure 3?"""

import hashlib
import sys
from fractions import Fraction as F
from itertools import groupby, pairwise
from pathlib import Path
from statistics import median


def bound(falls, delta, early_censors=0):
    ratio = (26 - delta) / (40 + delta)
    # Need at least this many before the first post-landmark event.
    n = next(n for n in range(falls + 1, 80) if F(n - falls, n) >= ratio)
    return n + early_censors


def check_image(path):
    from PIL import Image

    assert (
        hashlib.sha256(path.read_bytes()).hexdigest()
        == "ec1c88f4e1d3464572a711061763b385914feab3ce8c35462c86ce72e0313154"
    )
    im = Image.open(path).convert("L")
    for level in [64, 110, 128, 172]:
        dark = {
            x: [y for y in range(380, 501) if im.getpixel((x, y)) < level]
            for x in range(410, 536)
        }
        for length in (15, 18):
            steps = [
                (xs[0], xs[-1])
                for yes, g in groupby(
                    dark, key=lambda x: max(dark[x]) - min(dark[x]) + 1 >= length
                )
                if yes and (xs := list(g))
            ]
            assert len(steps) == 3
            for (left, right), (lo, hi) in zip(
                steps, [(441, 446), (457, 465), (516, 521)], strict=True
            ):
                # Both axis ticks allowed to move by 2 pixels.
                assert lo <= left <= right <= hi
                assert 139.5 + 529 / 2 + 2 < left <= right < 139.5 + 529 * 0.75 - 2
        assert len(dark[415]) > len(dark[428])
        centers = [median(dark[x]) for x in (428, 451, 490, 530)]
        assert all(b - a > 20 for a, b in pairwise(centers))
    print("Three post-landmark drops persist at all tested image settings.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        check_image(Path(sys.argv[1]))
    for steps in (2, 3):
        for delta in (F(1, 2), F(1), F(3, 2)):
            print(
                steps,
                "steps, uncertainty",
                float(delta),
                "minimum at risk with 0 or 1 required censor before first drop",
                bound(steps, delta),
                bound(steps, delta, 1),
            )
    assert bound(3, F(1, 2)) == 9 and bound(3, F(1, 2), 1) == 10
    assert bound(2, F(1, 2)) <= 8 and bound(3, F(1)) == 8
    assert bound(3, F(3, 2), 1) > 8
    # Existence examples for a compatible conditional ratio vs a mere lower bound.
    ratio = F(8, 9) * F(6, 7) * F(5, 6)
    assert F(255, 1000) < F(403, 1000) * ratio < F(265, 1000)
    # With only two falls, one earlier censor, two events from six give 2/3.
    assert F(255, 1000) < F(396, 1000) * F(2, 3) < F(265, 1000)
