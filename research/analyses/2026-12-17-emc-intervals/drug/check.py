"""Replay source comparisons and inspect the optional local receipt cache."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from scipy.stats import binomtest, chi2_contingency, fisher_exact

ROOT = Path(__file__).resolve().parent
PMIDS = [
    "42165400",
    "41630035",
    "35527786",
    "31665941",
    "31123606",
    "28526720",
    "28571564",
    "28260930",
    "40358615",
    "42512423",
    "30889920",
]
receipts = json.loads((ROOT / "sources.json").read_text())


def read(name):
    with (ROOT / name).open() as f:
        rows = list(csv.DictReader(f))
    assert all(all(row.values()) for row in rows)
    return rows


checks = read("checks.csv")
coverage = read("coverage.csv")
assert [r["id"] for r in checks] == [f"drug-{i:02}" for i in range(1, 39)]
assert {r["report"] for r in checks} == {
    ("pmid:40358615" if i == "40358615" else receipts["identifiers"][i]["doi"])
    for i in PMIDS
}
assert {r["record"] for r in coverage} == {"PMID:" + i for i in PMIDS}
for p in PMIDS:
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + p} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "results",
        "linked sources",
    }
assert {r["outcome"] for r in coverage} == {"Checked", "Unresolved", "Not applicable"}


def pct(n, d):
    return round(100 * n / d, 1)


def possible(d, p):
    return [n for n in range(d + 1) if round(100 * n / d) == p]


# Stacchiotti response analysis and figure scale, allowing two pixels per marker.
assert 21 + 5 == 26 and 23 - 1 == 22
assert [pct(4, d) for d in (26, 23, 22)] == [15.4, 17.4, 18.2]
assert pct(20, 22) == 90.9
assert all(not possible(26, p) for p in [18, 91, 30, 9])
assert possible(23, 30) == [7] and possible(23, 9) == [2]
assert [round(100 * n / 26) for n in (9, 6, 5)] == [35, 23, 19]


def scale(x, start, end):
    return 40 * (x - start) / (end - start)


lo = scale(493.5, 276, 736)
hi = scale(497.5, 272, 732)
assert 4 / 22 * 100 < lo < 5 / 26 * 100 < hi
assert round(lo, 1) == 18.9 and round(hi, 1) == 19.6
assert 660 - 578 == 82 and 82 - 10 - 6 - 4 - 14 - 8 == 40
assert 120 + 86 + 114 == 320 and 1.10 < (0.69 + 1.52) / 2 < 1.11
w = [61.18, 15.59, 23.24]
assert round(sum(a * b for a, b in zip(w, [1, 1.72, 0.98])) / sum(w), 3) == 1.108
assert 351 - 1 - 1 - 10 - 309 + 28 == 45 + 13 == 58
assert 45 + 13 + 5 + 3 == 66
assert [pct(n, 123) for n in [65, 58, 13, 47]] == [52.8, 47.2, 10.6, 38.2]
assert 133 - 3 - 7 == 123 and 3 + 5 == 8
assert 15 + 1 == 16 and 4 + 3 + 2 + 2 + 1 + 1 == 13 and round(2 / 12 * 100) == 17

# Treated, randomized and crossover populations.
a = [14, 7, 3, 3, 2, 3, 2, 1, 1, 1, 0]
b = [8, 10, 3, 2, 3, 1, 0, 1, 0, 0, 1]
control = [10, 11, 3, 2, 3, 2, 0, 4, 0, 0, 1]
assert list(map(sum, [a, b, control])) == [37, 29, 36]
assert 39 + 37 == 76 and 37 + 36 == 73 and 39 + 30 == 69 and 37 + 29 == 66
assert 36 - 5 == 31 and 31 - 2 == 29 and 66 - 22 - 17 == 27
assert [round(a[i] / 37 * 100) for i in (1, 2, 3)] == [19, 8, 8]
assert [round((a[i] + control[i]) / 73 * 100) for i in (1, 2, 3)] == [25, 8, 7]


def chi(first, second):
    return round(float(chi2_contingency([first, second])[1]), 3)


assert chi(a, b) == 0.657
assert chi([23, 8, 2, 4], [18, 8, 0, 3]) == 0.613
assert chi([23, 8, 2], [18, 8, 0]) == 0.406


def exact(n, m, x, y):
    return round(float(fisher_exact([[x, n - x], [y, m - y]])[1]), 3)


assert [exact(37, 29, x, y) for x, y in [(21, 17), (22, 16), (33, 29)]] == [
    1,
    0.804,
    0.125,
]
assert exact(36, 30, 6, 2) == 0.275 and exact(36, 30, 25, 22) == 0.790
for n, d, l, h in [
    (6, 36, 6.4, 32.8),
    (2, 30, 0.8, 22.1),
    (25, 36, 51.9, 83.7),
    (22, 30, 54.1, 87.7),
]:
    assert [round(100 * t, 1) for t in binomtest(n, d).proportion_ci()] == [l, h]
assert 28 + 23 == 51 and 14 + 17 == 31 and 10 + 4 == 14
assert [round(100 * k / d) for d in [66, 51] for k in [31, 14]] == [47, 21, 61, 27]
assert 22 + 19 == 19 + 22 == 6 + 16 + 11 + 8 == 41 and pct(66 - 41, 66) == 37.9
assert 18 + 12 + 20 == 28 + 22 == 8 + 22 + 10 + 10 == 50
assert 12 + 25 + 19 + 10 == 36 + 30 == 66
for med, p3, p6, p12 in [
    (5.6, 65.9, 40.5, 18.2),
    (7.4, 90.5, 60.3, 40.2),
    (4.6, 57.6, 19.2, 9.6),
    (2.9, 47.3, 33.1, 16.6),
]:
    assert p3 >= p6 >= p12
    for month, p in zip((3, 6, 12), (p3, p6, p12)):
        assert (med > month) == (p > 50)
assert 8 != 6 + 0 and 1 == 1 + 0
assert pct(10, 69) == 14.5 and round(1000 / 69) == 14


def content(x):
    return " ".join("".join(x.itertext()).split())


def archived(raw):
    import fitz

    for k, r in receipts["items"].items():
        if r["sha256"]:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"], k

    def index(k):
        return json.loads((raw / k).read_text())

    entries = {j["id"]: j for j in index("indexed")["resultList"]["result"]}
    anchors = [
        "NCT05836571",
        "Stacchiotti S201930915 cyclesNR",
        "Statistically non-significant",
        "indolent natural history",
        "1/8 ESMC",
        "Thirty‐one patients",
        "chondrosarcomaPazopanib, sunitinib",
        "TFC12-CHN",
        "two confirmed objective responses",
        "Adaptive and histology-specific trial designs",
        "three of eight patients with chondrosarcoma",
    ]
    for i, (p, needle) in enumerate(zip(PMIDS, anchors, strict=True)):
        j = entries[p]
        assert not j.get("commentCorrectionList")
        assert index("notice" + str(i))["message"]["total-results"] == 0
        x = ET.parse(raw / j["pmcid"])
        assert x.findtext('.//article-id[@pub-id-type="pmid"]') == p
        assert needle in content(x.getroot()), p
        assert len(x.findall(".//table-wrap")) == [2, 5, 5, 3, 2, 2, 4, 2, 3, 3, 3][i]
        assert len(x.findall(".//fig")) == [0, 4, 1, 1, 1, 5, 0, 0, 3, 2, 5][i]
        if i == 9:
            assert sum(content(z) == "88" for z in x.findall(".//xref")) == 6
        if i in (8, 9, 10):
            assert not re.search(
                "extraskeletal myxoid|NR4A3", content(x.getroot()), re.IGNORECASE
            )
    assert (
        "grade 3 adverse events were hypertension"
        in entries["31331701"]["abstractText"]
    )
    assert (
        entries["31579002"]["commentCorrectionList"]["commentCorrection"][0]["id"]
        == "31331701"
    )
    assert "37 in the trabectedin group" in entries["25795406"]["abstractText"]
    assert "Thirty patients crossed over" in entries["26845175"]["abstractText"]
    assert "TAF2N-CHN in 3" in entries["11679947"]["abstractText"]
    assert "median follow-up of 8.5 months" in entries["24703573"]["abstractText"]
    reg = index("ct05836571")["protocolSection"]
    assert reg["statusModule"]["overallStatus"] == "ACTIVE_NOT_RECRUITING"
    assert reg["designModule"]["enrollmentInfo"] == {"count": 66, "type": "ESTIMATED"}
    assert "extraskeletal myxoid" in reg["eligibilityModule"]["eligibilityCriteria"]
    assert (
        index("trial1")["protocolSection"]["designModule"]["enrollmentInfo"]["count"]
        == 96
    )
    for k, s in [
        ("PMC7308468", "stable disease in 16 patients"),
        ("PMC7674086", "48% (95% CI 41 to 55)"),
        ("PMC5574947", "ESMC"),
        ("PMC4946242", "EMCS15.613.0SD"),
        ("PMC7286446", "Blood bilirubin increased6 (8.7)"),
        ("PMC3879193", "partial response (PR) = 4"),
        ("PMC2779719", "32 evaluable courses"),
        ("PMC9058915", "Histology-driven trials displayed"),
    ]:
        assert s in content(ET.parse(raw / k).getroot()), k
    assert len(index("figshare8")) == 3
    for z, tag in zip(
        sorted(raw.glob("ccr*.docx")),
        ["Representativeness", "Dose Delays", "Cardiovascular Markers"],
        strict=True,
    ):
        with ZipFile(z) as f:
            data = content(ET.fromstring(f.read("word/document.xml")))
            assert tag in data and "chondrosarcoma" not in data.lower()
    pix = fitz.Pixmap(str(raw / "12967_2026_7775_Fig2_HTML.jpg"))
    assert (pix.width, pix.height) == (750, 1015)
    assert [x for x in range(440, 545) if pix.pixel(x, 561)[0] < 110] == list(
        range(493, 499)
    )
    assert all(pix.pixel(x, 970)[0] < 110 for x in [274, 734])
    with fitz.open(raw / "5553952.pdf") as pdf:
        assert (
            "Extraskeletal myxoid chondrosarcoma, n (%) 2 (3) 2 (5) 0 (0) 0 (0)"
            in " ".join(pdf[4].get_text().split())
        )
    with fitz.open(raw / "supptab.pdf") as pdf:
        s = " ".join(pg.get_text() for pg in list(pdf)[4:])
        assert "Blood bilirubin increased" in s
        pairs = [(int(n), int(p)) for n, p in re.findall(r"(\d+)\s*\(\s*(\d+)\)", s)]
        assert len(pairs) == 156
        errors = []
        rounding = []
        for n in range(26):
            line = pairs[6 * n : 6 * n + 6]
            if n == 14:
                assert line == [(8, 12), (1, 1), (6, 15), (1, 3), (0, 0), (0, 0)]
            for col in (0, 1):
                if line[col][0] != line[col + 2][0] + line[col + 4][0]:
                    errors.append((n, col))
            for (count, p), den in zip(line, [69, 69, 39, 39, 30, 30]):
                if round(100 * count / den) != p:
                    rounding.append((n, count, p))
        assert errors == [(14, 0)]
        assert rounding == [(i, 10, 15) for i in [4, 6, 23, 24]]


if len(sys.argv) > 1:
    archived(Path(sys.argv[1]))
print(f"{len(checks)} checks and {len(coverage)} coverage entries verified")
