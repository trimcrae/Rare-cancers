"""Run offline. An optional receipt directory verifies source bytes and comparator identities."""

import csv
import gzip
import hashlib
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
checks = list(csv.DictReader((here / "checks.csv").open()))
coverage = list(csv.DictReader((here / "coverage.csv").open()))
items = json.loads((here / "sources.json").read_text())["items"]
assert all(row["root"] for row in checks)
assert len({row["id"] for row in checks}) == len(checks)
for key in {row["report"] for row in checks}:
    assert {row["area"] for row in coverage if row["record"] == key} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
assert [row["root"] for row in checks if row["status"] == "conflict_as_printed"] == [
    "mol32-stain"
]
# Guo §2. Counts implied by approximate percentages, not raw observations.
threshold, case1, case2 = [200 * n // 100 for n in (15, 25, 30)]
assert threshold == 30 < case1 == 50 < case2 == 60
assert 60 / 30 == 2
# Agaram Table 1, including two unresolved partners
partners = [16, 7, 1, 2]
assert [round(n * 100 / sum(partners)) for n in partners[:3]] == [62, 27, 4]
assert 75 + 27 + 4 == 106
assert 24 + 17 == 41
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for name, info in items.items():
        data = (raw / name).read_bytes() if info["bytes"] else b""
        assert hashlib.sha256(data).hexdigest() == info["sha256"], name
    with gzip.open(raw / "matrix.gz", "rt") as source:
        rows = [
            r
            for r in csv.reader(source, delimiter="\t")
            if r and r[0].startswith("!Sample_")
        ]
    names = rows[0]
    fields = [r for r in rows if r[0] == "!Sample_characteristics_ch1"]
    assert len(names[1:]) == 212 and len(set(zip(fields[0][1:], fields[1][1:]))) == 9
    j = names.index("AC277")
    assert rows[1][j] == "GSM2627056"
    assert [r[j] for r in fields[:2]] == [
        "type: liver metastasis",
        "origin: small intestine",
    ]
    for label in ("AC425", "AC115"):
        assert [r[names.index(label)] for r in fields[:2]] == [
            "type: primary",
            "origin: pancreas",
        ]
    for key in ("gnotice", "bnotice", "unotice"):
        assert json.loads((raw / key).read_text())["message"]["total-results"] == 0
print(len(checks), "checks,", len(coverage), "coverage entries")
