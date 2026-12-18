"""Run offline, optionally with the raw response directory."""

import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent


def rows(file):
    with (here / file).open() as f:
        return list(csv.DictReader(f))


checks = rows("checks.csv")
coverage = rows("coverage.csv")
assert [c["id"] for c in checks] == [f"cyt29-{i:02}" for i in range(1, 20)]
assert len(coverage) == 12
for key, number in [("PMID:42661400", 11), ("PMID:25501082", 8)]:
    assert sum(c["report"] == key for c in checks) == number
    assert {c["area"] for c in coverage if c["record"] == key} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
assert all(all(c.values()) and None not in c for c in checks + coverage)
assert [c["id"] for c in checks if c["status"] == "conflict_as_printed"] == [
    "cyt29-02",
    "cyt29-09",
]

# Visual transcription. Columns and rows benign, malignant, other, inadequate.
soft = [[148, 20, 1, 0], [11, 164, 0, 0], [5, 6, 1, 0], [1, 7, 0, 1]]
bone = [[48, 10, 1, 0], [0, 68, 0, 0], [0, 1, 0, 0], [6, 3, 0, 0]]
assert list(map(sum, soft)) == [169, 175, 12, 9]
assert list(map(sum, zip(*soft))) == [165, 197, 2, 1]
assert list(map(sum, bone)) == [59, 68, 1, 9]
assert list(map(sum, zip(*bone))) == [54, 82, 1, 0]
assert [n - t[0][1] - t[1][0] for t, n in [(soft, 34), (bone, 11)]] == [3, 1]
assert [sum(t[i][1] for t in (soft, bone)) for i in [0, 2, 3]] == [30, 7, 10]
assert sum(t[i][i] for i in [0, 1] for t in [soft, bone]) == 428
assert [round(100 * n / 13) for n in [5, 6, 1, 2]] == [38, 46, 8, 15]
assert [round(100 * n / 503, 1) for n in [13, 14]] == [2.6, 2.8]
assert [round(1300 / 158 / x, 1) for x in [1.2, 2.49]] == [6.9, 3.3]
assert 148 + 48 - 160 - (23 + 8) == 5

# Gunma Tables 1 and 2, image order.
counts = [57, 42, 23, 19, 18, 11, 9, 9, 8, 7, 6, 6, 4, 3, 3, 2, 1, 1, 1, 1, 11]
assert sum(counts) == 242
grouped = sum(counts[i] for i in (10, 12, 14))
assert grouped == 13
remaining = sum(counts) - sum(counts[:5]) - grouped
events = 29 - sum([6, 4, 2, 0, 2, 7])
assert (remaining, events) == (70, 8)
assert [
    i for i in range(counts[8] + 1) if 0 <= events - i <= remaining - counts[8]
] == list(range(9))
assert [29 - 21 - i for i in range(3)] == [8, 7, 6]
assert min(19 + 21 + 5 - (29 - m) - t for m in range(3) for t in range(5)) == 12
assert [round(100 * n / d, 1) for n, d in [(73, 2127), (46, 1772)]] == [3.4, 2.6]

meta = json.loads((here / "sources.json").read_text())["items"]
assert len(meta) == 14 and all(m["url"].startswith("https://") for m in meta.values())
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, m in meta.items():
        data = (raw / k).read_bytes()
        assert (
            len(data) == m["bytes"] and hashlib.sha256(data).hexdigest() == m["sha256"]
        ), k
    for k in ["gunma_cr", "11_cr"]:
        assert json.loads((raw / k).read_bytes())["message"]["total-results"] == 0
    articles = ET.parse(raw / "pubmed").findall(".//PubmedArticle")
    assert len(articles) == 13
    for doc, pmid, date, numbers in [
        ("PMC13858663", "42661400", "2026-8-27", [5, 2, 3, 19, 0]),
        ("PMC4602787", "25501082", "2014-12-12", [2, 1, 3, 27, 0]),
    ]:
        a = ET.parse(raw / doc)
        assert a.findtext(".//article-id[@pub-id-type='pmid']") == pmid
        d = a.find(".//pub-date[@pub-type='epub']")
        assert "-".join(d.findtext(k) for k in ["year", "month", "day"]) == date
        assert [
            len(a.findall(".//" + k))
            for k in ["table-wrap", "fig", "graphic", "ref", "supplementary-material"]
        ] == numbers
        p = next(v for v in articles if v.findtext(".//PMID") == pmid)
        assert not p.findall(".//CommentsCorrections")
    tables = ET.parse(raw / "PMC13858663").findall(".//table-wrap")

    def matrix(i):
        return [
            ["".join(c.itertext()).strip() for c in r]
            for r in tables[i].findall(".//tr")
        ]

    assert matrix(3)[11][1:4] == [
        "Extraskeletal myxoid chondrosarcoma",
        "Mesenchymal tumour, restrained atypia",
        "F",
    ]
    for i, n in [(3, 34), (4, 11)]:
        assert sum("F" in row for row in matrix(i)) == n
    assert [round(100 * int(r[2]) / int(r[3])) for r in matrix(1)[1:]] == [
        88,
        8,
        53,
        53,
        44,
        97,
    ]
    assert all("H‐G" in row[6] for row in matrix(4)[2:4])
    assert matrix(4)[7][2] == "Ewing sarcoma"
    old = ET.parse(raw / "PMC3306458")
    assert [
        [c.text for c in r][:3]
        for r in old.findall(".//tr")
        if "extraskeletal myxoid" in "".join(r.itertext())
    ] == [["2", "85", "F"], ["11", "72", "M"]]
print("Verified 19 comparisons in two mixed cohorts.")
