"""Offline packet checks. Optional argument is the external source directory."""

import csv
import hashlib
import json
import math
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

base = Path(__file__).resolve().parent
checks, coverage = [
    list(csv.DictReader((base / name).read_text().splitlines()))
    for name in ("checks.csv", "coverage.csv")
]
assert [r["id"] for r in checks] == [f"td30-{i:02}" for i in range(1, 16)]
assert all(None not in r and all(r.values()) for r in checks + coverage)
for key, count in zip(("PMID:32213540", "CTG:NCT02564900", "PMID:33999422"), (5, 8, 2)):
    assert sum(r["report"] == key for r in checks) == count
    assert {r["area"] for r in coverage if r["record"] == key} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }


def tail(n, k, p):
    return sum(math.comb(n, j) * p**j * (1 - p) ** (n - j) for j in range(k, n + 1))


def inverse(n, k, q):
    lo, hi = 0, 1
    for _ in range(60):
        p = (lo + hi) / 2
        if tail(n, k, p) < q:
            lo = p
        else:
            hi = p
    return round(100 * p, 1)


assert [round(100 * tail(60, 15, p), 2) for p in (0.15, 0.30)] == [2.91, 83.79]
assert [round(500 / n, 1) for n in (22, 23)] == [22.7, 21.7]
assert 60 - 9 - 3 - 10 == 38
assert 22 - 3 - 8 == 6 + 3 + 0 + 2
assert 27 + 262 == 292 - 3 and 645 - 3 - 3 == 512 + 48 + 79 == 639
assert 258 + 235 - 152 - 4 == 337
assert 18 + 20 + 21 == 59 and 2 + 5 + 12 + 3 + 1 == 23
for k, expected in [(7, [30.4, 13.2, 52.9]), (19, [82.6, 61.2, 95.0])]:
    assert [
        round(100 * k / 23, 1),
        inverse(23, k, 0.025),
        inverse(23, k + 1, 0.975),
    ] == expected

items = json.loads((base / "sources.json").read_text())["items"]
for name, row in items.items():
    assert (
        row["checked"]
        and row["url"].startswith("https://")
        and len(row["sha256"]) == 64
    )
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        data = (raw / name).read_bytes()
        assert (
            len(data) == int(row["bytes"])
            and hashlib.sha256(data).hexdigest() == row["sha256"]
        )
if len(sys.argv) > 1:
    results = json.loads((raw / "02564900").read_bytes())["resultsSection"]
    flow = results["participantFlowModule"]["periods"][1]
    assert (
        sum(int(x["numSubjects"]) for x in flow["milestones"][0]["achievements"]) == 265
    )
    assert (
        sum(int(x["reasons"][-1]["numSubjects"]) for x in flow["dropWithdraws"]) == 22
    )
    measures = results["outcomeMeasuresModule"]["outcomeMeasures"]
    assert sum(int(x["value"]) for x in measures[0]["denoms"][0]["counts"]) == 304
    for i, measure in enumerate(measures):
        assert any(
            "Gastric" in a["title"]
            and "5.4" in a["title"]
            and "6.4" in a["description"]
            for a in measure["groups"]
        )
        group = next(a["id"] for a in measure["groups"] if "Other Solid" in a["title"])
        if i < 7:
            assert "extraskeletal myxoide chondrosarcoma" in measure["description"]
            assert "5.4 mg/kg" in measure["description"]
        counts = {a["groupId"]: int(a["value"]) for a in measure["denoms"][0]["counts"]}
        assert counts[group] == ([23] * 7 + [58, 59, 59, 58, 59])[i]
        values = [
            m["value"]
            for c in measure["classes"]
            for a in c["categories"]
            for m in a["measurements"]
            if m["groupId"] == group
        ]
        assert (
            values
            == [
                "30.4",
                "82.6",
                "2 5 12 3 1",
                "NA",
                "1.6",
                "11.0",
                "23.4",
                "631 683",
                "150",
                "2.02",
                "5.61",
                "59 59 37 30 18 9 5 2 5 5 14 13 22 17",
            ][i].split()
        )
    article = "".join(ET.parse(raw / "PMC8292921").getroot().itertext())
    assert "5 (21.7)" in article and "ALT decreased" in article
    assert "column heading as the denominator" in article
    assert "Part 2d" in "".join(ET.parse(raw / "yinxml").getroot().itertext())
    for f in raw.glob("*.docx"):
        with zipfile.ZipFile(f) as z:
            doc = "".join(ET.fromstring(z.read("word/document.xml")).itertext())
            if f.name.startswith("39998318"):
                assert "ALTincreased" in doc.replace(" ", "")
    protocol = subprocess.check_output(["pdftotext", "-layout", raw / "sap.pdf", "-"])
    compact = b"".join(protocol.split())
    assert b"morethan14respondersoutof60" in compact
    assert b"least5mm" in compact and b"fromthedateofthefirstdose" in compact
print("15 checks verified", len(items), "receipts")
