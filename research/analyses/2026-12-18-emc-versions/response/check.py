"""Check linked sources and numerical sensitivities, optionally with local receipts."""

import csv
import hashlib
import json
import sys
from fractions import Fraction
from math import comb
from pathlib import Path

base = Path(__file__).resolve().parent
checks = list(csv.DictReader((base / "checks.csv").open()))
coverage = list(csv.DictReader((base / "coverage.csv").open()))
src = json.loads((base / "sources.json").read_text())["items"]
assert [r["id"] for r in checks] == [f"resp34-{i:02}" for i in range(1, 20)]
reports = {r["report"] for r in checks}
assert reports == {src[k]["doi"] for k in ("36pdf", "c37", "ascoOA")} | {
    "PMID:" + src["brown"]["pmid"]
}
assert len(coverage) == 24
for report in reports:
    assert {r["area"] for r in coverage if r["record"] == report} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert all(all(r.values()) for r in checks if r["report"] == report)

# Patel. Risk sets strictly decrease between deaths, including tied deaths
# represented as successive removals. Include 0 to 3 observed deaths by year 10.
from itertools import combinations
from math import prod

possible = {
    prod(Fraction(i - 1, i) for i in risk)
    for deaths in range(4)
    for risk in combinations(range(1, 12), deaths)
}
assert not any(Fraction(845, 1000) <= s < Fraction(855, 1000) for s in possible)
assert max(s for s in possible if s < 0.85) == Fraction(5, 6)
assert min(s for s in possible if s > 0.85) == Fraction(6, 7)
assert 23 - 3 == 20 and 8 / 20 == 0.4 and 100 - 61 == 39
assert 85 - 66 == 19 and 3 + 8 == 11
assert comb(6, 4) == 15
# At most 3 events. Put all censors before events for lowest possible survival.
assert (11 - 4 - 3) / (11 - 4) > 0.5 and (11 - 5 - 3) / (11 - 5) == 0.5
assert not any(76.45 <= n * 100 / 270 < 76.55 for n in range(271))
assert [x - 76.5 for x in (82, 88)] == [5.5, 11.5]
assert 2015 - 2004 + 1 == 12 and 2012 - 2004 + 1 == 9 and 94 - 85 == 9

for k, v in src.items():
    assert len(v["sha256"]) == 64 and (v.get("utc") or v["checked"])
    if len(sys.argv) > 1 and v["bytes"]:
        b = (Path(sys.argv[1]) / k).read_bytes()
        assert len(b) == v["bytes"] and hashlib.sha256(b).hexdigest() == v["sha256"], k
if len(sys.argv) > 1:
    import fitz
    from bs4 import BeautifulSoup

    raw = Path(sys.argv[1])
    for name, i, anchors in [
        ("36pdf", 1, ["Narhire", "65-85%", "waist"]),
        ("narfull", 0, ["right waist", "25x25x10", "Narhire"]),
    ]:
        with fitz.open(raw / name, filetype="pdf") as doc:
            assert len(doc) == 3 and all(a in doc[i].get_text() for a in anchors)

    def read(name):
        return json.loads((raw / name).read_text())

    for k in ("jcdrnotice", "brownupdate"):
        assert read(k)["message"]["total-results"] == 0
    for k, phrase in [
        ("ogura", "91/84"),
        ("kawa", "88% at 10 years"),
        ("kem", "156 assessable"),
        ("brown", "76.5%"),
        ("patel", "Eleven patients"),
    ]:
        assert phrase in read(k)["resultList"]["result"][0]["abstractText"]
    asc = read("ascoOA")["abstract_inverted_index"]
    indexed = sorted((i, w) for w, positions in asc.items() for i in positions)
    assert [i for i, w in indexed] == list(range(379))
    assert "median PFS is 34 mos" in " ".join(w for i, w in indexed)
    assert "thoracic wall" in read("c37")["message"]["abstract"]
    assert "OJCMCR-2159.pdf" in (raw / "casenov").read_text()

    def table(name):
        return (
            BeautifulSoup((raw / name).read_bytes(), "xml")
            .find("table")
            .get_text(" ", strip=True)
        )

    assert "9 73 M Thigh 18 81 93 143" in table("PMC4110079")
    assert table("axxml").count("EWSR1") == 7 and table("axxml").count("TAF15") == 5
print("Verified 19 checks across four records")
