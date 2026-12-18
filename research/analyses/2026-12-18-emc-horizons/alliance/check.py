"""Verify the printed comparisons offline. Pass ../raw for cached file checks."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from math import comb
from pathlib import Path

here = Path(__file__).resolve().parent


def tail(n, k, p):
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))


def invert(n, k, alpha):
    low, high = 0, 1
    for _ in range(65):
        mid = (high + low) / 2
        if tail(n, k, mid) < alpha:
            low = mid
        else:
            high = mid
    return round(100 * mid, 3)


def cp(n, k, level):
    a = (1 - level) / 2
    return [invert(n, k, a), invert(n, k + 1, 1 - a)]


def rows(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


checks = rows("checks.csv")
cov = rows("coverage.csv")
assert [c["id"] for c in checks] == [f"al29-{i:02}" for i in range(1, 19)]
assert all(None not in row and all(row.values()) for row in cov + checks)
assert {c["report"] for c in checks} == {
    "PMID:29370992",
    "CTG:NCT02500797",
    "PMID:39343511",
}
for report in {c["report"] for c in checks}:
    assert {c["area"] for c in cov if c["record"] == report} == {
        "text",
        "figures",
        "tables",
        "supplements",
        "results",
        "linked sources",
    }
assert 43 + 42 + 29 + 29 + 21 == 164
assert 13 + 14 + 29 + 21 == 77 and 2 * (9 + 12 + 12) == 66
assert 20 + 21 == 13 + 28 == 41 and 86 - 4 == 33 + 49 == 82
assert 7 + 1 == 8 and round(800 / 42) == 19
assert [
    round(100 * k / n, 1) for k, n in [(15, 42), (29, 42), (18, 42), (4, 13), (8, 14)]
] == [35.7, 69, 42.9, 30.8, 57.1]
assert round(tail(38, 5, 0.05), 5) == 0.03973 and round(tail(38, 5, 0.2), 5) == 0.90143
for n in (41, 42):
    assert [k for k in range(n + 1) if round(100 * k / n) == 12] == [5]
assert min(600 / n for n in range(6, 43)) > 14
assert [cp(42, k, 0.90) for k in (5, 6)] == [[4.81, 23.416], [6.409, 26.262]]
assert [cp(42, k, 0.95) for k in (5, 6)] == [[3.981, 25.632], [5.428, 28.539]]
assert [
    [round(v) for v in cp(n, k, 0.92)] for n, k in [(41, 6), (41, 5), (38, 2), (38, 6)]
] == [[6, 28], [5, 25], [1, 16], [7, 30]]
items = json.loads((here / "sources.json").read_text())["items"]
assert len(items) == 20
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, m in items.items():
        b = (raw / k).read_bytes()
        assert len(b) == m["bytes"] and hashlib.sha256(b).hexdigest() == m["sha256"], k

    def prose(key):
        return " ".join("".join(ET.parse(raw / key).getroot().itertext()).split())

    p = prose("PMC6126546")
    assert p.count("extraskeletal myxoid chondrosarcoma (1)") == 2
    assert all(x in p for x in ["6/42", "5/42", "15 (31·6%)", "29 (71% of 42)"])
    assert "N (n=41) and N+I (n=42)" in prose("PMC11440204")
    outcomes = json.loads((raw / "02500797").read_text())["resultsSection"][
        "outcomeMeasuresModule"
    ]["outcomeMeasures"]
    assert (
        len(outcomes) == 15
        and sum(x["reportingStatus"] == "POSTED" for x in outcomes) == 8
    )
    m = outcomes[3]
    assert [x["value"] for x in m["denoms"][0]["counts"]] == ["42", "42"]
    assert m["dispersionType"] == "90% Confidence Interval"
    assert [x["value"] for x in m["classes"][0]["categories"][0]["measurements"]] == [
        "10",
        "12",
    ]
    assert all(
        json.loads((raw / k).read_bytes())["message"]["total-results"] == 0
        for k in ("corr", "cr29370992")
    )
print("Verified 18 A091401 comparisons across three linked records.")
