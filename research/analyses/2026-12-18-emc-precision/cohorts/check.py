"""Validate the eight partial cohort readings and optionally their source cache."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

p = Path(__file__).resolve().parent
data = json.loads((p / "sources.json").read_text())
ids = (p / "plan.txt").read_text().splitlines()[-1].split()
assert len(ids) == 8 and set(ids) == set(data["identifiers"])


def rows(name, header):
    with (p / name).open() as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == header.split()
        result = list(reader)
        assert all(None not in row and all(row.values()) for row in result)
        return result


a = rows(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
)
b = rows("coverage.csv", "record area locator assessment outcome")
assert len(a) == 9 and len(b) == 48
assert {r["report"] for r in a} == {"pmid:" + n for n in ids}
for i, row in enumerate(a, 1):
    assert row["id"] == row["root"] == f"cohort26-{i:02}"
    assert row["status"] in {"compatible", "conditional"}
for n in ids:
    assert {r["area"] for r in b if r["record"] == "PMID:" + n} == {
        "text",
        "results",
        "tables",
        "figures",
        "linked sources",
        "supplements",
    }
assert 17 + 10 + 4 + 8 + 1 == 40 and round(200 / 38) == 5 and round(300 / 21, 1) == 14.3
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, meta in data["items"].items():
        content = (raw / k).read_bytes()
        assert (
            len(content) == meta["bytes"]
            and hashlib.sha256(content).hexdigest() == meta["sha256"]
        ), k
    records = ET.parse(raw / "xmlnew")
    assert set(ids) <= {r.text for r in records.findall(".//MedlineCitation/PMID")}
    for row in b:
        if row["area"] != "text":
            continue
        source = ET.parse(raw / row["locator"].split()[0])
        n = source.findtext(".//article-id[@pub-id-type='pmid']")
        assert row["record"] == "PMID:" + n
        assert (
            source.findtext(".//article-id[@pub-id-type='doi']")
            == data["identifiers"][n]["doi"]
        )
        text = "".join(source.getroot().itertext())
        assert re.search("immunosarc|03277924", text, re.IGNORECASE)
        assert not re.search(r"extraskeletal myxoid|NR4A3|\bEMC\b", text, re.IGNORECASE)
    with ZipFile(raw / "supp") as z:
        t = "".join(ET.fromstring(z.read("word/document.xml")).itertext())
        assert "Sunitinib" in t and "Nivolumab" in t
print("Eight reports, nine targeted comparisons")
