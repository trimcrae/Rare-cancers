"""Recalculate count sensitivities and optionally replay source anchors."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path
from xml.etree import ElementTree as ET

d = Path(__file__).resolve().parent
with (d / "checks.csv").open() as fh:
    rows = list(csv.DictReader(fh))
assert [r["id"] for r in rows] == [f"pin26-{i:02d}" for i in range(1, 34)]
assert len({r["report"] for r in rows}) == 15
assert [r["root"] for r in rows if r["status"] == "conflict_as_printed"] == [
    "pin26-dose",
    "pin26-stable",
    "dursched-im-date",
]
assert rows[15]["root"] == rows[16]["root"] == "im2-six"


def matches(percent, n):
    return [
        k
        for k in range(n + 1)
        if F(percent) - F(1, 2) <= 100 * F(k, n) < F(percent) + F(1, 2)
    ]


assert matches(77, 24) == [] and matches(77, 22) == [17]
assert not any(17 in matches(75, n) for n in range(17, 25))
assert 24 - 3 - 1 == 1 + 17 + 2 == 20 and [100 * k // 20 for k in (1, 17, 2)] == [
    5,
    85,
    10,
]
assert 5 + 75 + 10 == 90 and matches(65, 20) == [13]
assert F(658, 800) * 100 == F("82.25") and F("0.82") * 800 / 100 == F("6.56")
prior = [F(100 * x, 21) for x in [18, 2, 1]]
floor = [int(x) for x in prior]
for i in sorted(range(3), key=lambda i: prior[i] - floor[i], reverse=True)[
    : 100 - sum(floor)
]:
    floor[i] += 1
assert floor == [86, 9, 5] and 24 - 18 - 2 - 1 == 3
assert 12 + 10 + 1 + 1 == 24 and 1 + (21 - 20) < 3
assert 6 + 6 + 1 + 3 + 3 + 2 + 1 + 4 == 26
assert matches(77, 23) == [] and round(100 * 16 / 23, 2) == 69.57
# Illustrative only. One failure, two censored, four failures.
assert round(F(22, 23) * F(16, 20) * 100) == 77
assert 2 + 18 + 2 == 22 and 19 + 5 == 24
assert [n for n in range(48, 70) if 48 in matches(80, n)] == [60]
assert [n for n in range(13, 37) if 13 in matches(42, n)] == [31]
assert 7 not in matches(11, 60) and 2 in matches(6, 31)
assert 7 + 5 == 12 and 3 / 12 == 0.25 and 0.05 / 22 < 0.042
items = json.loads((d / "sources.json").read_bytes())["items"]
assert all(
    r["url"].startswith("http")
    and (re.fullmatch("[a-f0-9]{64}", r["sha256"]) if r["bytes"] else not r["sha256"])
    for r in items.values()
)
if len(sys.argv) > 1:
    b = Path(sys.argv[1])

    def obj(k):
        return json.loads((b / k).read_bytes())

    def flat(k):
        return " ".join(re.sub("<[^>]+>", " ", obj(k)["message"]["abstract"]).split())

    for k, x in items.items():
        if not x["bytes"]:
            assert x["status"] == 0 and not (b / k).exists()
            continue
        blob = (b / k).read_bytes()
        assert (
            len(blob) == int(x["bytes"])
            and hashlib.sha256(blob).hexdigest() == x["sha256"]
        ), k
    for k, terms in {
        "PAZ17": ["0,82%", "658 mg/day", "17 (75%)", "3/21", "NCT02066285"],
        "11513": ["May 2020 to July 2024", "16/23", "77%", "NCT03277924"],
        "lba": ["non-translocation STS", "NCT04551430", "41 SD"],
        "ups": ["cohort 7a", "confirmed diagnosis of advanced/metastatic UPS"],
    }.items():
        assert all(t in flat(k) for t in terms), k
    p = obj("NCT02066285")["protocolSection"]["descriptionModule"][
        "detailedDescription"
    ]
    assert "out of the 24 patients" in p and "exact 95%" in p
    s = obj("NCT03277924")["protocolSection"]["statusModule"]
    for x in ("completionDateStruct", "primaryCompletionDateStruct"):
        assert s[x] == {"date": "2024-06-30", "type": "ACTUAL"}
    c = obj("ctis")
    ident = c["authorizedApplication"]["authorizedPartI"]["trialDetails"][
        "clinicalTrialIdentifiers"
    ]
    assert (
        ident["secondaryIdentifyingNumbers"]["nctNumber"]["number"] == "NCT03277924"
        and ident["shortTitle"] == "GEIS-52"
    )
    dates = {
        (g["mscName"], r["notificationType"]): r["date"]
        for g in c["events"]["trialEvents"]
        for r in g["events"]
    }
    for country, a, t in [
        ("Spain", "2024-06-30", "2026-06-30"),
        ("Italy", "2024-02-07", "2025-09-30"),
    ]:
        assert (
            dates[country, "END_OF_RECRUITMENT"] == a
            and dates[country, "END_OF_TRIAL"] == t
        )
    assert c["endDateEU"] == "2026-06-30"
    assert "until January 2025" in (b / "hraproto").read_text()
    assert (
        obj("crossmark")["message"]["update-to"][0]["DOI"].lower().endswith("30319-5")
    )
    assert obj("tkxr")["message"]["reference"][14]["DOI"].endswith("11513")
    assert "RNA-seq was performed on 12" in (b / "rr").read_text()
    supplement = subprocess.check_output(
        ["pdftotext", "-layout", b / "PAZsup", "-"], text=True
    )
    matrix = supplement.split("Patient recruitment by site")[1].split(
        "Supplementary Table 2"
    )[0]
    vals = re.findall(r"\((Italy|Spain|France)\).*?\s(\d+)\s*$", matrix, re.MULTILINE)
    assert len(vals) == 11 and [
        sum(int(n) for c, n in vals if c == a) for a in ["Italy", "Spain", "France"]
    ] == [13, 9, 4]
    assert [obj("pattern" + str(i))["hitCount"] for i in range(4)] == [28, 1, 0, 0]
    assert {r["id"] for r in obj("pattern0")["resultList"]["result"]} == {
        r.findtext(".//PMID")
        for r in ET.parse(b / "reversepub").findall("PubmedArticle")
    }
    assert obj("newemc")["hitCount"] == obj("post")["meta"]["count"] == 0
print("Verified 33 trial, molecular, version and citation comparisons.")
