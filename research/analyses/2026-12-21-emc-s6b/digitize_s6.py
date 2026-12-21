#!/usr/bin/env python3
"""Measure dots in the original 3000 x 5100 PeerJ 21497 Fig S6 PNG. No data input.

    python digitize_s6.py S6.png --points points.csv --checks checks.csv

Requires numpy, scipy and Pillow. Pixel coordinates are zero-based pixel centers.
Ranks are within a gene and group. They cannot identify samples across genes.
"""

import argparse
import csv

import numpy as np
from PIL import Image
from scipy.optimize import least_squares
from scipy.signal import fftconvolve
from scipy.spatial.distance import pdist

# Read labels and choose unobstructed sampling columns in the original PNG.
# Panel, outer ticks, grid, control, case, group sizes and major tick labels.
PANELS = [
    ("A", 245, 350, 587, 1144, (36, 6), [[8.5, 8, 7.5], range(10, 5, -1), [9, 8]]),
    (
        "B",
        1715,
        1800,
        2058,
        2615,
        (59, 19),
        [range(9, 4, -1), range(10, 5, -1), range(9, 5, -1)],
    ),
]
ROWS = [(399, "PXN"), (1517, "TYMS"), (2635, "H1FX")]
Y, X = np.mgrid[-14:15, -14:15]


def runs(mask):
    ix = np.flatnonzero(mask)
    return np.split(ix, np.where(np.diff(ix) > 1)[0] + 1)


def marker(x, y):
    """Approximate antialiased rendering as pixel -> multiplier * pixel + offset."""
    # Radius and half stroke measured by fitting isolated dots. Fill is medium
    # gray, followed by black stroke, each with ~70% opacity and 1-px edge ramps.
    r = np.hypot(x, y)
    fill = 0.70 * np.clip(10.624 + 0.5 - r, 0, 1)
    stroke = 0.70 * np.clip(1.747 + 0.5 - abs(r - 10.624), 0, 1)
    return (1 - stroke) * (1 - fill), (1 - stroke) * fill * 127


def scores(residual, background, visible):
    """Normalized correlation for inserting another dot behind known layers."""
    a, b = marker(X, Y)
    a -= 1

    # Predicted change = visible * (background * a + b) on each local patch.
    def conv(u, v):
        return fftconvolve(u, v, mode="same")

    u, v = residual * visible, visible**2
    num = conv(u * background, a) + conv(u, b)
    norm2 = (
        conv(v * background**2, a**2) + 2 * conv(v * background, a * b) + conv(v, b**2)
    )
    return num / np.sqrt(norm2.clip(1))


def refine(start, low, visible, target):
    def error(z):
        a, b = marker(X - z[0], Y - z[1])
        return ((low * a + b) * visible - target).ravel()

    return least_squares(error, start, loss="soft_l1", f_scale=10).x


def detect(image, bg, mask):
    """Select visible circles by improvement in fit, without using group sizes."""
    dots = []
    visible, model = mask.copy(), bg.copy()
    score = scores(image - model, bg, visible)
    score[:15] = score[-15:] = score[:, :15] = score[:, -15:] = 0
    while score.max() > 180:
        y, x = np.unravel_index(score.argmax(), score.shape)
        patch = (y + Y, x + X)
        diff = image[patch] - model[patch]
        low, vis = bg[patch], visible[patch]
        dx, dy = refine([0.0, 0.0], low, vis, diff + low * vis)
        a, b = marker(X - dx, Y - dy)
        change = vis * ((a - 1) * low + b)
        if np.sum(diff**2 - (diff - change) ** 2) < 75_000:
            break
        dots.insert(0, (x + dx, y + dy))
        visible[patch] *= a
        model[patch] += change
        # Only nearby scores can have changed.
        near = np.s_[max(0, y - 42) : y + 43, max(0, x - 42) : x + 43]
        new = scores(image[near] - model[near], bg[near], visible[near])
        score[near][14:-14, 14:-14] = new[14:-14, 14:-14]
    return dots


