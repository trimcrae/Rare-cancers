"""Exact event-order audit plus an independent read of the six-month plotted height."""

import argparse
import csv
import io
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from statistics import median

from PIL import Image

HERE = Path(__file__).resolve().parent
MOD = HERE.parents[2] / "modalities"
KEY = "stacchiotti2013_pfs_anthracycline"


def sequences(start, remain):
    """At an exit E means failure and C means right censor. Events precede tied censors."""
    for order in product("EC", repeat=start - remain):
        risk = start
        value = F(1)
        for symbol in order:
            if symbol == "E":
                value *= F(risk - 1, risk)
            risk -= 1
        yield "".join(order), value


def status_table():
    for n, r in [(11, 5), (23, 16)]:
        values = list(sequences(n, r))
        for c in range(n - r + 1):
            prob = [v for order, v in values if order.count("C") == c]
            assert min(prob) == F(r, n - c)
            assert max(prob) == F(r + c, n)
            yield [
                n,
                r,
                c,
                n - r - c,
                len(prob),
                str(min(prob)),
                str(max(prob)),
                sum(F(765, 1000) <= v < F(775, 1000) for v in prob),
            ]


def read_image():
    j = json.loads((MOD / "km-figure-readings.json").read_text())
    a = next(x for x in j["recipes"] if x["id"] == KEY)
    im = Image.open(MOD / "figures" / a["image"]).convert("RGB")
    x0, x1 = a["x_pix"]
    t0, t1 = a["x_val"]
    y0, y1 = a["y_pix"]

    def height(t):
        x = round(x0 + (x1 - x0) * (t - t0) / (t1 - t0))
        points = []
        for y in range(int(y1) - 5, int(y0) + 6):
            red, green, blue = im.getpixel((x, y))
            if blue > 100 and blue - max(red, green) > 70:
                points.append(y)
        assert points and max(points) - min(points) < 12
        return (y0 - median(points)) / (y0 - y1)

    assert a["risk_table_printed"] == [[2, 10], [4, 7], [6, 5], [8, 1], [10, 0]]
    # Half-month positions avoid the jumps. The six-month estimate uses that column itself.
    tlist = [2.5, 3.5, 4.5, 5.5, 6, 6.5, 7.5, 8.5, 9.5]
    return [(t, round(height(t), 6)) for t in tlist]


def run():
    heights = read_image()
    graph = dict(heights)[6]
    table = list(status_table())
    low = min(v for order, v in sequences(11, 5) if order.count("C") >= 2)
    exact = min(v for order, v in sequences(11, 5) if order.endswith("CC"))
    assert low == F(5, 9) and exact == F(7, 11)
    assert graph + 0.01 < float(low)
    assert dict(sequences(23, 16))["CEEEEEC"] == F(17, 22)
    assert sum(row[-1] for row in table if row[:2] == [23, 16] and row[2] != 2) == 0
    print("Figure", graph, "lower bounds, arbitrary and printed order", low, exact)
    print(
        "Any order giving 77% rounded",
        sum(row[-1] for row in table if row[:2] == [23, 16]),
    )
    return {
        "bounds": [
            [
                "starting",
                "remaining",
                "censored",
                "events",
                "orders",
                "low",
                "high",
                "round_to_77pct",
            ],
            *table,
        ],
        "readings": [["month", "figure_height"], *heights],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    opts = parser.parse_args()
    for name, rows in run().items():
        fp = io.StringIO()
        csv.writer(fp, lineterminator="\n").writerows(rows)
        output = HERE / (name + ".csv")
        if opts.write:
            output.write_text(fp.getvalue())
        elif output.read_text() != fp.getvalue():
            raise ValueError(name)
