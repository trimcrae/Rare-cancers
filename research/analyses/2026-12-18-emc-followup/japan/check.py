import csv
import hashlib
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
m = json.loads((here / "sources.json").read_text())
ids = m["identifiers"]
rows = list(csv.DictReader((here / "checks.csv").open()))
areas = list(csv.DictReader((here / "coverage.csv").open()))
assert len(rows) == len({r["id"] for r in rows}) == 12
assert all(r["root"] and all(r.values()) for r in rows)
assert {r["report"] for r in rows} == {ids["362"], ids["368"]}
assert [r["root"] for r in rows if r["status"] == "conflict_as_printed"] == [
    "jp32-knee-name"
]
assert len(areas) == 30
for key in ids.values():
    assert len({a["area"] for a in areas if a["record"] == key}) == 6
assert 12 + 8 == 20 and 3 * 12 + 1 > (1997 - 1996) * 12 + 6 - 5
assert round(4 - 3.3, 1) == 0.7
assert {v["report"] for v in m["items"].values()} == set(ids.values())
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, d in m["items"].items():
        b = (raw / k).read_bytes()
        assert len(b) == d["bytes"] and hashlib.sha256(b).hexdigest() == d["sha256"], k
    assert "術後1年の現在まで再発，転移はみられていない" in (raw / "ishi").read_text()
    s = (raw / "ci_doi30").read_text()
    for phrase in [
        "術後1年8カ月の経過で再発転移を認めていない",
        "軟骨内腫",
        "再発や転位",
    ]:
        assert phrase in s
    for key in ["ishiupd", "kneecor"]:
        assert json.loads((raw / key).read_text())["message"]["total-results"] == 0
    assert (raw / "knee.png").read_bytes().startswith(b"\x89PNG")
    index = (raw / "searchCi").read_text()
    for key in ids.values():
        if key.startswith("NDL"):
            assert key.split("-I")[1] in index
print("12 comparisons, two partial reviews, three access leads")
