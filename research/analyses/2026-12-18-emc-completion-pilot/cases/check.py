"""Recheck the public-source register and numerical comparisons offline."""

import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent


def rows(name):
    with (base / name).open() as f:
        return list(csv.DictReader(f))


checks = rows("checks.csv")
coverage = rows("coverage.csv")
sources = json.loads((base / "sources.json").read_text())["items"]
assert (
    {x["report"] for x in checks}
    == {x["record"] for x in coverage}
    == {sources["25dr"]["doi"]}
)
assert len(coverage) == 6 and {x["area"] for x in coverage} == {
    "text",
    "tables",
    "figures",
    "supplements",
    "linked sources",
    "results",
}
assert [x["id"] for x in checks] == [f"cases35-{i:02}" for i in range(1, 31)]
assert all(all(x.values()) for x in checks + coverage)
assert {x["root"] for x in checks if x["status"] == "conflict_as_printed"} == {
    "cases35-fig"
}
assert sum(x["status"] == "conflict_as_printed" for x in checks) == 2
assert [round(100 * n / d) for n, d in [(27, 73), (40, 83), (19, 73), (35, 76)]] == [
    37,
    48,
    26,
    46,
]
assert [100 * x / 40 for x in (17, 23)] == [42.5, 57.5]
assert [round(100 * x / 83, 1) for x in (17, 23)] == [20.5, 27.7]
assert 82 - 71 == 11 and 11 + 13 - 15 == 9 and 4 + 3 + 3 == 10
assert [round(40 * x / 100) for x in (60, 20, 10, 10)] == [24, 8, 4, 4]
assert len({x.get("pmid") for x in sources.values()} - {None}) == 14
for key, item in sources.items():
    assert item["url"].startswith("http") and item["doi"] and len(item["sha256"]) == 64
    assert item.get("utc") or item.get("checked")
    if len(sys.argv) > 1:
        data = (Path(sys.argv[1]) / key).read_bytes()
        assert (
            len(data) == int(item["bytes"])
            and hashlib.sha256(data).hexdigest() == item["sha256"]
        ), key
        if item.get("pmid") and key.startswith("25"):
            record = json.loads(data)["resultList"]["result"][0]
            assert record["id"] == item["pmid"] and record["doi"] == item["doi"]
print(len(checks), "checks,", len(coverage), "areas,", len(sources), "receipts")
