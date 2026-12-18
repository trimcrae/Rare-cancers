"""Offline validation. Optional raw directory for source replay."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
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
assert len(checks) == 12 and len(coverage) == 17
assert set(ids) == set(sources["identifiers"]) == {"41579133", "36582458"}
for j, row in enumerate(checks, 1):
    assert row["id"] == row["root"] == f"dosevisit-{j:02}"
    assert row["report"] == "pmid:" + ids[int(j > 4)]
    assert row["status"] in (
        "compatible",
        "conditional",
        "conflict_as_printed",
        "unresolved",
    )
for i in ids:
    rows = [r for r in coverage if r["record"] == "PMID:" + i]
    assert {r["area"] for r in rows} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "results",
        "linked sources",
    }
    assert any(
        r["area"] == "supplements" and r["outcome"] == "Unresolved" for r in rows
    )
for key, item in items.items():
    assert key == item["key"] and item["url"].startswith("https://")
    assert len(item["sha256"]) == 64 and item["checked"]
    if len(sys.argv) > 1:
        data = (Path(sys.argv[1]) / key).read_bytes()
        assert (
            len(data) == item["bytes"]
            and hashlib.sha256(data).hexdigest() == item["sha256"]
        )
        if key.startswith("PMC") or key in ("attempt6", "attempt7", "attempt8"):
            doc = ET.fromstring(data)
            body = " ".join(doc.itertext())
            if key == "PMC6946838":
                assert all(x in body for x in ("35·5", "33·1", "60 high-risk"))
            if key == "PMC13158947":
                assert len(list(doc.iter("table"))) == 2 and "40.05" in body
            if key == "PMC9793741":
                assert not list(doc.iter("table")) and "HEMC-SS" in body
d = 40.05 / 15
assert [round(40.05 * (x + d) / (x + 2), 2) for x in (3, 10)] == [45.42, 42.29]
assert round((40.05 * d - 100) / (50 - 40.05), 2) == 0.70
assert 5 + 3 == 8 and 80 - 60 == 20 and 46 + 15 == 61 and round(100 * 55 / 61) == 90
assert list(range(0, 80, 10))[3:5] == [30, 40]
assert [round(a / b, 2) for a, b in ((20, 13), (44, 30), (59, 50), (75, 66))] == [
    1.54,
    1.47,
    1.18,
    1.14,
]
assert 0.195 / 0.135 > 1.44 and 100 * 100 / 1000 == 10 and 50 * 10 / 1000 == 0.5
assert [round(100 * (1 - a / b)) for a, b in [(53, 97), (13.5, 29.5)]] == [45, 54]
print("Verified 12 checks and 17 coverage entries")
