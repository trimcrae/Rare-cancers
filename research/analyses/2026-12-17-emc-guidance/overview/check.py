import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as E

here = Path(__file__).resolve().parent


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def pmdata(f):
    for a in E.parse(f).findall("PubmedArticle"):
        z = {
            r.get("IdType"): norm(r)
            for r in a.findall("./PubmedData/ArticleIdList/ArticleId")
        }
        assert z["pubmed"] == a.findtext("./MedlineCitation/PMID")
        yield {
            "pmid": z["pubmed"],
            "pmcid": z.get("pmc", ""),
            "doi": z.get("doi", "").lower(),
            "title": norm(a.find(".//ArticleTitle")),
            "year": norm(a.find(".//PubDate/Year"))
            or norm(a.find(".//PubDate/MedlineDate"))[:4],
        }


def verify(raw):
    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    return book


from collections import Counter


def build(p):
    return E.parse(p)


import re
import subprocess
from math import comb, isclose

from scipy.stats import binomtest


def stage(p, n, m, cut):
    def mass(n, x):
        return comb(n, x) * p**x * (1 - p) ** (n - x)

    return sum(
        mass(n, i) * mass(m, j)
        for i in range(1, n + 1)
        for j in range(m + 1)
        if i + j >= cut
    )


assert isclose(stage(0.3, 10, 10, 4), 0.88301556554)
assert round(stage(0.3, 20, 0, 4), 5) == 0.89291
assert round(stage(0.3, 10, 10, 4) / (1 - 0.7**10), 4) == 0.9087
assert round(stage(0.05, 10, 10, 4), 5) == 0.01529
assert round(0.95**10, 4) == 0.5987
assert (
    round(stage(0.30, 10, 10, 3), 4) == 0.9471
    and round(stage(0.05, 10, 10, 3), 4) == 0.0686
)
assert [
    round(100 * r) for r in [stage(0.3, 20, 15, 8), stage(0.1, 20, 15, 8), 0.9**20]
] == [87, 2, 12]
assert [round(100 * r, 1) for r in binomtest(4, 163).proportion_ci()] == [0.7, 6.2]
assert round(100 * binomtest(0, 11).proportion_ci().high, 1) == 28.5
assert not any(round(100 * i / n) == 32 for n in range(1, 13) for i in range(n + 1))
assert round(100 * 7 / 22) == 32
assert not any(round(100 * i / 11, 2) == 62.34 for i in range(12))
from fractions import Fraction

# At each risk-set size either censor or apply the one-event product-limit factor.
paths = [Fraction(1)]
for n in range(11, 0, -1):
    paths += [s * Fraction(n - 1, n) for s in paths]
assert {s for s in paths if round(100 * s, 2) == Fraction(6234, 100)} == {
    Fraction(48, 77)
}
assert (
    186 - 12 - 8 - 1 - 1 - 1 == 163
    and 35 + 61 + 35 + 21 == 152
    and 38 + 65 + 35 + 21 == 159
)
assert round(100 * 64 / 163, 1) == 39.3 and round(100 * 23 / 67, 1) == 34.3
assert [
    round(100 * t / u, 1)
    for t, u in [(9682, 17329), (90.8, 216.8), (17.8, 56.2), (2.5, 8.5)]
] == [55.9, 41.9, 31.7, 29.4]
assert 17 + 22 + 37 + 17 + 18 == 111
# Example of compatibility of rounding under a two-sided normal approximation
import math
from statistics import NormalDist

