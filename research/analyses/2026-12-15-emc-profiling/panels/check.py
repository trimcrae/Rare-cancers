"""Compare Figure S1 with Table 2 without constructing individual survival records."""

import csv
import hashlib
import json
import re
import sys
from io import BytesIO
from itertools import combinations
from math import exp, log, sqrt
from pathlib import Path
from statistics import NormalDist
from zipfile import ZipFile

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())
rows = list(csv.reader((here / "treatment.csv").open()))[1:]
plot = list(csv.DictReader((here / "plot.csv").open()))
assert sum(int(r[1]) for r in rows) == 12
n = sum(int(r[1]) for r in rows if r[3] != "—")
assert n == len(plot) == 11
times = sorted(float(s) for r in rows for s in re.findall(r"\d+\.\d+", r[-1]))
assert [r[0] for r in rows if "NR" in r[-1]] == ["EMC", "IMT"]
assert rows[1][1:] == ["3", "Pazopanib", "PR 1, SD 2", "43.3 NR (2 cases)"]
s = 1
g = 0
steps = []
censors = []
for r in plot:
    m = (int(r["x"]) - 149) * 60 / 800
    if r["type"] == "event":
        assert abs(m - times[len(steps)]) < 0.09
        s *= 1 - 1 / n
        g += 1 / (n * (n - 1))
        factor = exp(NormalDist().inv_cdf(0.975) * sqrt(g) / (-log(s)))
        lo, hi = s**factor, s ** (1 / factor)
        steps.append((s, lo, hi))
        assert (
            max(
                abs(float(r[k]) - (546 - 450 * v))
                for k, v in [("upper_y", hi), ("lower_y", lo)]
            )
            < 1
        )
    else:
        assert r["type"] == "censor"
        censors.append(m)
    assert abs(int(r["center_y"]) - (546 - 450 * s)) < 1
    n -= 1
assert len(steps) == len(times) == 8 and len(censors) == 3
assert times[-2] < 12 < times[-1] == 43.3
assert [
    0.316 < steps[-2][0] < 0.32,
    0.077 < steps[-2][1] < 0.08,
    0.597 < steps[-2][2] < 0.599,
] == [True] * 3
print("One year and final step", steps[-2:])
possible = [
    sum(x >= 12 for x in (times[-1], *comb)) for comb in combinations(censors, 2)
]
assert sorted(possible) == [2, 2, 3]
print(
    "Censor marks in assumed months",
    censors,
    "possible EMC counts at 12 months",
    possible,
)
if len(sys.argv) > 1:
    from lxml import etree
    from openpyxl import load_workbook
    from PIL import Image

    path = Path(sys.argv[1])
    for key, item in sources.items():
        if item.get("status") == 200:
            assert (
                hashlib.sha256((path / key).read_bytes()).hexdigest() == item["sha256"]
            )

    def t(x):
        return " ".join(" ".join(x.itertext()).split())

    def docx(key):
        root = etree.fromstring(ZipFile(path / key).read("word/document.xml"))
        return [
            [
                "".join(c.xpath('.//*[local-name()="t"]/text()')).strip()
                for c in r.xpath('./*[local-name()="tc"]')
            ]
            for r in root.xpath('.//*[local-name()="tr"]')
        ]

    def sizes(key, col):
        wb = load_workbook(path / key, read_only=True, data_only=True)
        vals = [r for r in wb.active.values if r[col] == "EMC"]
        return len(vals), sum(any(r[3:]) for r in vals)

    assert sizes("CAM4-14-e71098-s002.xlsx", 2) == (3, 3)
    assert sizes("CAS-117-156-s003.xlsx", 1) == (6, 2)
    assert ["", "Extraskeletal myxoid chondrosarcoma", "5", "1", "6"] in docx(
        "CAS-117-156-s006.docx"
    )
    assert ["", "Extraskeletal myxoid chondrosarcoma", "3"] in docx(
        "CAM4-14-e71098-s008.docx"
    )
    small = etree.parse(str(path / "PMC12320126"))
    large = etree.parse(str(path / "PMC12775561"))
    for root, count in [(small, 16), (large, 11)]:
        media = root.xpath('//media/@*[local-name()="href"]')
        assert len(media) == count and set(media) <= set(sources)
        assert "available from the corresponding author upon reasonable request" in t(
            root.getroot()
        )
    assert "13 (9.6%) underwent genotype‐matched therapy" in t(small.getroot())
    assert "Twelve patients (8.8%) underwent genotype‐matched therapy" in t(
        small.getroot()
    )
    s14 = docx("CAM4-14-e71098-s012.docx")
    assert all(int(s14[i][2]) + int(s14[i + 1][2]) == 12 for i in range(2, 16, 3))
    assert "1‐year PFS was 31.8%" in t(small.getroot())
    assert "1‐year PFS was 14.3%" in t(small.getroot())
    assert "from the date of CGP testing to disease progression or death" in t(
        small.getroot()
    )
    assert (
        sum(
            "Extraskeletal myxoid chondrosarcoma" in t(r)
            for r in large.xpath("//table-wrap")[0].xpath(".//tr")
        )
        == 2
    )
    assert [
        [t(r[i]) for i in [0, 1, 3, 4, 5]]
        for r in small.xpath("//table-wrap")[1].xpath(".//tr")[1:]
    ] == rows
    buf = (path / "CAM4-14-e71098-s003.ppt").read_bytes()
    assert buf.count(b"\xff\xd8\xff") == 1
    im = Image.open(BytesIO(buf[buf.index(b"\xff\xd8\xff") :])).convert("L")
    assert im.size == (1022, 672)
    for i, r in enumerate(plot):
        x, y = int(r["x"]), int(r["center_y"])
        last = int(plot[i - 1]["center_y"]) if i else 96
        if r["type"] == "event":
            assert all(im.getpixel((x, v)) < 120 for v in range(last, y + 1))
            for k in ("upper_y", "lower_y"):
                end = int(plot[i + 1]["x"])
                assert any(im.getpixel((u, int(r[k]))) < 120 for u in range(x, end))
        else:
            assert all(im.getpixel((x, v)) < 120 for v in range(y - 5, y + 6))
    print("Verified sources, attachment lists, treatment table and plotted pixels.")
