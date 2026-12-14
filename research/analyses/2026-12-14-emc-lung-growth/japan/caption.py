"""Separate diagnosis check. The subject in Morioka Figure 3 had MCS, not EMC."""

import hashlib
import sys
from itertools import product
from pathlib import Path


def compare():
    # Fig 3. Height zero y296 and 14 mm at y142. Endpoint y229.
    # ±2 pixels on centers, ±1 on each tick. Nadir center about y244.
    heights = [
        (zero - end) * 14 / (zero - top)
        for zero, end, top in product([295, 297], [227, 231], [141, 143])
    ]
    lower, upper = min(heights), max(heights)
    # Table 1 starting value 11.3 mm. Allow half the last printed unit.
    assert upper < 11.25
    assert lower <= 11.3 * (1 - 0.46) <= upper
    assert 11.25 * (1 + 0.455) > 14
    highest_ratio = max(
        (zero - end) / (zero - nadir)
        for zero, end, nadir in product([295, 297], [227, 231], [242, 246])
    )
    assert highest_ratio < 1.455
    print(
        f"Fig 3 only, mesenchymal chondrosarcoma. Final plotted sum approx. {67 / 11:.2f} mm ({lower:.2f}–{upper:.2f} mm). Largest rise over the plotted minimum {100 * (highest_ratio - 1):.1f}%."
    )
    print(f"Nominal decrease from entry {100 * (1 - 67 / 11 / 11.3):.1f}%")


def ink(path):
    from PIL import Image

    assert (
        hashlib.sha256(path.read_bytes()).hexdigest()
        == "46693e216694c818f5ed6d76b62e0e2e13ee09214b9423a60593ddbeeb1fd4d8"
    )
    im = Image.open(path).convert("L")
    assert im.size == (775, 546)
    for x, y in [(47, 172), (372, 244), (707, 229)]:
        column = [v for v in range(140, 260) if im.getpixel((x, v)) < 90]
        assert len(column) >= 8 and abs((min(column) + max(column)) / 2 - y) <= 1
    print("Fig 3 source and three plotted centers verified.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    compare()
    if len(sys.argv) > 1:
        ink(Path(sys.argv[1]))