def adjust(dots, image, bg, mask):
    """Try each local layer order for one dot, then refit its center."""
    for dot in dots.copy():
        j = dots.index(dot)
        x, y = np.rint(dot).astype(int)
        px, py = x + X, y + Y
        data, keep = image[py, px], mask[py, px]
        layers = [
            (k, *marker(px - u, py - v))
            for k, (u, v) in enumerate(dots)
            if k != j and max(abs(u - x), abs(v - y)) < 28
        ]
        lows = [bg[py, px]]
        for _, a, b in layers:
            lows.append(a * lows[-1] + b)
        highs = [(keep, data * keep)]
        for _, a, b in reversed(layers):
            vis, target = highs[-1]
            highs.append((vis * a, target - vis * b))
        a, b = marker(px - dot[0], py - dot[1])
        choices = [
            (np.linalg.norm((low * a + b) * vis - target), t, low, vis, target)
            for t, (low, (vis, target)) in enumerate(zip(lows, reversed(highs)))
        ]
        _, slot, low, vis, target = min(choices)
        dx, dy = refine(np.array(dot) - [x, y], low, vis, target)
        after = layers[slot - 1][0] if slot else -1
        dots.pop(j)
        dots.insert(after + (after < j), (x + dx, y + dy))


def measure(strip, cx):
    # A clean vertical strip inside the box gives the background at every y.
    image = strip[:, cx - 120 : cx + 120].mean(axis=2)
    bg = np.broadcast_to(strip[:, cx - 160].mean(axis=1)[:, None], image.shape)
    mask = np.ones_like(image)
    mask[:, 116:125] = 0  # ignore shaft of both whiskers
    dots = detect(image, bg, mask)
    for _ in range(3):
        adjust(dots, image, bg, mask)
    model = bg.copy()
    for u, v in dots:
        x, y = round(u), round(v)
        a, b = marker(X + x - u, Y + y - v)
        model[Y + y, X + x] = a * model[Y + y, X + x] + b
    err = abs(model - image) * mask
    # Independent comparison with box rules, allowing partial edge coverage.
    c = strip[:, cx - 160].max(axis=1).astype(float)
    rules = [
        (p[0] + p[-1] + c[p[0] - 1] / c[p[0] - 2] - c[p[-1] + 1] / c[p[-1] + 2]) / 2
        for p in runs(c == 0)
    ]
    return np.asarray(dots), err.max(), np.asarray(rules[::-1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("png")
    parser.add_argument("--points", default="points.csv")
    parser.add_argument("--checks", default="checks.csv")
    args = parser.parse_args()
    src = Image.open(args.png)
    if src.size != (3000, 5100):
        raise ValueError("Expected original 3000 x 5100 S6.png")
    img = np.asarray(src.convert("RGB"))
    points, checks = [], []
    for panel, tick, grid, left, right, sizes, labels in PANELS:
        for (top, gene), values in zip(ROWS, labels):
            strip = img[top : top + 750]
            # Tick foreground 51 on 255. Correct for partial edge coverage.
            c = strip[:, tick, 0].astype(float)
            ticks = np.array(
                [(p[0] + p[-1] + (c[p[0]] - c[p[-1]]) / 204) / 2 for p in runs(c < 255)]
            )
            slope, intercept = np.polyfit(values, ticks, 1)
            ref = intercept + slope * np.asarray(values)
            c = strip[:, grid, 0]
            major = [
                np.average(p, weights=255 - c[p]) for p in runs(c < 255) if len(p) > 4
            ]
            for group, center, n in zip(("control", "case"), (left, right), sizes):
                xy, err, box = measure(strip, center)
                if len(xy) != n or err > 12:
                    raise ValueError(
                        f"Inspect {panel} {gene} {group}: n={len(xy)}, max residual={err}"
                    )
                xy = xy[np.argsort(-xy[:, 1])]
                z = (xy[:, 1] - intercept) / slope
                key = [panel, gene, group]
                for k, ((x, y), value) in enumerate(zip(xy, z), 1):
                    points.append(
                        key
                        + [
                            k,
                            round(x + center - 120, 4),
                            round(y + top, 4),
                            round(value, 7),
                        ]
                    )
                q = np.quantile(z, [0, 0.25, 0.5, 0.75, 1])
                checks.append(
                    key
                    + [len(xy)]
                    + list(
                        np.round(
                            [
                                slope,
                                intercept + top,
                                max(abs(ticks - ref)),
                                max(abs(major - ref)),
                                min(pdist(xy)),
                                err,
                                *q,
                                *((box - intercept) / slope),
                                max(abs(box - intercept - slope * q[1:4])),
                            ],
                            7,
                        )
                    )
                )
    for path, header, rows in [
        (args.points, "panel gene group rank x y value", points),
        (
            args.checks,
            "panel gene group n slope_px intercept_px tick_max_px grid_max_px "
            "closest_centers_px max_residual_255 min q1 median q3 max box_q1 box_median "
            "box_q3 box_max_px",
            checks,
        ),
    ]:
        with open(path, "w", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows([header.split(), *rows])


if __name__ == "__main__":
    main()
