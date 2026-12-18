"""Verify the two reports and optionally the retained source responses."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

base = Path(__file__).resolve().parent
checks, coverage = [
    list(csv.DictReader((base / name).open()))
    for name in ("checks.csv", "coverage.csv")
]
assert [c["id"] for c in checks] == [f"diag30-{i:02}" for i in range(1, 22)]
assert all(len(c) == 10 and all(c.values()) for c in checks)
assert [c["report"] for c in checks] == ["PMID:1513440"] + ["PMID:19174999"] * 20
for key in {c["report"] for c in checks}:
    rows = [r for r in coverage if r["record"] == key]
    assert {r["area"] for r in rows} == {
        "text",
        "tables",
        "supplements",
        "figures",
        "linked sources",
        "results",
    }
    assert sum(r["outcome"] == "Unresolved" for r in rows) == (
        5 if key == "PMID:1513440" else 1
    )
assert round(40 / 83 * 100, 1) == 48.2
deaths = [4, 5, 8, 10, 15, 16, 17]
assert [10 - sum(d <= t for d in deaths) for t in (5, 10)] == [8, 6]
assert [10 - sum(d < t for d in deaths) for t in (5, 10)] == [9, 7]
items = json.loads((base / "sources.json").read_text())["items"]
assert items["oup"]["status"] == 403
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for key, desc in items.items():
        data = (raw / key).read_bytes()
        assert len(data) == desc["bytes"]
        assert hashlib.sha256(data).hexdigest() == desc["sha256"]

    def read(key):
        return json.loads((raw / key).read_text())

    assert read("files")["page"]["totalElements"] == 1
    assert (raw / "article").read_bytes().startswith(b"%PDF")
    assert read("o1")["id"] == read("o2")["id"] == "https://openalex.org/W2074861718"
    locations = {x["id"] for x in read("o1")["locations"]}
    for key in ("d1", "d2"):
        d = read(key)["message"]
        assert "doi:" + d["DOI"] in locations and "pmid:1513440" in locations
        assert [a["family"] for a in d["author"]] == [
            "Salcman",
            "Scholtz",
            "Kristt",
            "Numaguchi",
        ]
        assert d["volume"] == "31" and d["issue"] == "2"
        assert d["page"].replace("???", "-") == "344-348"
    assert all(read(k)["message"]["total-results"] == 0 for k in ("u1retry", "u2"))
    assert not ET.parse(raw / "pm").findall(".//CommentsCorrections")
    assert len(ET.parse(raw / "refs").findall(".//PubmedArticle")) == 9
    assert read("oa")["cited_by_count"] == read("cite")["hitCount"] == 0
print("21 comparisons, two reports, falx narrative pending")
