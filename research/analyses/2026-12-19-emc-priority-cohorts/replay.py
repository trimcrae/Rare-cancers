"""Reconcile packet 52 and test feasibility, without estimating individual histories."""

import csv
import hashlib
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations, pairwise
from math import erfc, prod, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / (name + ".csv")).open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def load(name):
    return json.loads((HERE / (name + ".json")).read_text(encoding="utf-8"))


def reconcile():
    claims, decisions, reviews = read("evidence"), read("decisions"), read("challenge")
    assert len(claims) == len({r["id"] for r in claims}) == 82
    assert Counter(r["stream"] for r in claims) == {"primary": 67, "secondary": 15}
    assert len(reviews) == 82 and {r["id"] for r in reviews} == {
        r["id"] for r in claims
    }
    assert all(r["reason"] and r["grade"] == "Not major" for r in reviews)
    impact = read("impact")
    assert len(impact) == 31 and {r["root"] for r in impact} == {
        r["root"]
        for r in claims
        if r["status"] in ("conditional", "conflict_as_printed")
    }
    for i in impact:
        assert i["reader"] != i["challenger"]
        assert i["first_grade"] == i["second_grade"] == i["grade"] == "Not major"
        assert i["second_reason"] == next(
            r["reason"] for r in reviews if r["id"] == i["root"]
        )
    prior = {64: 3, 66: 27, 81: 5}
    records = {r["record"] for r in decisions}
    assert len(records) == len(decisions) == 17
    assert {r["record"] for r in read("versions")} == records
    assert len(read("coverage")) == 6 * len(records)
    for row in decisions:
        k = row["record"]
        rank = int(row["citation_rank"])
        n = sum(x["record"] == k for x in claims)
        assert (
            int(row["new_checks"]) == n and int(row["checks"]) == prior.get(rank, 0) + n
        )
        assert (
            row["access"] == "Access exhausted"
            and row["independent_review"]
            and row["gap"]
            and row["next_step"]
        )
        assert row["status"] == ("Inaccessible" if rank == 91 else "Partial")
        assert (n == 0) == (rank == 91)
        assert row["screen"] == ("HH" if rank in (81, 88, 91) else "PP")
        assert (row["tier"] == "Tier 2") == (rank in (68, 84, 85))
        assert (row["eligibility"] == "Pending") == (rank in (78, 91))
        assert {r["area"] for r in read("coverage") if r["record"] == k} == {
            "text",
            "results",
            "figures",
            "tables",
            "linked sources",
            "supplements",
        }
        services = {
            v["service"]: v["matches"][k]
            for v in load("indexes").values()
            if k in v["matches"]
        }
        if rank in (85, 98):
            assert services == {"OpenAIRE title": True}
        else:
            assert services == {"Crossref": True, "HAL": False, "OpenAIRE": True}
        v = load("semantic")[str(rank)]
        assert v["record"] == k
        if rank in (85, 98):
            assert v["status"] == "429" and not v["object"]
        else:
            assert not v["reported_pdf"]["url"] and v["reported_pdf"]["status"] == (
                None if rank == 66 else "CLOSED"
            )
    assert len({v["url"] for v in load("sources").values()}) == 18
    assert {v["record"] for v in load("sources").values()} == records


def km(*risk):
    assert all(a > b for a, b in pairwise(risk)) and risk[-1] > 0
    return prod(Fraction(r - 1, r) for r in risk)


