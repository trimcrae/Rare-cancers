"""Check cycle lengths and PFS plot endpoint from the three published PDF figures."""

import sys
from io import BytesIO
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image


def raster(path, page, width):
    with pymupdf.open(path) as pdf:
        (xref,) = [row[0] for row in pdf[page].get_images() if row[2] == width]
        return Image.open(BytesIO(pdf.extract_image(xref)["image"])).convert("RGB")


def verify_bars(raw):
    raw = Path(raw)
    for n, width, tick_y, y0, dy in [
        (1, 2125, 2179, 143.5, 37.86),
        (2, 1762, 2235, 113, 39.48),
    ]:
        rgb = np.asarray(raster(raw / f"ccr-21-2480_supps{n}.pdf", 0, width), dtype=int)
        dark = np.flatnonzero(rgb[tick_y].max(axis=1) < 80)
        ticks = np.array(
            [g.mean() for g in np.split(dark, np.where(np.diff(dark) > 1)[0] + 1)]
        )
        assert len(ticks) == 11 and np.allclose(
            ticks, np.linspace(ticks[0], ticks[-1], 11), atol=1
        )
        # Color only. Exclude black arrows, labels and inset. The next five bars
        # have explicit cycle counts in Figure 1A and serve as calibration controls.
        for threshold in (60, 70, 80):
            lengths = []
            for row in range(6):
                y = round(y0 + row * dy)
                band = rgb[y - 6 : y + 7, :1650]
                colored = ((band[:, :, 0] - band[:, :, 1]) > threshold + 40) | (
                    (band[:, :, 2] - band[:, :, 1]) > threshold
                )
                end = np.flatnonzero(colored.sum(axis=0) > 1)[-1]
                lengths.append((end + 0.5 - ticks[0]) * 100 / (ticks[-1] - ticks[0]))
            assert np.allclose(lengths, [98, 75, 54, 33, 24, 20], atol=0.2), lengths
        print(f"S{n}", np.round(lengths, 2))
    # Fig 1B, x ticks at 0, 20, 40, 60 months. End of last visible horizontal segment.
    panel = np.asarray(raster(raw / "PMC8776602.2.pdf", 3, 875).convert("L"))[
        690:, :470
    ]
    ticks = np.flatnonzero(panel[423] < 175)
    assert ticks.tolist() == [53, 153, 254, 355]
    x = np.flatnonzero(panel[381, 400:440] < 175) + 400
    assert x.tolist() == list(range(416, 432))
    months = (x - ticks[0]) * 60 / (ticks[-1] - ticks[0])
    print("1B last segment in months", np.round(months[[0, -1]], 1))
    assert 71 < months[0] < 73 and 74 < months[-1] < 76


if __name__ == "__main__":
    verify_bars(sys.argv[1])
