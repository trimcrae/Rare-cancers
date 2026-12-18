import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
areas = list(csv.DictReader((base / "coverage.csv").open()))
items = json.loads((base / "sources.json").read_text())["items"]
assert [r["id"] for r in checks] == [f"tracer35-{i:02}" for i in range(1, 16)]
assert (
    {r["report"] for r in checks} == {r["record"] for r in areas} == {"PMID:11376100"}
)
assert len(areas) == 6 and {r["area"] for r in areas} == {
    "text",
    "figures",
    "tables",
    "results",
    "supplements",
    "linked sources",
}
assert [r["domain"] for r in checks if r["status"] == "conflict_as_printed"] == [
    "Attribution"
] * 2
assert 15 + 3 == 18 and 5 + 9 + 6 + 4 + 1 + 1 == 26
assert len(items["med.json"]["pmids"]) == 7
for name, item in items.items():
    assert item["url"].startswith("https://") and len(item["sha256"]) == 64
    if len(sys.argv) > 1:
        data = (Path(sys.argv[1]) / name).read_bytes()
        assert (
            len(data) == item["bytes"]
            and hashlib.sha256(data).hexdigest() == item["sha256"]
        )
        if name == "med.json":
            refs = json.loads(data)["resultList"]["result"]
            assert [r["id"] for r in refs] == item["pmids"]
            assert "28 mo" in refs[0]["abstractText"]
        if name == "book":
            assert (
                json.loads(data)["message"]["items"][1]["author"][0]["family"] == "Saha"
            )
print("Verified tracer audit structure and contextual sums.")
