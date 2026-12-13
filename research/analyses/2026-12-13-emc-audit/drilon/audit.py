"""Recompute Drilon checks offline. --image verifies sampled pixels on the original JPEG."""

import argparse
import csv
import hashlib
import io
import itertools
import json
from fractions import Fraction
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
# Endpoint ticks read at y=676 (0 and 12 months) and x=97 (100 and 0 percent).
X0, X12, Y100, Y0 = 139.5, 668.5, 47, 627.5
SCANS = list(csv.DictReader((ROOT / "scan.csv").read_text().splitlines()))
XS = [int(row["column_x"]) for row in SCANS]
YS = [float(row["center_y"]) for row in SCANS]


def months(x):
    return (x - X0) * 12 / (X12 - X0)


def pct(y):
    return (Y0 - y) * 100 / (Y0 - Y100)


def verify_pixels(source):
    from PIL import Image

    meta = json.loads((ROOT / "sources.json").read_text())["f3.jpg"]
    assert hashlib.sha256(source.read_bytes()).hexdigest() == meta["sha256"]
    im = Image.open(source).convert("L")
    assert im.size == (712, 774)

    def dark_x(y, start, end, cutoff=128):
        return [x for x in range(start, end) if im.getpixel((x, y)) < cutoff]

    def dark_y(x, start, end, cutoff=128):
        return [y for y in range(start, end) if im.getpixel((x, y)) < cutoff]

    assert [median(dark_x(676, a, a + 20)) for a in [130, 660]] == [X0, X12]
    assert [median(dark_y(97, a, a + 20)) for a in [38, 618]] == [Y100, Y0]
    assert dark_x(337, 355, 430, 110) == list(range(368, 373))
    assert dark_x(382, 355, 430, 128) == list(range(402, 408))
    assert median(dark_y(160, 40, 550, 110)) == 57
    # Check actual 3-, 4- and 9-month columns directly, and the two sides
    # of the descent straddling month 6. Ignore a two-pixel tolerance in y.
    for t, i in ((3, 5), (4, 6), (9, 13)):
        x = round(X0 + (X12 - X0) * t / 12)
        assert abs(median(dark_y(x, 40, 550, 110)) - YS[i]) <= 2
    for x, i in [(399, 9), (409, 10)]:
        assert abs(median(dark_y(x, 40, 550, 110)) - YS[i]) <= 2
    for level in [64, 110, 128, 172]:
        ys = [median(dark_y(x, 40, 550, level)) for x in XS]
        assert max(abs(a - b) for a, b in zip(YS, ys)) <= (0 if level == 110 else 1)


def check_curve():
    # Illustrative sequence for selected levels. No inferred participant records.
    s, risk = Fraction(1), 29
    output = [
        [
            "x_px",
            "y_px",
            "time_at_probe_mo",
            "figure_pct",
            "landmark_mo",
            "reported_pct",
            "figure_minus_reported_pp",
            "example_pct",
            "example_offset_px",
        ]
    ]
    for x, y, row in zip(XS, YS, SCANS):
        for code in row["example_exits"]:
            assert code in "EC" and risk > 0
            if code == "E":
                s *= Fraction(risk - 1, risk)
            risk -= 1
        off = Y0 - (Y0 - Y100) * float(s) - y
        assert abs(off) <= 1
        p = row["published_percent"]
        diff = pct(y) - int(p) if p else None
        if p:
            assert abs(diff) < 0.5
        output.append(
            [
                x,
                y,
                round(months(x), 4),
                round(pct(y), 4),
                row["landmark_month"],
                p,
                round(diff, 4) if p else "",
                round(100 * float(s), 4),
                round(off, 4),
            ]
        )
    assert pct(YS[7]) > 50 > pct(YS[8])
    assert round(months(370), 1) == 5.2
    assert 402 <= X0 + (X12 - X0) / 2 <= 407
    print(
        "Median step, months (center, edges)",
        *(round(months(x), 3) for x in (370, 368, 372)),
    )
    print("Month-six step edges in months", *(round(months(x), 3) for x in (402, 407)))
    # With no entry or weights, each KM event reduces survival by at least 1/N.
    for steps in [2, 4]:
        assert all(b - a > 10 for a, b in itertools.pairwise(YS[: steps + 1]))
        upper = (YS[steps] - YS[0] + 10) / (Y0 - Y100)
        assert upper < steps / 21
        print(
            steps,
            "steps, maximum decline with ±5 px per level",
            round(100 * upper, 2),
            "pp vs minimum for N=21",
            round(100 * steps / 21, 2),
        )
    return output


def check_counts():
    rows = list(csv.DictReader((ROOT / "table4.csv").read_text().splitlines()))
    assert len(rows) == 18
    for group, target in [
        ("doxorubicin", [3, 5, 2]),
        ("other", [8, 8, 6]),
        (None, [11, 13, 8]),
    ]:
        totals = [
            sum(int(r[k]) for r in rows if group is None or r["group"] == group)
            for k in ["progressive", "stable_lt6mo", "stable_ge6mo"]
        ]
        assert totals == target
    n, courses, timed = 21, sum(totals), 29
    long = totals[2]
    assert courses == 32 and 2 + 3 + 2 + 32 == 39
    # Enumerate attainable (people with any long SD, first-course long SD).
    # Each of 21 people contributes at least one course. Order within a person
    # is unrestricted. Track totals rather than identifiable histories.
    states = {(0, 0, 0, 0)}
    for i in range(n):
        new = set()
        for used, success, ever, first in states:
            for count in range(1, courses - used - (n - i - 1) + 1):
                for hit in range(
                    max(0, used + count - success - (courses - long)),
                    min(count, long - success) + 1,
                ):
                    for first_hit in range(int(hit == count), int(hit > 0) + 1):
                        new.add(
                            (
                                used + count,
                                success + hit,
                                ever + (hit > 0),
                                first + first_hit,
                            )
                        )
        states = new
    pairs = {(a, b) for used, k, a, b in states if used == courses and k == long}
    assert pairs == {(a, b) for a in range(1, 9) for b in range(a + 1)}
    output = [
        ["quantity", "denominator", "min_count", "max_count", "min_pct", "max_pct"]
    ]
    for label, d, lo, hi in [
        ("observed_long_SD_courses", courses, long, long),
        (
            "long_SD_in_timed_subset_if_29",
            timed,
            max(0, long - (courses - timed)),
            min(long, timed),
        ),
        (
            "people_any_observed_long_SD",
            n,
            min(a for a, b in pairs),
            max(a for a, b in pairs),
        ),
        (
            "people_first_evaluable_long_SD",
            n,
            min(b for a, b in pairs),
            max(b for a, b in pairs),
        ),
    ]:
        output.append(
            [label, d, lo, hi, round(100 * lo / d, 3), round(100 * hi / d, 3)]
        )
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.image:
        verify_pixels(args.image)
    for path, rows in [("curve.csv", check_curve()), ("bounds.csv", check_counts())]:
        f = io.StringIO()
        csv.writer(f, lineterminator="\n").writerows(rows)
        if args.write:
            (ROOT / path).write_text(f.getvalue())
        assert (ROOT / path).read_text() == f.getvalue()
    print("All checks passed")


if __name__ == "__main__":
    main()
