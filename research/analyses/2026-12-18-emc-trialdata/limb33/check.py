import csv
import hashlib
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
items = json.loads((here / "sources.json").read_text())["items"]
checks = list(csv.DictReader((here / "checks.csv").open()))
areas = list(csv.DictReader((here / "coverage.csv").open()))
assert {r["report"] for r in checks} == {"PMID:33299576"}
assert len({r["id"] for r in checks}) == len(checks)
assert len({r["record"] for r in areas}) == 5
assert {r["area"] for r in areas if r["record"] == "PMID:33299576"} == {
    "text",
    "figures",
    "tables",
    "results",
    "supplements",
    "linked sources",
}
assert [round(100 * d / 54, 1) for d in (57.5, 87.2)] == [106.5, 161.5]
assert [54 * p / 100 for p in (105, 95, 50)] == [56.7, 51.3, 27]
assert 54 / 9 == 6 and 20 * 100 == 2000

if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for name, receipt in items.items():
        if receipt["sha256"]:
            data = (raw / name).read_bytes()
            assert len(data) == receipt["bytes"]
            assert hashlib.sha256(data).hexdigest() == receipt["sha256"], name

    def read(key):
        return json.loads((raw / key).read_text())

    def hits(index):
        return {v["@id"] for v in read("385_cin" + str(index))["items"]}

    assert len(hits(0)) == 19 and len(hits(1)) == 8
    assert len(hits(3)) == 2 and hits(3) <= hits(0)
    assert read("385_notice")["message"]["total-results"] == 0
    assert len(read("385_cited")["results"]) == 5
    assert len(read("385_refs")["resultList"]["result"]) == 13
    assert b"SBRT does not limit the highest dose" in (raw / "385_ref6").read_bytes()
    assert b"extraskeletal mucinous" in (raw / "385_xml").read_bytes()
