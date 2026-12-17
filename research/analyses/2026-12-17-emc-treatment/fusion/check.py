"""Check transcriptions offline. Pass the receipt cache to repeat source extraction."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
SOURCES = json.loads((HERE / "sources.json").read_text())
REPORTS = [
    ("v", "41631521", "PMC12865729", "10.1002/vms3.70801"),
    ("t", "40342824", "PMC12060168", "10.3389/fonc.2025.1477649"),
]
N = [10, 8, 8, 6, 6, 12, 4, 8]
POS = [
    [0, 0, 1, 0, 0, 0, 4, 6],
    [0, 3, 8, 3, 3, 12, 2, 2],
    [0, 2, 4, 0, 0, 0, 0, 0],
    [7, 3, 5, 0, 2, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 8],
    [7, 0, 8, 6, 3, 12, 4, 8],
    [0, 3, 2, 0, 3, 0, 0, 0],
    [10, 8, 8, 6, 6, 9, 4, 8],
]
GRADE = {"G1": 17, "G2": 39, "G3": 17, "benign": 8, "dedifferentiated": 16}
MERGED = [["G1", "benign"], ["G2"], ["G3", "dedifferentiated"]]
# Independent transcription of Figure 3B year zero and year one, 3C year zero
GRADE0 = [22, 33, 31]
GRADE1 = [20, 31, 17]
EXPR0 = [43, 43]


def rows(name):
    with (HERE / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def txt(e):
    return " ".join("".join(e.itertext()).split())


def offline():
    c = rows("checks.csv")
    assert [x["id"] for x in c] == [f"fusion-{i:02}" for i in range(1, 22)]
    assert all(all(x.values()) for x in c)
    assert {x["stream"] for x in c} == {"mixed_context", "downstream"}
    assert len(rows("passages.csv")) == 3
    for tag, pid, k, doi in REPORTS:
        assert pid in SOURCES["identifiers"] and doi in SOURCES["identifiers"]
        assert sum(r["report"] == doi for r in c) == (10 if tag == "v" else 11)
        coverage = [r for r in rows("coverage.csv") if r["record"] == "PMID:" + pid]
        assert {r["area"] for r in coverage} == {
            "text",
            "figures",
            "tables",
            "supplements",
            "results",
            "linked sources",
        }
        assert all(
            r["outcome"] in {"Checked", "Unresolved", "Not applicable"}
            for r in coverage
        )
    assert sum(N) == 65 - 3 == 62 and sum(N) - 2 == 60
    assert list(map(sum, POS)) == [11, 33, 6, 17, 8, 48, 8, 59]
    assert 2 / 6 != 0.25 == 2 / 8 and 12 / 12 == 1 and 0 / 6 == 0
    assert sum(GRADE.values()) == 97 and [sum(GRADE[x] for x in g) for g in MERGED] == [
        25,
        39,
        33,
    ]
    assert sum(GRADE0) == sum(EXPR0) == 86 == 97 - 11
    assert sum([23, 35, 31]) == 89 and [23 - 2, 35, 31 - 1] != GRADE0
    assert 19 < GRADE1[0]
    left, est, right, p = 0.129, 0.297, 0.683, 0.004
    left2, est2, right2, p2 = 0.202, 0.524, 1.359, 0.184
    assert left < est < right < 1 and left2 < est2 < 1 < right2 and p < 0.05 < p2


def veterinary(raw, d):
    with ZipFile(raw / "vfile6") as z:
        e = ET.fromstring(z.read("word/document.xml"))
        assert len([n for n in z.namelist() if n.startswith("word/media/")]) == 21
        assert not re.search(r"extraskeletal|NR4A3|\bEMC\b", txt(e), re.IGNORECASE)
        a = [[txt(x) for x in r.findall("{*}tc")] for r in e.findall(".//{*}tr")][1:]
    assert [int(x[0]) for x in a] == list(range(1, 63))
    assert sum(x[1] == "Myxosarcoma*" for x in a) == 2
    assert "resembling human low-grade fibromyxoid sarcoma" in txt(e)
    counts = Counter(
        r[1].rstrip("*").replace(", HS", "").replace(", PS", "") for r in a
    )
    assert list(counts.values()) == N
    panels = d.findall("./body/sec[3]/sec[1]/p[2]/xref[@ref-type='fig']")
    assert [txt(x) for x in panels] == [
        "1A",
        "1B",
        "1C",
        "1D",
        "1E",
        "1F",
        "2A",
        "2B",
        "2C",
        "2D, E",
        "2F",
        "3",
    ]
    figs = [txt(f) for f in d.findall(".//fig")]
    assert (
        "normal guinea pig skin" in figs[0]
        and "(A) Fibrosarcoma" in figs[1]
        and "(A) Leiomyosarcoma" in figs[2]
    )
    tables = d.findall(".//table-wrap")
    assert [int(txt(r[-1])) for r in tables[1].findall(".//tr")[1:]] == [
        10,
        6,
        8,
        6,
        6,
        12,
        4,
        8,
    ]
    issues = []
    for i, t in enumerate(tables[2:]):
        rows = t.findall(".//tr")[1:]
        assert len(rows) == 8
        for j, r in enumerate(rows):
            assert len(r) == 5
            for pos, x in enumerate(r[1:]):
                p, n, pct = map(
                    int, re.fullmatch(r"(\d+)/(\d+) \((\d+)%\)", txt(x)).groups()
                )
                assert p == POS[4 * i + pos][j]
                if n != N[j] or int(100 * p / n + 0.5) != pct:
                    issues.append((i, j, pos, p, n, pct))
    assert issues == [(0, 1, 2, 2, 6, 25), (0, 5, 1, 12, 12, 0), (1, 3, 2, 0, 6, 100)]
    b = txt(d.find("body"))
    assert "more than 5%" in b and "2/8 myxosarcomas (25%)" in b
    assert all(str(sum(x)) + "/62" in b for x in POS)
    assert "at least 5% INSM1-positive cells and any staining intensity" in txt(
        ET.parse(raw / "pmetax").getroot()
    )


def deposit(raw):
    from openpyxl import load_workbook

    with (raw / "bsdrf").open() as f:
        headers, *s = csv.reader(f, delimiter="\t")
    assert [headers[j] for j in (12, 13, 17, 18)] == [
        "Characteristics[" + x + "]"
        for x in ("patientid", "os.delay", "event death", "tumor grading")
    ]
    m = {x[0]: x for x in s}
    assert len(m) == len(s) == 164
    assert {(r[14], r[28], r[29]) for r in s} == {
        ("month", "array assay", "A-GEOD-16686")
    }
    with (raw / "ds2").open("rb") as f:
        h, *t = load_workbook(f, data_only=True)["MOMsamples"].values
    assert h[-2:] == ("OS.delay", "OS.event")
    assert len(t) == len({r[1] for r in t}) == len({r[0] for r in t}) == 102
    assert all((r[1], r[2].lstrip("#")) == (m[r[0]][12], m[r[0]][18]) for r in t)
    assert Counter(r[18].strip() for r in s) == {**GRADE, "": 62, "N/A": 5}
    valid = [r for r in s if r[13].strip() not in {"N/A", ""} and r[17] in {"1", "0"}]
    assert len(valid) == 90
    assert sum(r[13].strip() not in {"N/A", ""} for r in s) == 92
    assert sum(r[17] in {"1", "0"} for r in s) == 92
    sets = [[int(r[13]) for r in valid if r[18] in g] for g in MERGED]
    assert list(map(len, sets)) == [23, 35, 31]
    assert all(r[17] == "0" for r in valid if r[13] == "0")
    assert [sum(t > 0 for t in a) for a in sets] == [21, 35, 30]
    assert [sum(t >= 12 for t in a) for a in sets] == [19, 33, 18]
    matched = [r for r in t if r[-1] in {0, 1} and isinstance(r[-2], (float, int))]
    assert len(matched) == 82 and all(int(m[r[0]][17]) == r[-1] for r in matched)
    assert [sum(r[2] in g for r in matched) for g in MERGED] == [20, 34, 28]
    assert sum(r[-2] >= 12 and r[2] in MERGED[0] for r in matched) == 18


def replay(raw):
    for k, b in SOURCES["items"].items():
        if "sha256" in b:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == b["sha256"], k

    def data(k):
        return json.loads((raw / k).read_bytes())

    for tag, pid, k, doi in REPORTS:
        d = ET.parse(raw / k)
        assert {pid, k, doi} <= {
            txt(a) for a in d.findall(".//article-meta/article-id")
        }
        assert (
            data(tag + "cross")["message"]["DOI"].lower() == doi
            and data(tag + "notice")["message"]["total-results"] == 0
        )
        assert not d.findall(".//related-article")
        assert not re.search(
            r"extraskeletal|NR4A3|\bEMC\b", txt(d.find("body")), re.IGNORECASE
        )
        assert sum("extraskeletal" in txt(a).lower() for a in d.findall(".//ref")) == 2
        assert len(d.findall(".//fig")) == 6
        assert len(d.findall(".//media")) == int(tag == "v")
        assert len(data(tag + "s2")["data"]) == (1 if tag == "v" else 2)
        if tag == "v":
            veterinary(raw, d)
        else:
            b = txt(d.find("body"))
            assert (
                "RNA-seq data (E-MTAB-7264)" in b
                and "Ninety-seven tumor specimens with detailed survival time records"
                in b
            )
            assert "Biomarkers in OC" in b
            deposit(raw)
    assert [
        x["key"]
        for x in data("pA")["message"]["reference"]
        if x.get("DOI") == REPORTS[0][-1]
    ] == ["ref10", "ref11"]
    assert REPORTS[1][-1] in txt(
        ET.parse(raw / "PMC13469817").find(".//ref[@id='bib53']")
    )


if __name__ == "__main__":
    offline()
    if len(sys.argv) > 1:
        replay(Path(sys.argv[1]))
    print(
        "Fusion context checks passed",
        "including public files" if len(sys.argv) > 1 else "from transcriptions",
    )
