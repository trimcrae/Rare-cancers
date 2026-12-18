import csv
import hashlib
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
coverage = list(csv.DictReader((base / "coverage.csv").open()))
sources = json.loads((base / "sources.json").read_text())["items"]
assert [c["id"] for c in checks] == [f"preprint35-{i:02}" for i in range(1, 12)]
assert len({c["root"] for c in checks}) == 3
assert len(coverage) == 24 and all(c["outcome"] == "Unresolved" for c in coverage)
for v in range(1, 5):
    doi = "10.32388/vl3ljr" + ("" if v == 1 else f".{v}")
    assert sources[f"261-{129 - v}"]["doi"] == doi
    assert {c["area"] for c in coverage if c["record"] == doi} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert sum(c["report"] == doi for c in checks) == (2 if v == 1 else 3)


def wilson(k, n, sign):
    z = 1.96
    p = k / n
    radius = z * (p * (1 - p) / n + z**2 / (4 * n**2)) ** 0.5
    return (p + z**2 / (2 * n) + sign * radius) / (1 + z**2 / n)


assert 46 + 9 + 2 + 1 == 58 and 15 + 3 == 18
assert round(100 * (46 * 10 / 15 + 9) / 58, 1) == 68.4
assert all(round(100 * k / 58, 1) != 68.4 for k in range(59))
for sign, endpoint in [(-1, 39.9), (1, 82.8)]:
    value = (46 * wilson(10, 15, sign) + 9 * wilson(3, 3, sign)) / 58
    assert round(100 * value, 1) == endpoint
assert 2023 - 2002 == 21 and 2 + 1 == 3
assert sources["258-s1"]["sha256"] == sources["259-s1"]["sha256"]
assert sources["260-s1"]["sha256"] == sources["261-s1"]["sha256"]
assert sources["258-s1"]["sha256"] != sources["261-s1"]["sha256"]
if len(sys.argv) > 1:
    import fitz

    raw = Path(sys.argv[1])
    for key, item in sources.items():
        data = (raw / key).read_bytes()
        assert hashlib.sha256(data).hexdigest() == item["sha256"]
        if key.startswith("261-12"):
            with fitz.open(stream=data, filetype="pdf") as doc:
                title = doc[0].get_text().lower()
                assert item["doi"] in title and f"preprint v{item['version']}" in title
        if key in ("chen", "pan", "huang"):
            record = json.loads(data)["resultList"]["result"][0]
            assert record["pmid"] == item["pmid"] and record["doi"] == item["doi"]
    noncomment = {
        b"".join(
            line
            for line in (raw / f"{i}-s1").read_bytes().splitlines(True)
            if not line.startswith(b"#")
        )
        for i in range(258, 262)
    }
    assert len(noncomment) == 1
print("Four versions, three shared questions, no completed audits")
