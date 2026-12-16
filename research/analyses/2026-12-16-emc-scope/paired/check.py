"""Conditional six-month calculations. No patient observations are generated."""

import hashlib
import io
import json
import math
import subprocess
import sys
import zipfile
from fractions import Fraction
from itertools import product
from pathlib import Path

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())
figure_hash = "5f08b72a1b340d40f4e2afeda19c4a9bdab9d5488b1c38512839f2ee519cc88d"


def compatible(r, percent, digits):
    # One origin, no delayed entry. Events precede censoring within ties.
    out = {}
    for codes in product("EC", repeat=23 - r):
        risks = [23 - i for i, c in enumerate(codes) if c == "E"]
        p = math.prod((Fraction(y - 1, y) for y in risks), start=Fraction(1))
        if abs(100 * p - percent) < Fraction(1, 2 * 10**digits):
            out["".join(codes)] = p
        # None of the tested values falls on a rounding boundary.
        assert abs(100 * p - percent) != Fraction(1, 2 * 10**digits)
    return out


def picture(raw):
    from PIL import Image

    with zipfile.ZipFile(raw / "sup") as f:
        (doc,) = [n for n in f.namelist() if "Supplementary Materials" in n]
        with zipfile.ZipFile(io.BytesIO(f.read(doc))) as inside:
            data = inside.read("word/media/image1.tif")
    assert hashlib.sha256(data).hexdigest() == figure_hash
    im = Image.open(io.BytesIO(data)).convert("RGB")
    assert im.size == (4322, 1611)
    # S1A. Zero-based pixel coordinates. Inspect the labelled ticks and risk row by eye.
    for y in (329, 504, 680, 856, 1032, 1208):
        assert max(im.getpixel((373, y))) < 190
    assert [x for x in range(590, 720) if max(im.getpixel((x, 1262))) < 193] == [659]

    def blue(x):
        return [
            y
            for y in range(290, 1240)
            if im.getpixel((x, y))[2] - im.getpixel((x, y))[0] > 120
        ]

    def mid(x):
        trace = blue(x)
        return (min(trace) + max(trace)) / 2

    assert [mid(x) for x in (475, 496, 498, 502, 535, 611, 643, 657, 659, 660)] == [
        328.5,
        366,
        367,
        367,
        526.5,
        726.5,
        767,
        767,
        767,
        767,
    ]
    assert len(blue(498)) > len(blue(502))  # short mark between first two drops
    assert len(blue(662)) > 30  # next drop beyond the tick
    return mid(659)


def originals(raw):
    for key, rec in sources.items():
        assert hashlib.sha256((raw / key).read_bytes()).hexdigest() == rec["sha256"]
    for key, passage in [
        ("ddcs", "10 of 23 pts (46%)"),
        ("source", "77% with 16/23 pts"),
    ]:
        m = json.loads((raw / key).read_bytes())["message"]
        assert m["DOI"].lower() == sources[key]["doi"].lower()
        assert all(
            s in m["abstract"] for s in (passage, "NCT03277924", "23", "every 8 weeks")
        )
    pages = [
        " ".join(p.split())
        for p in subprocess.check_output(["pdftotext", raw / "ccspdf", "-"])
        .decode()
        .split("\f")
    ]
    for p, passage in [
        (2, "23 patients were evaluable"),
        (2, "50.1% (95% CI, 29.1% to 71.1%)"),
        (2, "NCT03277924"),
        (4, "Kaplan–Meier method"),
        (4, "29.1 to 71.1 months"),
        (5, "50.1% (11 patients progression-free at 6 months)"),
    ]:
        assert passage in pages[p - 1], passage
    return picture(raw)


if __name__ == "__main__":
    assert set(sources) == {"sup", "ccspdf", "ddcs", "source"}
    for r, w, d, num, events in [
        (11, Fraction(501, 10), 1, 1, 11),
        (10, 46, 0, 7, 12),
        (16, 77, 0, 13, 5),
        (15, 77, 0, 24, 5),
        (17, 77, 0, 2, 5),
    ]:
        found = compatible(r, w, d)
        assert len(found) == num and {v.count("E") for v in found} == {events}
        print(
            f"{r} remaining, target {float(w)}%, {len(found)} of {2 ** (23 - r)} orders, {events} events"
        )
    assert compatible(11, Fraction(501, 10), 1) == {"EC" + "E" * 10: Fraction(242, 483)}
    prob = 242 / 483
    se = prob * math.sqrt(sum(1 / (r * (r - 1)) for r in [23, *range(21, 11, -1)]))

    def limits(p, s):
        return tuple(round(100 * (p + i * 1.96 * s), 1) for i in (-1, 1))

    assert limits(prob, se) == (29.2, 71.0)
    assert limits(round(prob, 3), round(se, 3)) == (29.1, 71.1)
    assert [round(r * 100 / 23, 1) for r in (11, 10, 16)] == [47.8, 43.5, 69.6]
    y = originals(Path(sys.argv[1])) if len(sys.argv) > 1 else 767
    # Tick centers span 879 pixels, from y=1208 (0) to 329 (1).
    assert abs((1208 - y) - 879 * prob) < 2
    assert abs((1208 - y) - 879 * 11 / 23) > 19
    print("CCS", prob, se, "plot", (1208 - y) / 879)
