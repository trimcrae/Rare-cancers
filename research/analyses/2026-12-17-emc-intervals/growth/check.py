"""Offline review of the pulmonary packet, with optional public receipt replay."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = [
    "21732122",
    "22761121",
    "21750417",
    "24697744",
    "41426591",
    "18830667",
    "32379517",
    "22925697",
    "26018522",
    "33713576",
    "40761191",
    "39819129",
    "30197662",
    "34470448",
]
TABLE = [
    [0, 0, 0, 1, 0, 1],
    [8, 5, 1, 2, 0, 16],
    [15, 3, 1, 1, 1, 21],
    [4, 3, 0, 0, 0, 7],
    [3, 1, 0, 0, 3, 7],
    [30, 12, 2, 4, 4, 52],
]


def read(name, headers):
    with (HERE / name).open(encoding="utf8") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == headers.split()
        data = list(reader)
    assert data and all(all(row.values()) and None not in row for row in data)
    return data


def choices(percent, n):
    return [i for i in range(n + 1) if abs(100 * i / n - percent) < 0.05]


def verify():
    reports = json.loads((HERE / "sources.json").read_text())
    checks = read(
        "checks.csv",
        "id report stream domain locator reported test status reader_guidance root",
    )
    cov = read("coverage.csv", "record area locator assessment outcome")
    edges = read("passages.csv", "origin citing locator comparison root")
    assert [c["id"] for c in checks] == [f"growthb-{i:02}" for i in range(1, 93)]
    assert {c["report"] for c in checks} == {
        reports["identifiers"][i]["doi"] for i in MAIN
    }
    assert all(
        c["stream"] in ["mixed_context", "secondary", "primary", "downstream"]
        and c["status"]
        in ["compatible", "conflict_as_printed", "conditional", "unresolved"]
        for c in checks
    )
    assert {r["record"] for r in cov} == {"PMID:" + x for x in MAIN}
    for i in MAIN:
        assert {r["area"] for r in cov if r["record"] == "PMID:" + i} == {
            "text",
            "tables",
            "figures",
            "supplements",
            "linked sources",
            "results",
        }
        assert all(k + i in reports["items"] for k in ("ep", "cit", "cr", "upd"))
    assert {r["outcome"] for r in cov} == {"Checked", "Unresolved", "Not applicable"}
    for e in edges:
        assert all(
            e[k].split(":")[1] in reports["identifiers"] for k in ("origin", "citing")
        )
        assert any(c["root"] == e["root"] for c in checks)
    for item in reports["items"].values():
        assert (
            item["url"].startswith("http")
            and re.fullmatch("[a-f0-9]{64}", item["sha256"])
            and item["checked"]
        )
    assert [choices(p, 261) for p in [48.7, 39.8, 20.7, 16.1, 10.7, 17.2]] == [
        [x] for x in [127, 104, 54, 42, 28, 45]
    ]
    assert sum([8, 24, 20]) == 52 and sum([21, 99, 141]) == 261
    assert choices(26.9, 52) == [14] and round(100 * 15 / 52, 1) == 28.8
    assert round(100 * (6 + 17) / 52) == 44 and 26 / 52 == 0.5
    assert [
        (a, n, b, 48 - n)
        for n in range(1, 48)
        for a in choices(46.7, n)
        for b in choices(72.7, 48 - n)
    ] == [(7, 15, 24, 33)]
    assert all(sum(row[:-1]) == row[-1] for row in TABLE)
    assert all(sum(col[:-1]) == col[-1] for col in zip(*TABLE, strict=True))
    assert [sum(r[:2]) for r in TABLE] == [0, 13, 18, 7, 4, 42]
    assert sum(sum(row[:4]) for row in TABLE[:4]) == 44
    assert 117 - 112 - 3 == 2 and 112 - 15 - 2 - 2 == 52 + 41
    assert sum([65, 3, 1, 1, 5, 2, 16]) == 93
    assert (181 + 1) // 2 - 105 // 2 - 59 // 2 == 10
    assert 306 + 2 * 112 + 3 * 37 == 641 > sum([268, 51, 74, 10, 127, 110]) == 640
    assert [
        [n for n in range(1, 36) if round(100 * count / n) == pct]
        for count, pct in [(18, 51), (4, 18)]
    ] == [[35], [22]]
    q = [4.1, 33.9, 59.2, 60, 73.4, 81.7]
    assert sorted(q) == q
    if len(sys.argv) > 1:
        replay(Path(sys.argv[1]), reports)
    print(
        len(checks),
        "tests,",
        len(cov),
        "coverage entries,",
        len(edges),
        "linked passages",
    )


def replay(raw, sources):
    import fitz
    from lxml import etree, html

    for k, m in sources["items"].items():
        data = (raw / k).read_bytes()
        assert (
            hashlib.sha256(data).hexdigest() == m["sha256"] and len(data) == m["bytes"]
        ), k

    def load(key):
        return json.loads((raw / key).read_text())

    def ep(i):
        return load("ep" + str(i))["resultList"]["result"][0]

    for i in MAIN:
        assert (
            ep(i)["id"] == i
            and ep(i)["doi"].lower() == sources["identifiers"][i]["doi"]
        )
        assert not ep(i).get("commentCorrectionList")
        assert load("upd" + i)["message"]["total-results"] == 0
        assert load("cit" + i)["request"]["id"] == i
        assert not load("cr" + i)["message"].get("update-to")

    def pdf(k):
        return fitz.open(stream=(raw / k).read_bytes(), filetype="pdf")

    def text(k):
        return " ".join(" ".join(p.get_text() for p in pdf(k)).split())

    def xml(k):
        return etree.parse(str(raw / k))

    def body(k):
        return " ".join("".join(xml(k).getroot().itertext()).split())

    def has(s, *terms):
        for t in terms:
            assert t in s, t

    has(ep(21732122)["abstractText"], "261", "52 patients", "Forty-five", "17.2%")
    has(ep(21750417)["abstractText"], "48 patients", "46.7%", "72.7%", "DFS was 17%")
    w = " ".join(
        html.fromstring((raw / "PMC3445364html").read_bytes().decode())
        .xpath("//article")[0]
        .text_content()
        .split()
    )
    has(
        w,
        "10.1007/s00428-011-1116-8",
        "Chondrosarcoma, osteosarcoma",
        "26 of the 52 (44%)",
        "30.8 vs 62.7",
        "0.017",
        "0.057",
        "0.011",
        "0.015",
        "14 patients",
    )
    assert "extraskeletal myxoid" not in w.lower()
    h = text("ohnpdf")
    has(
        h,
        "extraskeletal chondrosarcoma",
        "37)",
        "poor responders",
        "grade I/II",
        "16 months",
        "0.003",
        "0.002",
    )
    page = pdf("ohnpdf")[3]
    cells = [
        int(s["text"])
        for b in page.get_text("dict")["blocks"]
        for line in b.get("lines", [])
        for s in line["spans"]
        if s["bbox"][0] > 375
        and 110 < s["bbox"][1] < 200
        and abs(s["size"] - 8) < 0.1
        and s["text"].strip().isdigit()
    ]
    assert cells == [value for row in TABLE for value in row], cells
    has(
        h,
        "DSS for the entire study population was 41 months",
        "median PFS was 20 months",
        "solely pleural metastasis",
        "complications related to thoracotomy",
    )
    has(
        body("PMC8107546xml"),
        "Ohnstad",
        "Predina",
        "The exact exclusion criteria",
        "radiological progression to chemotherapy",
    )
    review = xml("PMC8107546xml")
    tables = review.findall(".//table-wrap")
    for idx, end, label in [
        (1, ["41", "N/A", "20"], "Overall survival"),
        (3, ["3 (3%)"], "30 days mortality"),
    ]:
        table = tables[idx]
        head = " ".join(" ".join(table.find(".//thead").itertext()).split())
        assert label in head
        match = [
            r for r in table.findall(".//tr") if "Ohnstad" in "".join(r.itertext())
        ]
        assert len(match) == 1
        values = [
            " ".join("".join(t.itertext()).split()) for t in match[0].findall("td")
        ]
        assert values[-len(end) :] == end, values
    has(
        text("antipdf"),
        "stage IV extraskeletal myxoid chondrosarcoma",
        "Prucalopride",
        "outpatient management",
        "endoscopic colostomy",
    )
    assert len(pdf("antipdf")) == 1
    has(
        body("PMC11748382"),
        "extraskeletal myxoid chondrosarcoma",
        "anti-Hu",
        "20 g",
        "500 mg",
    )
    has(body("PMC4440942"), "hyaluronidase", "metastatic adenocarcinoma", "MMP")
    has(body("PMC8088908"), "CRBE1", "70%, 82%", "NR4A3")
    has(body("PMC6118160"), "EMCS", "INI-1", "11 cm")
    has(body("PMC12319588"), "17% for extra-skeletal", "22.18%", "60%", "3 months")
    assert "chondrosarcoma" not in body("PMC6087667xml").lower()
    has(ep(18580682)["abstractText"], "24 extraskeletal", "4 EMCS", "no major fusion")
    has(
        body("PMC12711458xml"),
        "primary progressive multiple myeloma",
        "fever and chest tightness",
        "14 months",
        "angiofibromatosis",
    )
    a = [
        ["".join(cell.itertext()) for cell in r.findall("td")]
        for r in xml("PMC12711458xml").findall(".//tr")
        if r.findall("td")
    ]
    assert len(a) == 37 and all(r[8] == "Surgery" for r in a)
    assert Counter(x[1][-1] for x in a) == {"F": 20, "M": 17}
    assert Counter(x[6] for x in a) == {
        "EWSR1 gene rearrangement": 27,
        "Neg": 5,
        "NR": 5,
    }
    assert Counter(x[7] for x in a) == {"EWSR1-CREB1 fusion": 18, "Neg": 6, "NR": 13}
    assert (
        sum(x[9].startswith("NED") for x in a) == 28
        and sum(x[9] == "NR" for x in a) == 4
    )
    has(body("PMC8138849xml"), "Fourteen months")
    has(ep(34055346)["abstractText"], "15 months")
    has(
        body("PMC2605207xml"),
        "33/34",
        "7/7",
        "Respiratory failure",
        "airway invasion",
        "94 months",
        "168 months",
    )
    has(
        body("PMC7757586xml"),
        "EMC559.233.973.44.181.7",
        "Lung268",
        "1306",
        "2112",
        "3+37",
    )
    has(
        text("Supp_Tables1-3.pdf"),
        "Leiomyosarcoma 20 6 2 1 1",
        "Liposarcoma 12 6 3 2 2",
        "UPS 8 1 1 1 3",
    )
    assert (
        load("slide1")["hitCount"] == 1
        and load("slide1")["resultList"]["result"][0]["id"] == "22925697"
    )
    assert all(load(k)["meta"]["total"] == 0 for k in ["slide2", "slide3"])
    assert load("slide4")["message"]["total-results"] == 0
    assert "2882199847396682" in (raw / "PMC3487864xml").read_text()
    print(len(sources["items"]), "receipts verified")


if __name__ == "__main__":
    verify()
