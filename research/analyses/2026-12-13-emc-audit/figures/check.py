"""Optional image cross-check. Read source files named in sources.json from one directory."""

import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image


def require(test, message):
    if not test:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    cache = parser.parse_args().cache
    manifest = json.loads(Path(__file__).with_name("sources.json").read_text())
    figs = {}
    for m in manifest:
        path = cache / m["file"]
        require(hashlib.sha256(path.read_bytes()).hexdigest() == m["sha256"], str(path))
        if path.suffix == ".jpg":
            with Image.open(path) as source:
                figs[m["pmcid"]] = source.convert("RGB")
    sp = figs["PMC7073791"]
    require(sp.size == (707, 965), "panel 2B orientation")
    red, green, blue = sp.getpixel((442, 534))
    require(red > 210 and green > 210 and blue < 100, "yellow marker")
    require(sum(sp.getpixel((442, 526))) < 200, "dark marker")
    print("Spartalizumab: marker colors at manually identified coordinates verified.")
    tnt = figs["PMC10206273"]
    require(tnt.size == (798, 462), "TNT orientation")

    def tick(center):
        return min(
            range(center - 2, center + 3), key=lambda y: sum(tnt.getpixel((54, y)))
        )

    zero, minus20 = tick(212), tick(281)
    require((zero, minus20) == (212, 281), "ticks")
    ends = []
    for x in range(652, 657):
        ends.append(
            max(y for y in range(zero + 1, minus20) if tnt.getpixel((x, y))[0] < 110)
        )
    estimates = [-20 * (y - zero) / (minus20 - zero) for y in ends]
    require(all(round(v) == -4 for v in estimates), "TNT bar")
    print(
        "TNT: axis at",
        zero,
        minus20,
        "bar ends",
        ends,
        "rounded change",
        round(sum(estimates) / len(estimates)),
        "%",
    )
    am = figs["PMC12451337"]
    require(am.size == (728, 873), "AMXT orientation")
    # Count contiguous runs of saturated color just above or below zero.
    columns = [
        x
        for x in range(60, am.width)
        if any(
            max(color) - min(color) > 65 and min(color) < 90
            for color in (am.getpixel((x, 201)), am.getpixel((x, 206)))
        )
    ]
    starts = [x for x in columns if x - 1 not in columns]
    require(len(starts) == 25, "number of visible bars")
    print("AMXT: visible bars", len(starts))


if __name__ == "__main__":
    main()
