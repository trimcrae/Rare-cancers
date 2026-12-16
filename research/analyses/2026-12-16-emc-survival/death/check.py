"""Verify the Canter counts, profile of published models and plotted results.

The optional directory holds the named original files. Risk labels are separate
transcriptions for human checking. No individual event times are recovered.
"""

import csv
import hashlib
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent


def load(key):
    with (here / (key + ".csv")).open() as f:
        return list(csv.DictReader(f))


counts = load("counts")
models = load("models")
links = load("links")
risk = load("risk")
claims = load("checks")
manifest = json.loads((here / "sources.json").read_text())
assert len(claims) == len({x["id"] for x in claims})
assert {c["report"] for c in claims} <= {
    x["doi"] for x in manifest["identifiers"].values()
}
assert 2265 - 148 - 19 - 55 - 2 == 2041
assert len(counts) == 76
raw = {(int(x["table"]), int(x["publisher_row"])): int(x["reported_n"]) for x in counts}


def series(tbl, start, length):
    return [raw[tbl, k] for k in range(start, start + length)]


assert sum(series(1, 12, 10)) == 2043 == 2265 - 148 - 19 - 55
for i, n in [(1, 2), (4, 2), (6, 6), (22, 4), (28, 4), (39, 4)]:
    assert sum(series(1, i, n)) == 2041
for i, n in [(1, 2), (4, 7), (11, 9), (20, 4), (26, 4), (34, 3)]:
    assert sum(series(2, i, n)) == 181
