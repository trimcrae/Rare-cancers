import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
coverage = list(csv.DictReader((base / "coverage.csv").open()))
items = json.loads((base / "sources.json").read_text())["items"]
ids = ["PMID:" + i for i in ["36944557", "3731040", "3861047", "7606973"]]
assert [r["id"] for r in checks] == [f"tx34-{n:02}" for n in range(1, 11)]
assert [sum(r["report"] == k for r in checks) for k in ids] == [0, 2, 2, 6]
assert {r["status"] for r in checks} == {"compatible", "conditional", "unresolved"}
assert len(coverage) == 24 and all(r["outcome"] == "Unresolved" for r in coverage)
for k in ids:
    assert {r["area"] for r in coverage if r["record"] == k} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
assert (1991 - 1988) * 12 + 6 - 10 == 32 and 0.5 * 10 == 5 and 28 - 12 == 16
for n, row in items.items():
    assert row["url"].startswith("https://") and len(row["sha256"]) == 64
    if len(sys.argv) > 1 and row["bytes"]:
        data = (Path(sys.argv[1]) / n).read_bytes()
        assert (
            len(data) == row["bytes"]
            and hashlib.sha256(data).hexdigest() == row["sha256"]
        )
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    docs = list(ET.parse(raw / "0e").iter("MedlineCitation"))
    assert ["PMID:" + d.findtext("PMID") for d in docs] == ids
    assert not any(d.findall(".//CommentsCorrections") for d in docs)
    texts = [d.findtext(".//AbstractText") for d in docs]
    assert texts[0] is None and "10 years and 2 years" in texts[1]
    assert "retroperitoneal spaces" in texts[2] and "16 months" in texts[3]
    for i in (1, 2, 3):
        assert (
            json.loads((raw / f"{i}med").read_text())["resultList"]["result"][0][
                "abstractText"
            ]
            == texts[i]
        )
    for i in (0, 1, 3):
        d = json.loads((raw / f"{i}cr").read_text())["message"]
        assert not d.get("update-to") and not d.get("updated-by")
    assert d["reference"][2]["DOI"].lower() == items["1cr"]["doi"].lower()
    for n, phrases in {
        "0preview": ["Conflicts of Interest", "Mizushima"],
        "3preview": ["October, 1988", "June, 1991", "0.5 cm", "28 months", "12 months"],
        "3jiangweb": ["Progress/29 m", "Rubinger"],
        "PMC2779719": ["Interferon", "12 months", "Rubinger"],
        "PMC3029822h": ["12 months", "Rubinger"],
    }.items():
        assert all(p in (raw / n).read_text() for p in phrases), n
print("Thorax partial checks verified. All four reports remain open.")
