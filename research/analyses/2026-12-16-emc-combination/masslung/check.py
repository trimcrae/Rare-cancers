"""Recheck a pulmonary case, its citations and denominator contrasts."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "sources.json").read_text())
SIZES = [(17.4, 13.4, 3.6), (15.1, 6.9, 3.3), (11.8, 9.2, 2.8), (12.1, 4.6, 2.7)]


def rows(name):
    with (HERE / f"{name}.csv").open() as src:
        records = list(csv.DictReader(src))
    assert records and all(None not in r and all(r.values()) for r in records)
    return records


def drop(before, after):
    return round(100 * (before - after) / before, 1)


def replay():
    checks = rows("checks")
    coverage = rows("coverage")
    passages = rows("passages")
    assert [r["id"] for r in checks] == [f"masslung-{n:02d}" for n in range(1, 43)]
    assert {r["report"] for r in checks} == {DATA["identifiers"]["30534357"]["doi"]}
    assert {r["root"] for r in checks if r["status"] == "conflict_as_printed"} == {
        "masslung-sign",
        "masslung-ref5",
    }
    assert {r["record"] for r in coverage} == {"PMID:30534357"}
    assert {r["area"] for r in coverage} == {
        "text",
        "figures",
        "tables",
        "supplements",
        "results",
        "linked sources",
    }
    assert [r["locator"][:8] for r in coverage if r["area"] == "figures"] == [
        "p2 Fig 1",
        "p3 Fig 2",
        "p3 Fig 3",
        "p4 Fig 4",
    ]
    assert len(passages) == len({r["id"] for r in passages}) == 12
    assert DATA["items"]["pdf"]["sha256"] == DATA["items"]["pubpdf"]["sha256"]
    a, b, c, d = SIZES
    for row, start, end, expected in [
        (10, a, c, (32.2, 22.2)),
        (11, b, d, (19.9, 18.2)),
    ]:
        assert (drop(start[0], end[0]), drop(start[2], end[2])) == expected
        assert all(str(x) in checks[row]["reported"] for x in (*start, *end))
        assert all(f"{x}%" in checks[row]["test"] for x in expected)
    pair = [drop(a[i] + b[i], c[i] + d[i]) for i in (0, 1)]
    assert pair == [26.5, 32.0] and all(f"{x}%" in checks[12]["test"] for x in pair)
    assert 4500 / 100 / 18 == 2.5 and 36 + 5 < 48
    assert 600 / 200 == 3 and 400 / 200 == 2
    assert (round(100 * 40 / 83), round(100 * 35 / 76), round(100 * 11 / 21)) == (
        48,
        46,
        52,
    )
    assert 1 + 17 + 2 == 20 and 100 * 17 / 20 == 85
    signed = float(
        checks[34]["reported"]
        .split("for")[0]
        .split("=")[1]
        .replace("−", "-")
        .replace(" ", "")
    )
    assert 94 - 85 == 9 and signed < 0 <= abs(signed) <= 1
    assert 6 + 4 + 4 == 7 + 3 + 4 == 14
    print(
        len(checks),
        "checks,",
        len(coverage),
        "coverage rows,",
        len(passages),
        "linked readings",
    )


def text(node):
    return " ".join("".join(node.itertext()).split())


def verify(raw):
    for key, item in DATA["items"].items():
        if "sha256" in item:
            blob = (raw / key).read_bytes()
            assert len(blob) == int(item["bytes"]), key
            assert hashlib.sha256(blob).hexdigest() == item["sha256"], key

    def xml(key):
        return ET.parse(raw / key)

    def data(key):
        return json.loads((raw / key).read_text())

    def pdf(key):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(raw / key), "-"]
        ).decode()

    case = xml("xml")
    assert len(case.findall(".//fig")) == 4 and len(case.findall(".//ref")) == 14
    assert all(
        case.find(".//" + tag) is None
        for tag in ("supplementary-material", "table-wrap")
    )
    assert len(xml("catalog").findall(".//{*}Key")) == 8
    assert data("notices")["message"]["total-results"] == 0
    parsed = text(case.find(".//p[@id='Par26']"))
    values = re.findall(r"([\d.]+) × ([\d.]+) cm, SUV = ([\d.]+)", parsed)
    assert [tuple(map(float, r)) for r in values] == SIZES
    assert "4500 cGy were delivered in 18 fractions" in parsed
    assert "before (lower images) and after (upper images)" in parsed
    primary = text(case.find(".//p[@id='Par25']"))
    assert "original surgical site" in primary and "multiple lung nodules" in primary
    assert "recurrent disease in the pelvis" in text(case.find(".//abstract"))
    assert "14 total patients" in text(case.find(".//p[@id='Par30']"))
    page = pdf("pdf").split("\f")[4]
    assert all(
        "p = − 0.01" in " ".join(doc.split())
        for doc in (page, text(case.getroot()), (raw / "pub").read_text())
    )
    pm = {e.findtext(".//PMID"): e for e in xml("references").getroot()}
    assert pm["30534357"].find(".//CommentsCorrections") is None
    css = text(pm["27819877"].find(".//Abstract"))
    assert all(
        k in css
        for k in [
            "156 assessable",
            "94% versus 85%",
            "33 months, P=0.01",
            "P=0.06",
            "P=0.02",
            "P=0.08",
        ]
    )
    assert data("ref12notice")["message"]["total-results"] == 0
    assert case.findtext(".//ref[@id='CR5']//volume") == "30"
    assert (
        case.findtext(".//ref[@id='CR5']//name[surname='Rapkiewicz']/given-names")
        == "WJ"
    )
    ref = xml("PMC5200964")
    assert ref.findtext(".//article-meta/volume") == "6"
    assert ref.findtext(".//contrib/name[surname='Rapkiewicz']/given-names") == "A."
    assert "DC" in pdf("r5s") and "Supplementary Figure 1" in pdf("r5s")
    chemo = xml("PMC3879193").findall(".//table-wrap")[1]
    details = [[text(c) for c in row] for row in chemo.findall(".//tr")[1:]]
    assert Counter(r[8] for r in details) == {"PR": 4, "SD": 3, "PD": 3, "NV": 1}
    metastatic = [r for r in details if r[6] == "local + lung"]
    assert len(metastatic) == 4 and sum(r[8] == "PR" for r in metastatic) == 2
    assert sum("lung" in r[7] and r[8] == "PR" for r in details) == 3
    assert "17 (75%) stable disease" in data("is")["message"]["abstract"]
    assert "17 patients had stable disease" in text(case.getroot())
    assert "8 patients who showed clinical benefit" in text(xml("PMC5400622").getroot())
    words = data("immb")["abstract_inverted_index"]
    abstract = " ".join(
        w for _, w in sorted((i, w) for w, indices in words.items() for i in indices)
    )
    assert "16 pts (M/F 10/6), median age 38y (25-78)" in abstract
    assert "6 RECIST PR" in abstract and "14 evaluable pts" in abstract
    later = xml("PMC7674086")
    assert "Phase Ib (n=16)" in text(later.find(".//table-wrap"))
    assert "Median age (range) (months)38 (25–78)" in text(later.find(".//table-wrap"))
    assert "Extraskeletal myxoid chondrosarcoma04 (7)" in text(
        later.find(".//table-wrap")
    )
    assert "seven partial responses among 14 evaluable patients" in text(
        later.getroot()
    )
    assert "Increase of >=7 stools per day" in pdf("oncv5")
    for source, rid, needle in [
        ("PMC7642565", "B3", "Over 90%"),
        ("PMC9791217", "B19", "prolonged disease control"),
        ("PMC9793741", "cit0003", "limb girdles"),
    ]:
        doc = xml(source)
        assert "Paoluzzi" in text(doc.find(f".//ref[@id='{rid}']"))
        assert needle in text(doc.find(f".//xref[@rid='{rid}']/.."))
    assert "80 – 90%" in text(xml("PMC7968524").find(".//table-wrap"))
    assert "followed by bone and lymph nodes" in (raw / "meck").read_text()
    assert "Paoluzzi" in pdf("m2") and "[13, 35]" in pdf("ocppdf")
    print("Checked source receipts, passages, report figures, values and denominators.")


if __name__ == "__main__":
    replay()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
