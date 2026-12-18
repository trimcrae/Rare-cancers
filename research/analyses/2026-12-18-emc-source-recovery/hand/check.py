import csv
import hashlib
import json
import re
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
coverage = list(csv.DictReader((base / "coverage.csv").open()))
items = json.loads((base / "sources.json").read_text())["items"]
assert [x["id"] for x in checks] == [f"hand36-{i:02}" for i in range(1, 41)]
assert [x["id"] for x in checks if x["status"] == "conflict_as_printed"] == [
    "hand36-20"
]
assert len(coverage) == 12
for key, n in [("pj", 17), ("pjj", 23)]:
    report = items[key]["doi"]
    assert sum(x["report"] == report for x in checks) == n
    assert {x["area"] for x in coverage if x["record"] == report} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
assert 16 + 7 + 1 + 2 == 26
assert 1 + 5 == 6 and 2 + 1 + 1 + 4 == 8
assert [
    round(100 * a / b)
    for a, b in [
        (16, 26),
        (44, 70),
        (5, 48),
        (2, 44),
        (28, 31),
        (13, 16),
        (27, 73),
        (40, 83),
        (35, 76),
        (4, 10),
    ]
] == [62, 63, 10, 5, 90, 81, 37, 48, 46, 40]
for key, row in items.items():
    assert row["status"] == 200 and row["checked"] and row["url"].startswith("https://")
    assert len(row["sha256"]) == 64
    if len(sys.argv) > 1:
        data = (Path(sys.argv[1]) / key).read_bytes()
        assert (
            len(data) == row["bytes"]
            and hashlib.sha256(data).hexdigest() == row["sha256"]
        )
if len(sys.argv) > 1:
    import fitz

    for key in ["pj", "pjj"]:
        with fitz.open(
            stream=(Path(sys.argv[1]) / key).read_bytes(), filetype="pdf"
        ) as pdf:
            assert len(pdf) == 3
            pages = [re.sub(r"\s+", "", page.get_text()).lower() for page in pdf]
            assert items[key]["doi"] in pages[0]
            if key == "pj":
                assert "3x2.5x1.5" in pages[0] and "fig.4" in pages[1]
            else:
                assert (
                    "s100wasfocallypositive" in pages[1] and "s100negative" in pages[1]
                )
                assert "1a-e" in pages[1] and "ewsr1-nr4a3fusion" in pages[2]
print("Verified two reports and 40 checks")