assert series(1, 39, 4) == [1486, 135, 239, 181]
assert 239 + 181 == 420 and 239 + 182 == 421 and 1486 + 135 + 421 == 2042
assert series(2, 34, 3) == [105, 59, 17]
assert 105 + 59 + 17 == 181 and 106 + 59 + 17 == 182
assert raw[1, 19] == 33 + 1 and raw[2, 18] == 7
assert round(3300 / 2041) == 2 and round(700 / 181) == round(700 / 182) == 4
assert round(700 / 33, 1) == 21.2
assert [k for k in range(8) if round(k * 100 / 59) == 10] == [6]
assert [k for k in range(8) if k * 100 // 59 == 10] == [6]
assert not any(round(k * 100 / 59) in (18, 35) for k in range(60))
assert all(k * 100 // 59 == r for k, r in [(11, 18), (21, 35), (28, 47)])
assert 46 - (29 + 15) == 2 and round(2900 / 105) == 28 and round(2900 / 106) == 27
assert 2041 - sum(series(1, 26, 2)) == 17 and 181 - sum(series(2, 24, 2)) == 1
assert sum(series(1, 29, 2)) == 568 and 2041 - 1391 - 82 == 568
assert round(100 * 667 / 171) == 390 and round(100 * 59 / 171) == 35
assert all(round(100 * x / 667) == 16 for x in (105, 106))
assert 59 * 100 // 171 == 34
assert round(18100 / 2041, 2) == 8.87 and round(18200 / 2041, 2) == 8.92


def mismatches(tbl, n):
    return [
        r["item"]
        for r in counts
        if int(r["table"]) == tbl
        and abs(100 * int(r["reported_n"]) / n - float(r["reported_percent"]))
        > (0.05 if "." in r["reported_percent"] else 0.5)
    ]


assert not mismatches(1, 2041)
assert len(mismatches(2, 181)) == len(mismatches(2, 182)) == 4
for n in [181, 182]:
    print("Different from nearest printed rounding at", n, mismatches(2, n))


def symmetric(h, l, u):
    return (l - 0.005) * (u - 0.005) <= (h + 0.005) ** 2 and (h - 0.005) ** 2 <= (
        l + 0.005
    ) * (u + 0.005)


def triple(m):
    return [float(m[k]) for k in ["hr", "low", "high"]]


assert len(models) == 22 and all(symmetric(*triple(m)) for m in models)
assert triple(models[4]) == [4.62, 2.26, 9.43]
assert not symmetric(4.62, 1.55, 4.63)
assert triple(models[-1]) == [1.90, 1.26, 2.87]
# Unit-weight ordinary unpenalized Cox information bound for one binary coefficient
se = math.log(2.875 / 1.255) / (2 * 1.96)
assert se < 2 / math.sqrt(59)
print(
    "Widest Wald SE after rounding",
    se,
    "ordinary model-based SE lower bound",
    2 / math.sqrt(59),
)

rsets = {
    (r["version"], r["panel"], r["group"], int(r["year"])): int(r["at_risk"])
    for r in risk
}
assert len(rsets) == len(risk) == 153


def totals(v, a):
    years = sorted({yr for k, b, g, yr in rsets if k == v and b == a})
    groups = {g for k, b, g, yr in rsets if k == v and b == a}
    rows = [[rsets[v, a, g, yr] for yr in years] for g in groups]
    assert all(row == sorted(row, reverse=True) for row in rows)
    return [sum(nums) for nums in zip(*rows, strict=True)]


for k in ("PMC", "Springer"):
    assert totals(k, "all") == [2041, 1096, 543, 248, 99]
    assert totals(k, "site") == (
        [2041, 1096, 543, 248, 99] if k == "PMC" else [2041, 1623, 1260, 957, 701, 543]
    )
    for axis, n in [("size", 101), ("margin", 82)]:
        gaps = [x - y for x, y in zip(totals(k, "site"), totals(k, axis), strict=True)]
        assert gaps == sorted(gaps, reverse=True) and gaps[0] == n and gaps[-1] >= 0
for (v, a, g, y), n in rsets.items():
    if v == "PMC" and a != "landmark" and y in (0, 10):
        assert rsets["Springer", a, g, y] == n
assert totals("PMC", "landmark") == [1662, 806, 349, 145, 41]
assert totals("Springer", "landmark") == [1607, 1261, 948, 684, 474, 349]
diff = [
    n - m
    for n, m in zip(
        totals("Springer", "site")[1:], totals("Springer", "landmark")[:-1], strict=True
    )
]
assert diff == [16, -1, 9, 17, 69]
assert Counter(r["access"] for r in links) == {"XML": 17, "HTML": 3, "pending": 54}
assert len(links) == 74 and sum(int(r["citedin"]) for r in links) == 25


def verify(d):
    import numpy as np
    from lxml import html
    from PIL import Image

    for name, rec in manifest["items"].items():
        if "sha256" in rec:
            assert (
                hashlib.sha256((d / name).read_bytes()).hexdigest() == rec["sha256"]
            ), name

    def doc(k):
        return ET.parse(d / k)

    def data(k):
        return json.loads((d / k).read_bytes())

    def texto(x):
        return " ".join(" ".join(x.itertext()).split())

    def hs(k):
        return " ".join(html.parse(str(d / k)).find(".//main").text_content().split())

    root = doc("PMC2605207")
    tabs = root.findall(".//table-wrap")
    for t in (1, 2):
        rows = html.parse(str(d / ("pt" + str(t)))).findall(".//tr")
        archived = [
            ["".join(x.itertext()).strip() for x in tr][-2:]
            for tr in tabs[t - 1].iter("tr")
        ]
        archived = [r for r in archived if len(r) == 2 and r[-1] and r[-1] != "%"]
        observed = []
        for r in counts:
            if int(r["table"]) != t:
                continue
            parts = [
                " ".join(x.text_content().split())
                for x in rows[int(r["publisher_row"])]
            ]
            assert (parts[-3], parts[-2].replace(",", ""), parts[-1]) == (
                r["item"],
                r["reported_n"],
                r["reported_percent"],
            )
            observed.append([r["reported_n"], r["reported_percent"]])
        assert observed == archived, (t, observed, archived)
    assert "extraskeletal myxoid chondrosarcoma 33/34" in hs(
        "pt1"
    ) and "mesenchymal chondrosarcoma 1/34" in hs("pt1")
    assert "extraskeletal myxoid chondrosarcoma 7/7" in hs("pt2")
    assert "Characteristics of 181" in hs("pt2") and "n = 182" in hs("pt2")
    for i in [3, 4, 5]:
        assert "0.05 level" in hs("pt" + str(i)) and "0.10 level" in texto(tabs[i - 1])
        open_rows = html.parse(str(d / ("pt" + str(i)))).findall(".//tr")
        for m in models:
            if int(m["table"]) != i:
                continue
            row = open_rows[int(m["publisher_row"])]
            assert [
                float(a) for a in re.findall(r"\d+\.\d+", row[-1].text_content())
            ] == triple(m)
            assert " ".join(row[0].text_content().split()) == m["comparison"]
        from_xml = [
            [float(a) for a in re.findall(r"\d+\.\d+", texto(row[-1]))]
            for row in tabs[i - 1].iter("tr")
            if len(row)
        ]
        assert [r for r in from_xml if len(r) == 3] == [
            triple(m) for m in models if int(m["table"]) == i
        ]
    for k in [
        "181 (9%)",
        "105 patients (58%)",
        "59 (32%)",
        "2% were extremity",
        "extraskeletal myxoid chondrosarcoma 10%",
    ]:
        assert k in hs("publisher") and k in texto(doc("pubmed").find(".//Abstract")), k
    a = texto(root.find("body"))
    for val in [
        "29 of 106",
        "182 DOD",
        "569 R1",
        "twenty-two patients",
        "1.55 – 4.63",
        "106 versus 59",
        "421",
        "432",
        "0.05 level",
        "all 29 subtypes",
    ]:
        assert (
            val.lower() in a.lower() or val == "421" and "Four hundred twenty-one" in a
        ), val
    assert not doc("pubmed").findall(".//CommentsCorrections")
    assert data("updates")["message"]["total-results"] == 0
    assert len(root.findall(".//supplementary-material")) == 0
    for i in range(1, 6):
        assert "Kaplan-Meier" in texto(root.findall(".//fig")[i - 1])
        assert ("Kaplan–Meier" if i == 1 else "Cumulative incidence") in hs(
            "pf" + str(i)
        )
    # Bound each central line using measured y ticks and the pixel tolerance.
    img = np.asarray(Image.open(d / "sfig1"))
    assert img.shape == (302, 368)
    assert np.all(img[[13, 234], 54] < 213)
    for cx, lo, hi in [(142, 0.92, 0.96), (350, 0.75, 0.80)]:
        px = np.where(img[6:112, cx - 1 : cx + 2] < 150)[0] + 6
        assert (
            px.size and lo < (234 - max(px) - 2) / 221 < (234 - min(px) + 2) / 221 < hi
        )
    im = np.asarray(Image.open(d / "sfig5"))
    assert im.shape == (339, 369)
    assert np.all(im[[13, 249], 102] < 213)
    for start, end, lo, hi in [(174, 207, 0.06, 0.08), (211, 239, 0.025, 0.045)]:
        py = np.where(im[start:end, 349:361] < 170)[0] + start
        assert (
            py.size
            and lo
            < 0.3 * (249 - max(py) - 2) / 236
            < 0.3 * (249 - min(py) + 2) / 236
            < hi
        )
    assert "1975 and 2006" in texto(doc("PMC2779719").find("body"))
    assert "2000 and 2013" in texto(doc("PMC4015728").find("body"))
    assert "primary tumors with central localization" in texto(
        doc("PMC7308468").find("body")
    )
    assert "extremity (3%)" in texto(doc("PMC13303568").find("body"))
    assert "half recur more than five years" in texto(doc("PMC4574518").find("body"))
    assert {x.text for x in doc("elink").findall(".//Link/Id")} == {
        r["pmid"] for r in links if r["citedin"] == "1"
    }
    assert {x["id"].split("/")[-1] for x in data("cites")["results"]} == {
        r["openalex"] for r in links if r["openalex"]
    }
    for r in links:
        if r["access"] == "pending":
            continue
        key = r["pmcid"]
        if r["access"] == "XML":
            t = doc(key)
            ref = t.find('.//ref[@id="' + r["ref"] + '"]')
            assert ref is not None and any(
                r["ref"] in x.get("rid", "").split() for x in t.iter("xref")
            )
        else:
            t = html.parse(str(d / (key + "html")))
            ref = t.find('.//li[@id="' + r["ref"] + '"]')
            assert ref is not None and any(
                x.get("href") == "#" + r["ref"] for x in t.iter("a")
            )
        assert re.search(
            "18830667|s10434-008-0163-0|low.grade soft tissue sarcoma die",
            texto(ref),
            re.IGNORECASE,
        ), r


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
print(
    "Canter checks",
    len(claims),
    "counts",
    len(counts),
    "intervals",
    len(models),
    "risk labels",
    len(risk),
    "citation contexts",
    sum(r["access"] != "pending" for r in links),
)
