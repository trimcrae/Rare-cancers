"""Recheck displayed survival in Brown et al., pp 3–4, without reconstructing patients."""

import csv
import hashlib
import io
import sys
from pathlib import Path

# Figure, PDF object, ticks x at months 0/120 and y at 100/0 percent.
# Top to bottom at the selected months. Only unambiguous horizontal portions.
axes = {
    3: (24, 85, 519, 57.5, 347),
    4: (48, 106.5, 647.5, 72, 433.5),
    5: (40, 97, 591, 72, 401.5),
    6: (36, 94, 570.5, 64, 382),
    7: (44, 124, 621.5, 66, 397.5),
}
# Table 2, Table 1, and for Fig 7 the second explicit subgroup comparison in Results.
levels = {
    3: [
        ("Upper", 90.9, 84.4),
        ("Lower", 78.0, 58.9),
        ("Trunk", 66.0, 56.5),
        ("Pelvis", 67.2, 57.6),
    ],
    4: [("I", 97.6, 90.2), ("II", 73.2, 63.4), ("III", 57.1, 54.3)],
    5: [("Nonmetastatic", 81.9, 67.2), ("Metastatic", 43.8, 16.7)],
    6: [("Surgery", 84.2, 66.9), ("No surgery", 22.2, 16.6)],
    7: [("No or unknown", 81.9, None), ("Chemotherapy", 54.8, None)],
}


def centers(im, x, top, bottom):
    rows = []
    for y in range(int(top) - 2, int(bottom)):
        c = im.getpixel((x, y))
        if max(c) - min(c) >= 45:
            if not rows or y - rows[-1][-1] > 1:
                rows.append([])
            rows[-1].append(y)
    return [(r[0] + r[-1]) / 2 for r in rows]


def extract(pdf):
    import fitz
    from PIL import Image

    assert (
        hashlib.sha256(pdf.read_bytes()).hexdigest()
        == "1cdea4899e20110a70e1eadf692683cbb9064962ff32fc5e9088277d8944bbb8"
    )
    with fitz.open(pdf) as doc:
        for fig, (ref, x0, x120, top, bottom) in axes.items():
            im = Image.open(io.BytesIO(doc.extract_image(ref)["image"])).convert("RGB")
            for month in (60, 120):
                if fig == 7 and month == 120:
                    continue
                # Three columns at five years or immediately inside the terminal plateau.
                x = round(x0 + (x120 - x0) * month / 120) - (3 if month == 120 else 0)
                pts = [centers(im, x + i, top, bottom) for i in (-1, 0, 1)]
                assert all(len(a) == len(levels[fig]) for a in pts), (fig, month, pts)
                for (label, five, ten), ys in zip(levels[fig], zip(*pts)):
                    yield [
                        fig,
                        month,
                        label,
                        five if month == 60 else ten,
                        x,
                        min(ys),
                        max(ys),
                    ]


def summary(row):
    fig, _month, _label, _reported, _x, low, high = row
    *_, top, bottom = axes[int(fig)]
    # Shift each trace center by two pixels and each vertical reference by one independently.
    vals = [
        100 * (b - y) / (b - a)
        for y in [float(low) - 2, float(high) + 2]
        for a in [top - 1, top + 1]
        for b in [bottom - 1, bottom + 1]
    ]
    nominal = 100 * (bottom - (float(low) + float(high)) / 2) / (bottom - top)
    return [round(nominal, 1), round(min(vals), 1), round(max(vals), 1)]


if __name__ == "__main__":
    file = Path(__file__).with_name("curves.csv")
    if len(sys.argv) > 1:
        rows = [r + summary(r) for r in extract(Path(sys.argv[1]))]
        if not file.exists():
            with open(file, "x") as f:
                w = csv.writer(f, lineterminator="\n")
                w.writerow(
                    [
                        "figure",
                        "months",
                        "stratum",
                        "printed_pct",
                        "x",
                        "center_low",
                        "center_high",
                        "displayed_pct",
                        "sensitivity_low",
                        "sensitivity_high",
                    ]
                )
                w.writerows(rows)
        assert list(csv.reader(file.open()))[1:] == [
            [str(v) for v in row] for row in rows
        ]
    data = list(csv.reader(file.open()))[1:]
    assert len(data) == 24
    for r in data:
        assert summary(r[:7]) == list(map(float, r[7:]))
        print(*r[:4], *r[7:])
