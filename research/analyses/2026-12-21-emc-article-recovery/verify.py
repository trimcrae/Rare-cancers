"""Replay packet 78 arithmetic, receipts and optional cached source checks."""

import csv
import hashlib
import json
import sys
import zipfile
from fractions import Fraction as F
from pathlib import Path
from xml.etree import ElementTree as ET

d = Path(__file__).resolve().parent


def read(file):
    with (d / file).open() as f:
        return list(csv.DictReader(f))


def digest(b):
    return hashlib.sha256(b).hexdigest()


sources = json.loads((d / "sources.json").read_text())
lookup = {r["key"]: r for r in sources}
routes = read("routes.csv")
assert len(lookup) == len(sources) == len(set(x["url"] for x in sources)) == 68
assert len(set(x["record"] for x in routes)) == len(routes) == 15
assert set(lookup) == {k for r in routes for k in r["requests"].split()}
for r in routes:
    assert all(lookup[k]["record"] == r["record"] for k in r["requests"].split())
assert lookup["135a"]["bytes"] == 580236
checks = read("evidence.csv")
assert len(checks) == 10
assert {x["id"] for x in checks} | {"report"} == {
    r["id"] for r in read("challenge.csv")
}
assert sum(r["routed"] == "Yes" for r in read("challenge.csv")) == 5
assert read("judgments.csv")[0]["grade"] == "Not major"
assert {r["area"] for r in read("coverage.csv")} == {
    "text",
    "tables",
    "figures",
    "supplements",
    "linked sources",
    "results",
}
longest, limit, product = (
    1 - F(14, 16),
    1 - F(135, 165),
    1 - F(14 * 12 * 10, 16 * 13 * 12),
)
assert longest < limit < F(3, 10) < product
assert 171 - 29 - 8 == 6 + 128 == 134
print(
    "Longest diameter, rounding bound, three-axis product:",
    *[f"{x:.2%}" for x in map(float, (longest, limit, product))],
)
if len(sys.argv) > 1:
    cache = Path(sys.argv[1])

    def file(k):
        return cache / lookup[k]["sha256"]

    for row in sources:
        if row["sha256"]:
            b = file(row["key"]).read_bytes()
            assert digest(b) == row["sha256"] and len(b) == row["bytes"]
    assert file("135a").read_bytes().startswith(b"%PDF")
    images = []
    for key in ("135d", "135e"):
        with zipfile.ZipFile(file(key)) as z:
            images.append(
                [
                    digest(z.read(n))
                    for n in sorted(z.namelist())
                    if n.startswith("word/media/")
                ]
            )
            raw = " ".join(
                "".join(ET.fromstring(z.read("word/document.xml")).itertext()).split()
            )
            assert "30 × 20" in raw and "six months" in raw.lower()
    assert len(images[0]) == 4 and images[0] == images[1]
    for k, pii in [
        ("7o", "S1470204519303195"),
        ("206k", "S0959804918313984"),
        ("6e", "S0959804914002561"),
    ]:
        text = file(k).read_text()
        assert (
            pii + "-main.pdf" in text
            and "accesso riservato" in text
            and "Richiedi una copia" in text
        )
    print(
        "Verified cached responses, draft image pairs and three restricted file listings."
    )
