"""Offline audit of ledgers. Pass a receipt directory for source and chart checks."""

import csv
import hashlib
import json
import re
import sys
from math import comb
from pathlib import Path
from statistics import median

P = Path(__file__).resolve().parent
sources = json.loads((P / "sources.json").read_text())
items = sources["items"]
ids = sources["identifiers"]
reports = {"38162483": (23, 26), "36720511": (20, 17), "34446510": (11, 19)}


def read(name):
    with (P / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


checks = read("checks")
refs = read("references")
coverage = read("coverage")
history = read("history")
hits = read("search")
edges = read("passages")
assert [r["id"] for r in checks] == [f"jicourse-{i:02}" for i in range(1, 55)]
assert all(all(row.values()) for row in checks + coverage)
assert len(edges) == len({(r["cited"], r["citing"]) for r in edges}) == 32
assert len(hits) == 202 and len(refs) == 62
for m, (n, r) in reports.items():
    assert "pmid:" + m in ids
    assert sum(t["report"] == "pmid:" + m for t in checks) == n
    assert [int(t["reference"]) for t in refs if t["report"] == "PMID:" + m] == list(
        range(1, r + 1)
    )
    assert {t["area"] for t in coverage if t["record"] == "PMID:" + m} == {
        "text",
        "tables",
        "figures",
        "results",
        "linked sources",
        "supplements",
    }
assert all("sha256" in items[k] for r in refs + edges for k in r["receipt"].split())
assert all(t["source"] in ids.values() for t in refs if t["pmid"] or t["doi"])
assert all(t["source"] in ids.values() for t in edges)
assert [t["age"] for t in history] == ["M/61", "M/71", "M/54", "M/68", "M/47"]
assert median(int(t["age"][2:]) for t in history) == 61
assert all("GTA" in row["treatment"] for row in history)
neg = [t for t in history if t["recurrence"] == t["metastasis"] == "N"]
assert len(neg) == 4 and [t["follow_up"] for t in neg] == ["2y", "2.5y", "NA", "NA"]
assert round(330 / 3.5, 1) == 94.3 and round(113 / 3.5, 1) == 32.3
assert round(100 - 65 - 23.7, 1) == 11.3
assert [
    round(100 * x / y)
    for x, y in [(18, 51), (9, 22), (10, 51), (9, 22), (40, 83), (35, 76), (25, 30)]
] == [35, 41, 20, 41, 48, 46, 83]
assert not any(round(100 * x / 30) == 14 for x in range(31))
assert 23 + 10 == 33 and 33 + 8 == 41 and 143 / 12 > 10
mass = [comb(22, i) * comb(51, 19 - i) for i in range(20)]
assert sum(mass) == comb(73, 19)
assert round(sum(q for q in mass if q <= mass[9]) / sum(mass), 3) == 0.081
assert 36 / 10 == 3.6 and round(30.8 / 11, 1) == 2.8 and 36 + 30.8 == 66.8
assert [round(29 * 365.25 / 12 / 7 / t, 1) for t in (18, 19)] == [7.0, 6.6]
volumes = [401, 373, 293, 173, 120, 62, 52, 22, 16, 9, 5, 4]
assert sorted(volumes, reverse=True) == volumes
assert round((1 - volumes[3] / volumes[0]) * 100, 1) == 56.9
assert round(volumes[-1] / volumes[0] * 100, 3) == 0.998
assert 3.5 / 401.5 < 0.01 < 4.5 / 400.5
assert (1669 - 1) // 3 + 1 == 557 and (1669 - 1) % 3 == 0
assert 94 + 89 + 92 == 275


def replay(raw):
    from lxml import etree as et
    from PIL import Image

    def data(k):
        return (raw / k).read_bytes()

    def xml(k):
        return et.fromstring(data(k))

    def txt(v):
        return " ".join("".join(v.itertext()).split())

    for k, v in items.items():
        if "sha256" in v:
            assert hashlib.sha256(data(k)).hexdigest() == v["sha256"], k
        else:
            assert "error" in v
    for key in ("updPMC10756670", "updPMC8395296", "fixpel"):
        assert json.loads(data(key))["message"]["total-results"] == 0
    a = {
        v.findtext(".//PMID"): v
        for k in ("first", "second", "third", "pelrefs")
        for v in xml(k).iter("PubmedArticle")
    }
    assert not any(a[m].findall(".//CommentsCorrections") for m in reports)
    assert [t["index_id"] for t in hits] == [
        r["id"] for r in json.loads(data("epmem"))["resultList"]["result"]
    ]
    ji = xml("PMC10756670")
    j = txt(ji.find("body"))
    assert all(
        x in j
        for x in (
            "52-year-old",
            "53-year-old",
            "Anlotinib",
            "41% to 20%",
            "approximately 40%",
        )
    )
    assert [txt(x) for x in ji.xpath("//body//p//sup")] == ["12", "9"]
    assert len(ji.xpath("//fig")) == 4
    for row, t in zip(ji.xpath("//tr")[1:], history, strict=True):
        assert list(map(txt, row)) == list(t.values())[1:-1]
    z = xml("PMC3961448").xpath('//sec[title="Case 1"]')[0]
    assert "8×6×6" in txt(z) and not re.search(
        "follow|recur|metasta", txt(z), re.IGNORECASE
    )
    assert "focal expression of desmin" in txt(xml("PMC9052449"))
    assert "One patient underwent surgery" in txt(a["24703573"])
    assert "endopelvic" in txt(a["30325000"])
    assert "proximal extremity or limb girdle" in txt(a["10366145"])
    dr = xml("PMC2779719").xpath("//table-wrap")[1]
    assert "Distant20% (10)41% (9)" in txt(dr)
    assert "Postoperative RT10 Preoperative RT23" in txt(
        xml("PMC7771031").find(".//table-wrap")
    )
    pel = et.HTML(data("pmcpel").decode())
    h = txt(pel)
    assert all(
        x in h
        for x in (
            "36 Gy in 10",
            "30.8 Gy equivalent",
            "120 mg/body/course",
            "100 mg/body after three courses",
            "19 courses",
            "6 years after the original diagnosis",
            "7 years after the start",
        )
    )
    assert len(pel.xpath("//figure")) == 7
    # Count filled shafts and pairs of edges on hollow shafts across three rows.
    im = Image.open(raw / "pmcpel4").convert("L")
    assert im.size == (646, 230)
    for y in (181, 185, 188):
        line = "".join("x" if im.getpixel((x, y)) < 145 else "." for x in range(646))
        dark = [x.start() for x in re.finditer("x+", line) if x.start() > 50]
        assert len([x for x in dark if x < 140]) == 5
        hollow = [x for x in dark if x >= 140]
        assert len(hollow) == 40 and all(
            3 <= b - a <= 5 for a, b in zip(hollow[::2], hollow[1::2])
        )
        assert hollow[::2] == [
            147,
            158,
            168,
            178,
            186,
            195,
            205,
            214,
            227,
            240,
            254,
            267,
            279,
            297,
            313,
            329,
            346,
            367,
            386,
            408,
        ]
    assert "15 years were 82%, 65%, and 58%" in txt(xml("PMC2779719"))
    assert "28 patients with follow-up data was 17.8 months" in txt(xml("PMC2779719"))
    assert "143 months" in txt(xml("PMC7771031"))
    assert "3 years in a 55-year-old" in txt(xml("PMC9052449"))
    assert txt(xml("PMC12504171").find("body")).count("a total of 19 courses") == 2
    assert "17 cm" in txt(xml("PMC12376927").find("body"))
    ix = xml("PMC8395296")
    assert len(ix.xpath("//fig")) == 1
    assert "multiple bilateral pulmonary metastases" in txt(ix)
    assert "stable for 3 years" in txt(ix) and "c.1669 T>G" in txt(ix)
    assert "codon 579" in txt(a["9797363"])
    assert (
        "DTIC" in txt(a["3585441"].find(".//Abstract"))
        and "ifosfamide" not in txt(a["3585441"].find(".//Abstract")).lower()
    )
    print("Receipts, source anchors and Figure 5 arrow counts verified.")


if len(sys.argv) > 1:
    replay(Path(sys.argv[1]))
print("Three articles, 54 checks, 62 references and arithmetic verified.")
