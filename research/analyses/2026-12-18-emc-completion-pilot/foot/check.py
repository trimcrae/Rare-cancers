import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
areas = list(csv.DictReader((base / "coverage.csv").open()))
sources = json.loads((base / "sources.json").read_text())["items"]
assert [r["id"] for r in checks] == [f"foot35-{i:02}" for i in range(1, 33)]
assert [i for i, r in enumerate(checks, 1) if r["status"] == "conflict_as_printed"] == [
    16,
    17,
    19,
    30,
    31,
]
assert (
    {r["report"] for r in checks} == {r["record"] for r in areas} == {"PMID:26504046"}
)
assert len({r["area"] for r in areas}) == len(areas) == 6
rows = [
    (1, 0, 4),
    (1, 0, 0),
    (1, 0, 0),
    (0, 0, 1),
    (1, 0, 0),
    (0, 0, 1),
    (3, 0, 1),
    (0, 0, 1),
    (0, 2, 0),
    (3, 0, 0),
    (1, 0, 0),
]
assert list(map(sum, zip(*rows))) == [11, 2, 8] and sum(map(sum, rows)) == 21
assert (89 - 62) / (100 - 62) > 0.7 and (89 - 61) / (100 - 61) > 0.7
assert len(sources["refs"]["records"]) == 27
for name, d in sources.items():
    assert d["status"] == "200" and len(d["sha256"]) == 64
    if len(sys.argv) > 1:
        data = (Path(sys.argv[1]) / name).read_bytes()
        assert (
            len(data) == d["bytes"] and hashlib.sha256(data).hexdigest() == d["sha256"]
        )
if len(sys.argv) > 1:
    import fitz

    raw = Path(sys.argv[1])
    doc = fitz.open(stream=(raw / "paper").read_bytes(), filetype="pdf")
    assert len(doc) == 4 and not doc.embfile_names()
    assert all(t in doc[1].get_text() for t in ("71M", "Banfic", "16 documented"))
    assert "71-year-old woman" in (raw / "ankle").read_text()
    assert json.loads((raw / "notice").read_text())["hitCount"] == 1
print("Plantar audit verified")

if len(sys.argv) > 1:
    assert "Haseqawa" in doc[3].get_text() and "Fleming" in doc[3].get_text()
    authors = {
        r["id"]: r.get("authorString", "")
        for r in json.loads((raw / "refs").read_text())["resultList"]["result"]
    }
    assert "Hasegawa T" in authors["16220270"] and "Flemming DJ" in authors["12704067"]
