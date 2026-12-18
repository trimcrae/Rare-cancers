"""Check the printed boundaries and compare the saved public receipts if supplied."""

import csv
import hashlib
import json
import sys
from fractions import Fraction
from math import comb
from pathlib import Path
from xml.etree import ElementTree as ET

base = Path(__file__).resolve().parent
rows = list(csv.DictReader((base / "checks.csv").open()))
items = json.loads((base / "sources.json").read_text())["items"]
docs = {k: x for k, x in items.items() if k.endswith(".pdf")}
assert len(docs) == 23 and len({x["url"] for x in docs.values()}) == 23
assert len(rows) == 13 and {
    r["root"]
    for r in rows
    if r["status"] == "conflict_as_printed" and r["stream"] != "mixed_context"
} == {"geis52-drilon-landmark"}
assert docs["geis09.pdf"]["sha256"] == docs["geis11.pdf"]["sha256"]
assert docs["geis00.pdf"]["sha256"] != docs["geis12.pdf"]["sha256"]
assert (2 + 6) * 100 / 32 == 25 and 40 - 25 == 15
assert 2 + 18 + 2 == 22 and round(1600 / 23, 1) == 69.6


def rejection(p, gate):
    def prob(n, i):
        return comb(n, i) * p**i * (1 - p) ** (n - i)

    return sum(
        prob(20, i) * prob(2, j)
        for i in range(gate, 21)
        for j in range(3)
        if i + j >= 15
    )


for p, a, b in [
    (Fraction(1, 2), 0.066900, 0.048418),
    (Fraction(4, 5), 0.943855, 0.908943),
]:
    assert rejection(p, 13) == rejection(p, 0)
    assert (
        round(float(rejection(p, 13)), 6) == a
        and round(float(rejection(p, 14)), 6) == b
    )
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, v in items.items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
    ctis = json.loads((raw / "ctis").read_text())
    assert {d["uuid"] for d in ctis["documents"]} == {
        d["url"].split("/")[-2] for d in docs.values()
    }
    ps = [
        " ".join("".join(p.itertext()).split())
        for p in ET.parse(raw / "PMC2779719").iter("p")
    ]
    assert any(
        all(
            a in p
            for a in [
                "25% (8 of 32",
                "29 of 32",
                "median PFS was 5.2",
                "69%, 65%, 40%, and 26%",
            ]
        )
        for p in ps
    )
    assert (
        "8.5 months"
        in ET.parse(raw / "24703573pm").find('.//AbstractText[@Label="RESULTS"]').text
    )
    assert "median PFS was 13 months" in (raw / "asco11062").read_text()
    assert (
        "77% with 16/23"
        in json.loads((raw / "11513").read_text())["message"]["abstract"]
    )
print(
    "GEIS-52 verified attachment identities and conditional calculations. Inspect scanned pages separately."
)
