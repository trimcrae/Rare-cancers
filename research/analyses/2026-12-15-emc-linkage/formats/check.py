"""Validate the paired PDF and inline article checks."""

import csv
import hashlib
import json
import sys
import unicodedata
from pathlib import Path


def norm(s):
    return " ".join(unicodedata.normalize("NFKC", s).replace("\xad", "").split())


def verify(raw):
    import math

    import pymupdf as pm
    from lxml import etree, html
    from PIL import Image

    def t(p):
        return norm(" ".join(p.itertext()))

    for k, m in json.loads(Path("sources.json").read_text()).items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == m["sha256"], k

    def pages(k):
        with pm.open(raw / (k + "ep.pdf")) as book:
            return [""] + [norm(p.get_text()) for p in book]

    def article(k):
        if k in ["PMC2716936", "PMC4946242"]:
            return html.parse(raw / k)
        return etree.parse(raw / k)

    for k, i, strings in [
        ("PMC4946242", 4, ["1 EMCS 15.6 13.0 SD", "2 EMCS 8.9 7.4 SD"]),
        (
            "PMC8776602",
            5,
            [
                "Confirmed partial responses to cabozantinib",
                "1 patient with extraskeletal myxoid chondrosarcoma (EMC)",
            ],
        ),
        (
            "PMC7674086",
            4,
            ["partial responses (11%)", "extraskeletal myxoid chondrosarcoma (n=1)"],
        ),
    ]:
        a = t(article(k).getroot())
        p = " ".join(pages(k)[3:5]) if k == "PMC7674086" else pages(k)[i]
        for v in strings:
            assert v in p and v in a, (v, v in p, v in a)
    k = "PMC2716936"
    p = pages(k)
    a = article(k)
    assert len(p) == 9 and "Chondrosarcoma 2" in p[3]
    assert "AppendixTableA3(onlineonly)" in p[4].replace(" ", "")
    assert "myxoid" not in "".join(p).lower()
    assert "Extraskeletal myxoid chondrosarcoma SD 1" in [t(z) for z in a.xpath("//tr")]
    k = "PMC11443219"
    assert "myofibroblastic sarcoma and extraskeletal myxoid chondrosarcoma" in t(
        article(k).getroot()
    )
    p = pages(k)
    assert "myofibroblastic sarcoma and extraskeletal myxoid chondrosarcoma" in p[3]
    assert "Extraskeletal" not in p[5] and "Figure 3." in p[5]
    with pm.open(raw / (k + "ep.pdf")) as book:
        pix = book[4].get_pixmap(
            matrix=pm.Matrix(3.75, 3.75), clip=pm.Rect(50, 69, 370, 249)
        )
        xs = [401, 870]
        ys = [413, 439, 466, 492, 518]

        def closest(bar, swatches):
            return min(range(10), key=lambda i: math.dist(bar, swatches[i]))

        swatches = [pix.pixel(x, y) for x in xs for y in ys]
        assert closest(pix.pixel(211, 105), swatches) == 3
        rows = [43 + round(i * 15.36) for i in range(40)]
        groups = [closest(pix.pixel(168, y), swatches) for y in rows]
        assert groups[4] == 3 and groups.count(3) == 1, groups
        assert [groups.count(i) for i in range(10)] == [1, 3, 4, 1, 3, 1, 10, 8, 8, 1]
    im = Image.open(raw / "11443219-ccr-23-3983_f3.jpg").convert("RGB")
    sw = [im.getpixel((x, y)) for x in [245, 543] for y in [256, 273, 289, 306, 322]]
    assert closest(im.getpixel((150, 60)), sw) == 3


if __name__ == "__main__":
    rows = list(csv.DictReader(Path("recovery.csv").read_text().splitlines()))
    assert len({r["pmcid"] for r in rows}) == len(rows) == 5
    for col, n in [
        ("standalone_text", 3),
        ("standalone_visual", 4),
        ("pmc_article", 5),
    ]:
        assert sum(int(r[col]) for r in rows) == n
    assert [r["pmcid"] for r in rows if r["standalone_visual"] == "0"] == ["PMC2716936"]
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    print(
        "Five previously positive trial reports. PDF text 3, with figures 4, PMC with online tables and figures 5."
    )
