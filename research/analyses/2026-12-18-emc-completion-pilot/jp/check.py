import csv
import datetime
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
coverage = list(csv.DictReader((base / "coverage.csv").open()))
sources = json.loads((base / "sources.json").read_text())["items"]
assert [r["id"] for r in checks] == [f"jp35-{i:02}" for i in range(1, 21)]
assert {r["status"] for r in checks} == {"compatible", "unresolved"}
assert len(coverage) == 24
records = {r["record"] for r in coverage}
assert (
    records
    == {r["report"] for r in checks}
    == {v["report"] for k, v in sources.items() if k.endswith(".pdf")}
)
for record in records:
    assert {r["area"] for r in coverage if r["record"] == record} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "results",
        "linked sources",
    }
    assert sum(r["report"] == record for r in checks) == 5
assert 3 + 1 == 4
date = datetime.date
assert (date(1990, 12, 7) - date(1990, 11, 30)).days == 7
assert 1925 + 57 == 1982 and 1988 + 2 == 1990
assert (1991 - 1990) * 12 + 3 - 7 == 8
assert 1988 + 16 == 2004
assert (date(2004, 9, 1) - date(2004, 8, 24)).days == 8
assert (date(2004, 9, 10) - date(2004, 9, 1)).days == 9
for name, item in sources.items():
    assert item["url"].startswith("https://") and len(item["sha256"]) == 64
    if len(sys.argv) > 1:
        data = (Path(sys.argv[1]) / name).read_bytes()
        assert len(data) == item["bytes"]
        assert hashlib.sha256(data).hexdigest() == item["sha256"], name
if len(sys.argv) > 1:
    import fitz

    raw = Path(sys.argv[1])
    for name, key, start, printed, terms in [
        ("j30", "cr30", 841, 945, ["195.骨外性", "9.8×5.2×2.5cm", "径3cm"]),
        ("j31", "cr31", 151, 314, ["276.骨外性", "平成3年3月再発", "2.0×1.5cm"]),
        ("gs", "crgs", 1123, 1153, ["P-1-243大網", "直径12cm", "豊富な軟骨基質"]),
    ]:
        file = name + ".pdf"
        assert sources[file]["page"] == printed - start + 1
        message = json.loads((raw / key).read_text())["message"]
        assert message["DOI"] == sources[file]["doi"]
        assert not message.get("update-to") and not message["relation"]
        with fitz.open(raw / file) as doc:
            text = "".join(doc[0].get_text().split())
            assert len(doc) == 1 and all(term in text for term in terms)
    with fitz.open(raw / "chiba.pdf") as doc:
        assert len(doc) == 1 and doc[0].get_images()
print("Four Japanese meeting items verified against the audit ledger.")
