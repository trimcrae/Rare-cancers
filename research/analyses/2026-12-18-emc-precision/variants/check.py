"""Replay sensitivity analyses and optionally verify cached source documents."""

import csv
import hashlib
import json
import math
import re
import subprocess
import sys
from itertools import product
from pathlib import Path

p = Path(__file__).resolve().parent


def load(name, header):
    with (p / name).open() as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == header.split()
        rows = list(reader)
        assert all(None not in x and all(x.values()) for x in rows)
        return rows


a = load(
    "checks.csv",
    "id report stream domain locator reported test status reader_guidance root",
)
b = load("coverage.csv", "record area locator assessment outcome")
d = json.loads((p / "sources.json").read_text())
assert len(a) == 11 and len(b) == 30 and len(d["identifiers"]) == 5
assert all(
    x["id"] == f"rerecent-{j:02}"
    and x["root"].startswith("rerecent-")
    and x["status"] in {"compatible", "conditional", "unresolved"}
    for j, x in enumerate(a, 1)
)
for key in d["identifiers"]:
    rec = "PMID:" + key if key.isdigit() else key
    assert any(x["report"] == rec.lower() for x in a)
    assert {x["area"] for x in b if x["record"] == rec} == {
        "text",
        "results",
        "tables",
        "figures",
        "supplements",
        "linked sources",
    }
assert all(x["outcome"] == "Unresolved" for x in b)


def matching_tables(sizes, target):
    # Conditional fixed margins. Compare integer masses exactly, including ties.
    matches = {}
    for m in range(max(1, 10 - (44 - sum(sizes))), 11):
        weights = {
            events: math.prod(math.comb(n, e) for n, e in zip(sizes, events))
            for events in product(*(range(min(n, m) + 1) for n in sizes))
            if sum(events) == m
        }
        total = math.comb(sum(sizes), m)
        assert sum(weights.values()) == total
        for cells, weight in weights.items():
            prob = sum(v for v in weights.values() if v <= weight) / total
            if round(prob, 3) == target:
                matches[cells] = round(prob, 6)
    return matches


assert [round(n * 100 / 34) for n in (6, 18, 10)] == [18, 53, 29]
assert matching_tables((6, 18, 10), 0.035) == {(3, 6, 0): 0.034755}
assert not matching_tables((6, 28), 0.035)
assert matching_tables((25, 10), 0.084) == {(7, 0): 0.083526}
for groups in [(25, 6), (25, 5, 1), (25, 5, 1, 2, 2)]:
    assert not matching_tables(groups, 0.084)
profiles = [round(sum(x) * 100 / 30) for x in product(range(6), repeat=6)]
assert [profiles.count(k) for k in (90, 97, 93)] == [56, 6, 21]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, item in d["items"].items():
        data = (raw / k).read_bytes()
        assert item["key"] == k and len(data) == item["bytes"]
        assert hashlib.sha256(data).hexdigest() == item["sha256"], k

    def body(k):
        return (raw / k).read_text()

    def abstract(k):
        return json.loads(body(k))["resultList"]["result"][0]["abstractText"]

    def pairs(k):
        return set(re.findall(r"[A-Z0-9]+::NR4A[23]", abstract(k)))

    assert pairs("2_core") & pairs("5_core") == {"EWSR1::NR4A3"}
    assert "two FUS::NR4A3" in abstract("5_core") and "FUS::NR4A2" in pairs("5_core")
    assert "ESWR1::NR4A3" in body("4_fig3") and "EWSR1::NR4A3" in body("4_tab3")
    assert "HGNC:3508" in body("gene") and 'numFound="0"' in body("minus")
    assert 'id="ref-CR6">Ashburner' in body("two")
    pdf = subprocess.check_output(["pdftotext", str(raw / "pre"), "-"]).decode()
    deposit = d["linked_records"][1]
    assert deposit["printed_doi"].lower() == deposit["doi"]
    assert "doi.org/" + deposit["printed_doi"] in pdf
    assert "FUS, reported in two of five" in pdf and "Chen X, He X" in pdf
    assert "abdominal wall" in abstract("e38271245") and "right leg" in abstract(
        "3_core"
    )
    assert "supports, and walking and gait" in body("en")
    assert "97 %" in body("6_cross")
print(
    len(a),
    "checks,",
    len(b),
    "sections,",
    len(d["items"]),
    "receipts. Raw tested",
    len(sys.argv) > 1,
)
