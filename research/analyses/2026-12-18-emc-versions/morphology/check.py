import csv
import hashlib
import itertools
import json
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
coverage = list(csv.DictReader((base / "coverage.csv").open()))
sources = json.loads((base / "sources.json").read_text())["items"]
assert [r["id"] for r in checks] == [f"morph34-{i:02}" for i in range(1, 25)]
assert [r["root"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "genes-tcf12"
]
assert len(coverage) == 24 and len({r["record"] for r in coverage}) == 4
for record in {r["record"] for r in coverage}:
    assert {r["area"] for r in coverage if r["record"] == record} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert (record in {r["report"] for r in checks}) == record.startswith("PMID:")


def totals(*rows):
    assert len(set(map(len, rows))) == 1
    assert all(a >= b for row in rows for a, b in itertools.pairwise(row))
    return [sum(col) for col in zip(*rows)]


# Figure 5A vs 5B–E. Time grid in months 0,50,...,250
dss = [53, 26, 15, 7, 3, 1]
assert totals([14, 8, 6, 4, 1, 0], [19, 10, 6, 3, 2, 1], [18, 7, 2, 0, 0, 0]) == [
    51,
    25,
    14,
    7,
    3,
    1,
]
assert totals([29, 18, 11, 5, 2, 1], [20, 6, 3, 2, 1, 0], [4, 2, 1, 0, 0, 0]) == dss
assert totals([42, 21, 14, 6, 3, 1], [8, 4, 0, 0, 0, 0], [3, 1, 1, 1, 0, 0]) == dss
assert totals([44, 22, 13, 6, 3, 1], [9, 4, 2, 1, 0, 0]) == dss
# Figure S4A–E. A–D stop at 200 months
assert totals([31, 11, 8, 4, 1], [14, 10, 4, 1, 0]) == [45, 21, 12, 5, 1]
assert totals([20, 8, 4, 2, 1], [13, 5, 3, 1, 0], [9, 3, 1, 0, 0]) == [42, 16, 8, 3, 1]
assert totals([20, 7, 5, 1, 0], [18, 5, 2, 1, 0]) == [38, 12, 7, 2, 0]
assert (
    totals([34, 13, 8, 3, 1], [7, 2, 0, 0, 0], [3, 1, 0, 0, 0])
    == [44, 16, 8, 3, 1, 0][:5]
)
assert totals([34, 13, 9, 5, 3, 0], [7, 2, 0, 0, 0, 0], [3, 1, 0, 0, 0, 0]) == [
    44,
    16,
    9,
    5,
    3,
    0,
]
assert 46 + 9 + 2 + 1 == 43 + 8 + 4 + 2 + 1 == 58
assert 3 + 13 == 11 + 5 == 12 + 3 + 1 == 14 + 2 == 16
assert {(7 + 2 - k) for k in range(3)} == {7, 8, 9}
assert [max(0, n + 15 - 16) for n in (7, 2)] == [6, 1]


def fits(percent, limit=58, precision=1):
    return [
        (m, n)
        for n in range(1, limit + 1)
        for m in range(n + 1)
        if round(100 * m / n, precision) == percent
    ]


assert fits(35.4) == [(17, 48)]
assert fits(52.6) == [(10, 19), (20, 38), (30, 57)]
assert fits(54.6) == [] and fits(78, 9, 0) == [(7, 9)]
assert (1660 - 1) // 3 + 1 == 554
for key, item in sources.items():
    assert item["url"].startswith("https://") and len(item["sha256"]) == 64
    if len(sys.argv) > 1 and item["bytes"]:
        data = (Path(sys.argv[1]) / key).read_bytes()
        assert (
            len(data) == item["bytes"]
            and hashlib.sha256(data).hexdigest() == item["sha256"]
        ), key

if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for key in ["upd100161", "upd23144", "i", "h"]:
        assert json.loads((raw / key).read_text())["message"]["total-results"] == 0
    for pmid, words in [
        ("36948401", ["54.6%", "TCF12", "58 EMCs"]),
        ("37057757", ["biphasic", "p63"]),
        ("41644428", ["例13", "7/14", "2/14", "12/14"]),
    ]:
        citation = ET.parse(raw / ("nc" + pmid))
        assert citation.findtext(".//PMID") == pmid and not citation.findall(
            ".//CommentsCorrections"
        )
        assert all(word in "".join(citation.getroot().itertext()) for word in words)
    for n in range(1, 9):
        with zipfile.ZipFile(raw / f"supp{n}") as doc:
            tree = ET.fromstring(doc.read("word/document.xml"))
            if n <= 4:
                assert "word/media/image1.jpeg" in doc.namelist()
            if n == 3:
                assert "TFC12::NR4A3" in "".join(tree.itertext())
    rows = [
        ["".join(cell.itertext()).strip() for cell in r.findall("./{*}tc")]
        for r in tree.findall(".//{*}tr")
    ]
    cases = [r for r in rows if r[0].startswith("EMC")]
    assert len(cases) == len({r[0] for r in cases}) == 12
    assert sum(r[6].startswith("EWSR1") for r in cases) == 11
    assert [r[7] for r in cases] == [
        "R",
        "Nil",
        "Nil",
        "Nil",
        "Nil",
        "R",
        "Nil",
        "M",
        "M",
        "R",
        "M",
        "M",
    ]
    assert [r[8].replace(" ", "") for r in cases] == [
        "NED,178mo",
        "NED,36mo",
        "NED,2mo",
        "NED,20mo",
        "NED,114mo",
        "NED,73mo",
        "NED,18mo",
        "AWD,4mo",
        "DOD,61mo",
        "NED,116mo",
        "AWD,3mo",
        "DOD,8mo",
    ]
print("24 morphology checks, three partial reports, one access gap")
