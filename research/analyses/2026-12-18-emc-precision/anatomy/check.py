"""Check the extraction and optionally replay against the separate source directory."""

import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent
ids = (here / "plan.txt").read_text().splitlines()[-1].split()
records = ["PMID:" + i if i.isdigit() else i for i in ids]
sources = json.loads((here / "sources.json").read_text())


def rows(name, columns):
    with (here / name).open() as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == columns.split()
        data = list(reader)
        assert all(None not in r and all(r.values()) for r in data)
        return data


checks = rows(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
)
coverage = rows("coverage.csv", "record area locator assessment outcome")
assert len(checks) == 20 and len(coverage) == 39
assert {r["report"] for r in checks} == {k.lower() for k in records}
for j, r in enumerate(checks, 1):
    assert r["id"] == f"sites26-{j:02}"
    assert r["status"] in {
        "compatible",
        "conflict_as_printed",
        "conditional",
        "unresolved",
    }
assert {r["record"] for r in coverage} == set(records)
for i in records:
    assert {r["area"] for r in coverage if r["record"] == i} == {
        "text",
        "tables",
        "figures",
        "results",
        "supplements",
        "linked sources",
    }
assert {r["outcome"] for r in coverage} == {"Checked", "Unresolved", "Not applicable"}
items = sources["items"]
for k, r in items.items():
    assert k == r["key"] and r["checked"] and r["url"].startswith("https://")
    assert len(r["sha256"]) == 64 and r["bytes"] >= 0
    if len(sys.argv) > 1:
        b = (Path(sys.argv[1]) / k).read_bytes()
        assert hashlib.sha256(b).hexdigest() == r["sha256"] and len(b) == r["bytes"], k
assert sum([1, 1, 4, 2, 2, 5, 3]) == 18
assert (max(0, 6 + 8 - 10), min(6, 8)) == (4, 6)
assert round(31 / 88 * 100) == round(31 / 89 * 100) == 35
assert round(840 / 17, 1) == 49.4
for a, b in (("fig02", "exact0"), ("fig22", "exact2")):
    assert items[a]["sha256"] == items[b]["sha256"]

if len(sys.argv) > 1:
    p = Path(sys.argv[1])
    docs = []
    for i, k, expected in zip(
        ids,
        ["PMC10565213", "PMC9200490", "PMC7062725"],
        [(4, 0, 1), (13, 0, 0), (8, 3, 0)],
    ):
        t = ET.parse(p / k)
        docs.append(t)
        assert t.findtext(".//article-id[@pub-id-type='pmid']") == i
        assert (
            t.findtext(".//article-id[@pub-id-type='doi']")
            == sources["identifiers"][i]["doi"]
        )
        assert (
            tuple(
                len(t.findall(".//" + tag))
                for tag in ("fig", "table-wrap", "supplementary-material")
            )
            == expected
        )
    assert len(docs[0].findall(".//xref[@rid='B13']")) == 3
    assert "39-year-old" in "".join(docs[1].findall(".//fig")[7].itertext())
    table = [
        ["".join(cell.itertext()) for cell in tr]
        for tr in docs[2].findall(".//table-wrap")[0].findall(".//tr")[1:]
    ]
    assert len(table) == 17 and sum(int(r[2]) for r in table) == 840
    for col, terms, counts in [
        (1, ["Female"], [6]),
        (4, ["Sarcoma", "SCC", "ACC"], [3, 13, 1]),
        (6, ["Type " + letter for letter in "ABCD"], [8, 1, 8, 0]),
        (7, ["fibular flap"], [8]),
        (8, ["Survived"], [17]),
        (9, ["Good", "Common"], [14, 3]),
    ]:
        assert [sum(r[col] == term for r in table) for term in terms] == counts
    assert table[15][1:5] == ["Female", "13", "Upper jaw", "Sarcoma"]
    assert table[5][2:5] == ["44", "Lower gingiva", "SCC"]
    refs = json.loads((p / "cross0").read_text())["message"]["reference"]
    assert refs[0]["DOI"] == refs[8]["DOI"] == "10.1002/hed.21284"
    assert "Anterolateral thigh flap" in (p / "ref9").read_text()
    article = (p / "archraw").read_text()
    assert all(
        s in article
        for s in (
            "15 months",
            "facial paralysis",
            "fig-1-3.jpg",
            "fig-2-1.jpg",
            "q11.2",
        )
    )
    assert all((p / k).read_bytes().startswith(b"\xff\xd8") for k in ("fig02", "fig22"))
print(len(checks), "checks,", len(coverage), "coverage rows,", len(items), "receipts")
