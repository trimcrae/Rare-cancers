"""Offline arithmetic by default. Give a flat source folder or --fetch to replay primary checks."""

import argparse
import json
import re
from hashlib import sha256
from itertools import product
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET

base = Path(__file__).parent
sources = json.loads((base / "sources.json").read_text())
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("folder", type=Path, nargs="?")
p.add_argument("--fetch", action="store_true")
args = p.parse_args()


def read(k):
    r = sources[k]
    if args.fetch:
        with urlopen(r["url"], timeout=45) as f:
            b = f.read()
    else:
        b = (args.folder / k).read_bytes()
    assert sha256(b).hexdigest() == r["sha256"], k
    return b


def flat(element):
    return "".join(element.itertext())


assert 56 - 7 - 1 == sum([11, 7, 5, 5, 4, 3, 3, 2, 2, 2, 4]) == 48
assert 5 + 3 + 32 == 40 and 15 + 3 + 30 == 48 and 25 + 5 == 30
# Zero-based Figure 1 JPEG coordinates. Vary each of four tick positions by two pixels independently.
regions = []
for month, reported in ((36, 0.32), (60, 0.168)):
    cols = [
        round(left + (right - left) * month / 150)
        for left, right in product((95, 99), (523, 527))
    ]
    x1, x2 = min(cols), max(cols)
    y1, y2 = (175, 210) if month == 36 else (216, 226)
    rates = [
        (bottom - y) / (bottom - top)
        for bottom, top, y in product((314, 318), (22, 26), (y1, y2))
    ]
    assert min(rates) > reported
    print(
        f"{month} months: x={x1}..{x2}, y={y1}..{y2}, envelope {min(rates):.1%} to {max(rates):.1%}, printed {reported:.1%}"
    )
    regions.append((x1, x2, y1, y2))
if args.fetch or args.folder:
    from io import BytesIO

    from PIL import Image

    a = ET.fromstring(read("PMC5293497"))
    abstract = flat(a.find(".//abstract"))
    body = flat(a.find(".//body"))
    assert "21805254" in flat(a.find(".//ref[@id='b8-ott-10-559']"))
    for phrase in [
        "27 (56.2%) of 48",
        "≥14 days apart",
        "No patient received chemotherapy during the period of measurement",
        "extraskeletal chondrosarcoma, n=3",
        "35 days and 69 days",
        "15 patients (31.3%)",
        "30 patients (62.5%)",
        "LMs (n=25)",
    ]:
        assert phrase in body, phrase
    assert not re.search("extraskeletal myxoid|NR4A3", body, re.IGNORECASE)
    assert not a.findall(".//supplementary-material")
    assert body.count("32% and 16.8%") >= 2
    assert (
        "5 patients had no evidence" in abstract and "32 patients had died" in abstract
    )
    for part in (abstract, body):
        assert "number of LMs (P<0.001)" in part
    assert ["Number", "1.125", "1.031–1.227", "0.008"] in [
        list(t.itertext()) for t in a.findall(".//tr")
    ]
    im = Image.open(BytesIO(read("PMC5293497_1.jpg"))).convert("L")
    assert im.size == (577, 402)
    for x1, x2, y1, y2 in regions:
        ys = [
            y
            for x in range(x1, x2 + 1)
            for y in range(16, 302)
            if im.getpixel((x, y)) < 160
        ]
        print(f"Plot interior, gray < 160: y={min(ys)}..{max(ys)}")
        assert y1 <= min(ys) <= max(ys) <= y2
    print("Primary XML and Figure 1 checked.")