se = 0.014 / NormalDist().inv_cdf(0.99)
assert [round(math.exp(-0.014 + t * se), 2) for t in (-1.96, 0, 1.96)] == [
    0.97,
    0.99,
    1.0,
]
events = read("events.csv")
assert Counter(x["category"] for x in events) == {
    "seriousEvents": 47,
    "otherEvents": 193,
}
assert all(int(x["at_risk"]) == 11 and 0 <= int(x["affected"]) <= 11 for x in events)
assert sum(int(x["affected"]) > 0 for x in events) == 52
assert all(x["affected"] == "0" for x in events if x["category"] == "seriousEvents")
out = read("endpoints.csv")
assert [v["n"] for v in out] == [
    "11",
    "",
    "",
    "",
    "11",
    "11",
    "0",
    "11",
    "0",
    "11",
    "11",
    "0",
    "0",
]
assert [json.loads(o["data"])[0]["value"] for o in out if o["n"] == "11"] == [
    "0",
    "62.34",
    "100",
    "18.00",
    "NA",
    "18.00",
]
forward = read("forward.csv")
assert Counter(x["seed"] for x in forward) == {"32967265": 36, "24797726": 129}
assert len(read("checks.csv")) == 53 and len(read("references.csv")) == 112
assert len(read("trials.csv")) == 10
assert len({x["id"] for x in read("checks.csv")}) == 53
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)

    def js(key):
        return json.loads((raw / key).read_bytes())

    def xml(key):
        return E.parse(raw / key)

    for k in ("updates", "rupdates"):
        assert js(k)["message"]["total-results"] == 0
    for code, place in zip(
        ["NR4A3", "TFG", "FUS", "TCF12", "TAF15", "HSPA8", "EWSR1"],
        ["9q31.1", "3q12.2", "16p11.2", "15q21.3", "17q12", "11q24.1", "22q12.2"],
        strict=True,
    ):
        assert xml("gn" + code).find('.//str[@name="location"]').text == place
    for t in read("trials.csv"):
        s = js(t["nct"])
        part = s["protocolSection"]
        assert part["statusModule"]["overallStatus"] == t["state"]
        assert " ".join(part["designModule"]["phases"]) == t["phase"]
        assert (
            part["eligibilityModule"]["minimumAge"] == t["minimum"]
            and part["eligibilityModule"].get("maximumAge", "") == t["maximum"]
        )
        assert int(t["chondrosarcoma_hits_in_results"]) == len(
            re.findall("chondrosarcoma", str(s.get("resultsSection")), re.IGNORECASE)
        )
    j = js("NCT00642941")["resultsSection"]
    flow = j["participantFlowModule"]["periods"][0]
    assert [int(r["numSubjects"]) for r in flow["milestones"][0]["achievements"]] == [
        70,
        54,
        7,
        40,
        25,
        41,
        23,
        14,
        11,
        9,
        12,
        11,
    ]
    assert {
        v["type"]: int(r["numSubjects"])
        for v in flow["dropWithdraws"]
        for r in v["reasons"]
        if r["groupId"] == "FG008" and int(r["numSubjects"])
    } == {"Disease progression": 10, "Withdrawal by Subject": 1}

    def cells(t, m):
        return [
            w
            for c in t.get("classes", [])
            for k in c["categories"]
            for w in k["measurements"]
            if w["groupId"] == m
        ]

    assert [
        z["value"]
        for t in j["baselineCharacteristicsModule"]["measures"]
        for z in cells(t, "BG008")
    ] == ["60.9", "3", "8"]
    for t, r in zip(j["outcomeMeasuresModule"]["outcomeMeasures"], out, strict=True):
        v = [q["id"] for q in t["groups"] if "7c" in q["title"].lower()]
        m = r["emc_group"]
        assert v == ([m] if m else []) and t["title"] == r["title"]
        assert [
            w["value"]
            for d in t.get("denoms", [])
            for w in d["counts"]
            if w["groupId"] == m
        ] == r["n"].split()
        assert cells(t, m) == json.loads(r["data"])
    ae = j["adverseEventsModule"]
    assert [
        {
            "category": s,
            "term": h["term"],
            "organ": h["organSystem"],
            "affected": str(q["numAffected"]),
            "at_risk": str(q["numAtRisk"]),
        }
        for s in ("seriousEvents", "otherEvents")
        for h in ae[s]
        for q in h["stats"]
        if q["groupId"] == "EG008"
    ] == events
    jf = xml("PMC7009782")
    rev = xml("PMC7563993")
    for z, n, t, f in ((jf, 43, 5, 6), (rev, 69, 1, 3)):
        assert (
            len(z.findall(".//ref")) == n
            and len(z.findall(".//table-wrap")) == t
            and len(z.findall(".//fig")) == f
        )
        assert not z.findall(".//supplementary-material")

    def rows(i):
        return [
            [norm(t) for t in r]
            for r in jf.find(f'.//table-wrap[@id="T{i}"]').iter("tr")
        ]

    matrix = [[int(t.split()[0]) for t in r[1:]] for r in rows(2)[2:]]
    assert [sum(x) for x in zip(*matrix)] == [38, 23, 36, 66, 163]
    assert [sum(x[:4]) for x in matrix] == [4, 42, 109, 8] == [x[-1] for x in matrix]
    assert all(
        int(x[1]) + int(x[2]) == int(x[3])
        for x in rows(4)
        if len(x) == 4 and x[1].isdigit()
    )
    assert rows(5)[2][2:4] == ["15", "11"]
    pdf = subprocess.check_output(
        ["pdftotext", "-layout", str(raw / "leiden"), "-"]
    ).decode()
    for x in [
        "94.5%",
        "11.2 months",
        "64 (38.3)",
        "grade e",
        "AMG 497",
        "median overall survival in our patients was 13",
    ]:
        assert x in pdf
    assert re.search("Pappo 2011.*Ewing +15 +11", pdf)
    assert "23 (18%)" in norm(rev.find(".//body")) and "NR3A4" in norm(
        rev.find(".//ref-list")
    )
    from lxml import html

    def visible(k):
        return norm(html.fromstring((raw / k).read_bytes()))

    assert "115 eligible patients" in visible("altPMC3236654")
    assert "One partial response (RECIST) was observed in the phase 1" in visible(
        "altPMC3236653"
    )
    assert "23 (34%)" in visible("payer") and "Yes (23 pts)" in visible("payer2")
    for t in forward:
        if t["xml"] == "yes":
            z = xml(t["pmcid"])
            ids = set(t["reference"].split())
            ix = [
                str(i)
                for i, p in enumerate(z.findall(".//body//p"), 1)
                if any(
                    ids.intersection(x.get("rid", "").split()) for x in p.iter("xref")
                )
            ]
            assert ix == t["paragraphs"].split()
    assert "TGF" in norm(xml("PMC9131214").findall(".//body//p")[27])
    assert "ESCS" in norm(xml("PMC7944271").find(".//body"))
    supp = raw.parents[1] / "immunoreview/raw/jitc-2020-001458supp001.pdf"
    s = subprocess.check_output(
        ["pdftotext", "-layout", "-f", "9", "-l", "9", str(supp), "-"]
    ).decode()
    assert re.search(
        r"Extra skeletal myxoid\s+7 +m +54 +Lung, soft tissue +Anthracycline +25.8 +Pembrolizumab +3 +PD",
        s,
    )
print(
    "R1507, 240 event terms, 13 endpoints, 10 trial entries, 165 citation links and 53 comparisons checked"
)