def arithmetic():
    # 66. Bounds on a subset without a cross-tabulation.
    assert 40 + 14 + 13 == 67
    assert [(max(0, n - 27), min(40, n)) for n in (35, 26)] == [(8, 35), (0, 26)]
    assert 67 - 62 == 5 and 51 + 16 == 67
    # One early small-tumor distant event is necessary under these assumptions.
    assert km(17, 16) < Fraction(895, 1000)
    assert km(11, 10, 9, 8) < Fraction(715, 1000)
    for rounding in (round, int):
        possible = {
            (first, *late)
            for first in range(1, 18)
            if rounding(100 * km(first)) == 90
            for count in (1, 2)
            for late in combinations(range(first - 1, 0, -1), count)
            if rounding(100 * km(first, *late)) == 72
        }
        assert possible == (
            {(10, 5)} if rounding == round else {(10, 5), (11, 5), (11, 10, 9)}
        )
    # Distant, local and censor exits. Check both recorded TAF15 panels by month.
    rows = read("../2026-12-17-emc-local/paioli/risk")
    risk = {
        (r["panel"], int(r["month"])): tuple(
            int(r[f]) for f in ("at_risk", "events", "censored")
        )
        for r in rows
    }
    for blocks in [("DCCD", "DLC", "CD", "D"), ("CDDC", "DLC", "CD", "D")]:
        events = ""
        for t, block in enumerate(blocks, 1):
            events += block
            for panel, fail in [("E-TAF15", "DL"), ("F-TAF15", "D")]:
                n = sum(x in fail for x in events)
                assert risk[panel, 20 * t] == (10 - len(events), n, len(events) - n)
            if t == 3:
                for fail, pct in [("L", 80), ("D", 32), ("DL", 26)]:
                    assert (
                        round(
                            100
                            * km(*(10 - j for j, x in enumerate(events) if x in fail))
                        )
                        == pct
                    )
    assert [risk[p, 140][1] - risk[p, 120][1] for p in ("B", "C", "D", "E-EWS")] == [
        1,
        1,
        0,
        1,
    ]
    assert risk["B", 120][0] == 3 and risk["E-EWS", 120][0] == 2
    # 73. A single illustrative sequence, not individual patient data.
    risk_sets = (*range(26, 19, -1), 14, 13)
    assert 36 - 26 == 10 and round(100 * km(*risk_sets[:7])) == 73
    assert round(100 * km(*risk_sets)) == 63 and not any(
        round(Fraction(100 * n, 26)) == 63 for n in range(27)
    )
    q = [Fraction(2 if r == 26 else 1, r) for r in risk_sets]
    e = sum(q)
    v = sum(p * (1 - p) for p in q)
    assert round(erfc(abs(2 - e) / sqrt(2 * v)), 6) == 0.027074
    # 75/88. Five exact ages with median 54 and max 77 can share at most one of 62,69,73.
    ages = {62, 69, 73}
    assert min(ages) > 54 and max(ages) < 77 and 5 - 3 - 1 == 1
    # 81. Nearest whole percent under a common integer denominator, then a KM alternative.
    options = {
        (a, b, d)
        for d in range(1, 41)
        for a in range(d + 1)
        if round(Fraction(a * 100, d)) == 71
        for b in range(a + 1)
        if round(Fraction(b * 100, d)) == 60
    }
    assert options == {(25, 21, 35)}
    assert [km(*range(35, z, -1)) for z in (25, 21)] == [
        Fraction(25, 35),
        Fraction(21, 35),
    ]


def cache(path):
    def get(pool, digest):
        data = (path / pool / "objects" / digest).read_bytes()
        assert hashlib.sha256(data).hexdigest() == digest
        return data

    for r in read("versions"):
        b = get("", r["sha256"])
        assert len(b) == int(r["bytes"])
        m = next(
            x
            for x in json.loads(b)["resultList"]["result"]
            if "PMID:" + x["id"] == r["record"]
        )
        assert (
            m["source"] == "MED"
            and bool(m.get("abstractText")) == (m["id"] != "1901157")
            and m["hasPDF"] == m["inPMC"] == "N"
        )
    for k in load("indexes"):
        get("alternatives", k)
    for v in load("semantic").values():
        if v["pool"] and v["object"]:
            d = json.loads(get(v["pool"], v["object"]))
            assert (
                d["openAccessPdf"] == v["reported_pdf"]
                and "PMID:" + d["externalIds"]["PubMed"] == v["record"]
            )
    for v in load("sources").values():
        b = get("priority1635", v["sha256"])
        assert v["status"] == "200" and len(b) == v["size"]
        if "lup.lub.lu.se/" in v["url"]:
            assert b"14708728" in b and (b"716100782" in b or b"01913120390239999" in b)
        else:
            s = json.loads(b)["response"]
            assert s["numFound"] == len(s["docs"]) == {67: 2, 68: 4}.get(v["rank"], 0)
            assert all(
                x["identifier"].endswith(("_index", "_contents")) for x in s["docs"]
            )
    ft = load("../2026-12-19-emc-text-access/sources")

    def earlier(i):
        return json.loads(get("top100", ft[f"FT{i:03d}"]["sha256"]))

    for i in (75, 78, 104, 106):
        assert earlier(i)["meta"]["total"] == 0
    assert earlier(88)["_embedded"]["searchResult"]["page"]["totalElements"] == 0
    assert earlier(77)["response"]["numFound"] == 0
    for i in (74, 131, 132):
        assert all(
            x["identifier"].endswith(("_index", "_contents"))
            for x in earlier(i)["response"]["docs"]
        )


if __name__ == "__main__":
    reconcile()
    arithmetic()
    print(
        "17 access reviews, 82 comparisons, 31 binary decisions and aggregate feasibility checks verified."
    )
    if len(sys.argv) > 1:
        cache(Path(sys.argv[1]))
        print("Source pool receipts and selected archive and index results verified.")
