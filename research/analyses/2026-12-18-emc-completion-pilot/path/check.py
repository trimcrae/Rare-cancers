import csv
import hashlib
import json
import re
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
areas = list(csv.DictReader((base / "coverage.csv").open()))
sources = json.loads((base / "sources.json").read_text())["items"]
assert [r["id"] for r in checks] == [f"path35-{i:02}" for i in range(1, 13)]
assert [r["id"] for r in checks if r["status"] != "compatible"] == ["path35-09"]
assert {r["report"] for r in checks} == {r["record"] for r in areas} == {"BCM:2025:13"}
assert len(areas) == 6 and {r["area"] for r in areas} == {
    "text",
    "tables",
    "figures",
    "supplements",
    "linked sources",
    "results",
}
ids = {q["pmid"] for src in sources.values() for q in src.get("records", [])}
assert set(re.findall(r"\b\d{7,8}\b", (base / "checks.csv").read_text())) <= ids | {
    "10100227"
}
assert round(100 * 20 / 30, 1) == 66.7
assert round(100 * 40 / 83) == 48 and round(100 * 35 / 76) == 46
for name, src in sources.items():
    assert src["url"].startswith("https://") and len(src["sha256"]) == 64
    if len(sys.argv) > 1 and src["bytes"]:
        raw = (Path(sys.argv[1]) / name).read_bytes()
        assert (
            len(raw) == src["bytes"]
            and hashlib.sha256(raw).hexdigest() == src["sha256"]
        )
if len(sys.argv) > 1:
    import fitz

    doc = fitz.open(str(Path(sys.argv[1]) / "bcm"), filetype="pdf")
    assert not doc.embfile_names() and not doc[29].get_links()
    assert "El Zein" in doc[2].get_text() and "ID# 14" in doc[30].get_text()
    page = " ".join(doc[29].get_text().split())
    for token in [
        "ID# 13",
        "six months",
        "23 x 10 x 7 cm",
        "10%",
        "NR4A3 gene region only",
    ]:
        assert token in page, token
print("Baylor abstract verified")
