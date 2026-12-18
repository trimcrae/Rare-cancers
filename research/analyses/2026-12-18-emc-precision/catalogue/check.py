"""Offline validation. Optional raw directory for source replay."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
ids = (here / "plan.txt").read_text().splitlines()[-1].split()
sources = json.loads((here / "sources.json").read_text())
items = sources["items"]


def read(name, cols):
    with (here / name).open() as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == cols.split()
        rows = list(reader)
        assert all(None not in r and all(r.values()) for r in rows)
        return rows


checks = read(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
)
coverage = read("coverage.csv", "record area locator assessment outcome")


def txt(a):
    return "".join(a.itertext())


def workbook(path):
    z = zipfile.ZipFile(path)
    strings = [txt(i) for i in ET.fromstring(z.read("xl/sharedStrings.xml"))]
    for k in z.namelist():
        if k.startswith("xl/worksheets/sheet") and k.endswith("xml"):
            yield (
                k,
                {
                    int(a.get("r")): {
                        i.get("r").rstrip("0123456789"): strings[int(txt(i))]
                        if i.get("t") == "s"
                        else txt(i)
                        for i in a
                    }
                    for a in ET.fromstring(z.read(k)).findall(".//{*}row")
                },
            )


assert ids == ["41164765"]
assert len(checks) == 10 and len(coverage) == 6
for i, row in enumerate(checks, 1):
    assert row["id"] == row["root"] == f"catalogue26-{i:02}"
    assert row["stream"] == "secondary" and row["report"] == "pmid:41164765"
    assert row["status"] in ("compatible", "conditional", "unresolved")
assert {r["area"] for r in coverage} == {
    "text",
    "tables",
    "figures",
    "results",
    "supplements",
    "linked sources",
}
assert all(
    r["record"] == "PMID:41164765" and r["outcome"] in ("Checked", "Unresolved")
    for r in coverage
)
for k, r in items.items():
    assert (
        k == r["key"]
        and r["url"].startswith("https://")
        and r["checked"]
        and len(r["sha256"]) == 64
    )
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        b = (raw / k).read_bytes()
        assert len(b) == r["bytes"] and hashlib.sha256(b).hexdigest() == r["sha256"]
assert 251 - 36 == 215 == 157 + 31 + 21 + 6 and 157 - 155 == 2
assert round(1200 / 14, 1) == 85.7
if len(sys.argv) > 1:
    root = ET.parse(raw / "PMC12558941")
    assert root.find(".//article-id[@pub-id-type='pmid']").text == ids[0]
    assert (
        root.find(".//article-id[@pub-id-type='doi']").text
        == sources["identifiers"][ids[0]]["doi"]
    )
    assert [
        len(root.findall(".//" + t))
        for t in ("fig", "table-wrap", "supplementary-material")
    ] == [2, 2, 4]
    assert (
        len([a for a in root.findall(".//tr") if "Extraskeletal myxoid" in txt(a)]) == 2
    )
    assert "155 items" in txt(root.find(".//abstract"))
    ((sheet, rows),) = workbook(raw / "Table4.xlsx")
    data = [rows[n] for n in range(2, 253)]
    assert Counter(r["B"].strip().lower() for r in data) == {
        "nmpa indication": 36,
        "cancer type": 157,
        "therapy line": 31,
        "regimen": 21,
        "dosage": 6,
    }
    cancer = [r for r in data if r["B"] == "Cancer type"]
    assert len({tuple(r.get(c, "").strip() for c in "ABCDEF") for r in cancer}) == 157
    assert len({r["A"] for r in cancer}) == 12
    assert [n for n, r in rows.items() if "myxoid" in str(r).lower()] == [186, 236]
    for n, drug, grade, total, types in [
        (186, "Pazopanib", "preferred", 17, 7),
        (236, "Sunitinib", "OR", 9, 6),
    ]:
        r = rows[n]
        assert r["A"] == drug and r["C"] == "Soft tissue sarcoma: chondrosarcoma"
        assert (
            r["D"] == "Unlimited"
            and not r.get("E")
            and r["F"] == "Extraskeletal myxoid"
        )
        assert (
            r["G"].strip() == "2A, " + grade
            and "Soft Tissue Sarcoma (Version 3. 2024)" in r["H"]
        )
        group = [a["C"].split(":")[0] for a in cancer if a["A"] == drug]
        assert (len(group), len(set(group))) == (total, types)
    assert json.loads((raw / "notice").read_bytes())["hitCount"] == 1
print(len(checks), len(coverage), len(items))
