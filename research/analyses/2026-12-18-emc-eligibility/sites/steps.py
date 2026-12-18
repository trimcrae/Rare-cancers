"""Figure 5E. Test the sensitivity of risk-set constraints to raster precision."""

import itertools
import subprocess
import tempfile
from fractions import Fraction as F
from pathlib import Path

# Coordinates of approximate horizontal stroke centers on the crop below.
# Top left is (0, 0). Rows increase downward. Skip the occluded first steps.
ROWS = (319.5, 358.5, 418, 499)


def verify_pixels(pdf):
    from PIL import Image

    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / "panel"
        subprocess.run(
            [
                "pdftoppm",
                "-q",
                "-png",
                "-f",
                "6",
                "-l",
                "6",
                "-r",
                "486",
                "-x",
                "1190",
                "-y",
                "2130",
                "-W",
                "1432",
                "-H",
                "920",
                "-singlefile",
                str(pdf),
                str(p),
            ],
            check=True,
        )
        with Image.open(p.with_suffix(".png")) as im:
            # Confirm dark green legend and center lines, independent of pooled statistics.
            def green(x, y):
                r, g, b = im.getpixel((x, y))[:3]
                return max(abs(r - 57), abs(g - 122), abs(b - 53)) <= 22

            assert any(green(1055, y) for y in range(756, 766))
            for x, h in zip([272, 351, 489, 814], ROWS, strict=True):
                band = [y for y in range(int(h) - 10, int(h) + 11) if green(x, y)]
                assert len(band) >= 4 and abs((min(band) + max(band)) / 2 - h) <= 1.5, (
                    x,
                    band,
                )
            # Nonwhite stroke at top and the center of the black dashed half line.
            assert all(
                im.getpixel((x, y))[2] > 135 and im.getpixel((x, y))[0] < 200
                for x, y in [(202, 214), (201, 215)]
            )
            assert any(max(im.getpixel((x, 521))[:3]) < 120 for x in range(380, 420))


def paths(n, q, one=214.5, mid=521):
    # Tied losses d out of r give the same product as consecutive event
    # risks r,...,r-d+1. Skips permit arbitrary removals between events.
    # Exact arithmetic. No delayed entry. No event can fit entirely inside
    # a sampled band since a drop is at least scale / n, greater than 2q:
    # before an event S >= r/n when censoring only removes survivors.
    scale = 2 * F(mid - one)
    assert scale / n > 2 * q
    z = F(one) + scale

    def visit(maxr, s, i, path, step):
        for j in range(maxr, 1, -1):
            t = s * (j - 1) / j
            err = z - t * scale - F(ROWS[i])
            if err > q:
                break
            if err < -q:
                yield from visit(j - 1, t, i, path, step + (j,))
            else:
                p = path + (step + (j,),)
                if i == 3:
                    yield p
                else:
                    yield from visit(j - 1, t, i + 1, p, ())

    yield from visit(n, F(1), 0, (), ())


def grid(n, q):
    return {
        p
        for u, v in itertools.product([213.5, 214.5, 215.5], [520, 521, 522])
        for p in paths(n, q, u, v)
    }


def verify(pdf=None):
    if pdf:
        verify_pixels(pdf)
    for q, total, minimum in [(1, 12, 18), (2, 38, 18), (3, 66, 17), (4, 183, 17)]:
        s = grid(23, q)
        assert (len(s), min(p[0][0] for p in s)) == (total, minimum)
        if q <= 3:
            assert {p[-2:] for p in s} == {((8,), (5,))}
        if q == 3:
            assert sum(p[0][0] <= 19 for p in s) == 22
            assert ((19, 16, 15), (13,), (8,), (5,)) in set(paths(19, q))
        if q == 4:
            assert ((23, 22, 20, 19), (16,), (15, 13), (10, 9)) in s
            assert {p[0][0] for p in s if p[-1] != (5,)} == {23}
            for ticks in [2, 3]:
                restricted = {p for p in s if p[1][-1] - p[2][0] - 1 >= ticks}
                assert len(restricted) == {2: 132, 3: 103}[ticks]
                assert {p[-1] for p in restricted} == {(5,)}
        print(
            "pixel tolerance",
            q,
            "distinct sequences",
            total,
            "min initial size",
            minimum,
        )
    relaxed = {p for p in grid(23, 6) if p[1][-1] - p[2][0] - 1 >= 3}
    assert len(relaxed) == 318 and sum(p[-1] != (5,) for p in relaxed) == 27


if __name__ == "__main__":
    import sys

    verify(sys.argv[1] if len(sys.argv) > 1 else None)
