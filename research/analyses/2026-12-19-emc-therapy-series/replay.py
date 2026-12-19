"""Reconcile the clinical comparisons, the access decisions and optional source receipts."""

import csv
import hashlib
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import pairwise
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / (name + ".csv")).open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def load(name):
    return json.loads((HERE / (name + ".json")).read_text(encoding="utf-8"))


def reconcile():
    claims, decisions, reviews = read("evidence"), read("decisions"), read("challenge")
    assert len(claims) == len({r["id"] for r in claims}) == 33
    assert Counter(r["stream"] for r in claims) == {"primary": 31, "secondary": 2}
    assert len(reviews) == len({r["id"] for r in reviews}) == 32
    assert {r["id"] for r in reviews} == {r["id"] for r in claims} - {"ther51-36-05"}
    assert all(r["reason"] and r["grade"] == "Not major" for r in reviews)
    impact = read("impact")
    assert len(impact) == 19 and {r["root"] for r in impact} == {
        r["root"]
        for r in claims
        if r["status"] in ("conflict_as_printed", "conditional")
    }
    for row in impact:
        assert row["reader"] != row["challenger"]
        assert row["first_grade"] == row["second_grade"] == row["grade"] == "Not major"
        assert row["second_reason"] == next(
            r["reason"] for r in reviews if r["id"] == row["root"]
        )
    prior = {23: 8, 31: 4, 36: 1, 45: 0, 46: 13, 47: 6, 50: 4, 56: 0, 57: 0}
    assert len(decisions) == 9 and {int(r["citation_rank"]) for r in decisions} == set(
        prior
    )
    assert len(read("coverage")) == 54
    for row in decisions:
        k = row["record"]
        rank = int(row["citation_rank"])
        n = sum(x["record"] == k for x in claims)
        assert int(row["new_checks"]) == n and int(row["checks"]) == prior[rank] + n
        assert row["status"] == "Partial" and row["access"] == "Access exhausted"
        assert row["screen"] == {46: "PH", 57: "HH"}.get(rank, "PP")
        assert (row["tier"] == "Tier 2") == (rank == 56)
        assert (row["eligibility"] == "Pending") == (rank == 46)
        assert row["gap"] and row["independent_review"] and row["next_step"]
        assert {r["area"] for r in read("coverage") if r["record"] == k} == {
            "text",
            "results",
            "figures",
            "tables",
            "linked sources",
            "supplements",
        }
    records = {r["record"] for r in decisions}
    assert {r["record"] for r in read("versions")} == records
    assert {r["record"] for r in load("semantic").values()} == records
    for v in load("semantic").values():
        assert not v["reported_pdf"]["url"] and v["reported_pdf"]["status"] == "CLOSED"
        if v.get("source"):
            old = load("../" + v["source"].removesuffix(".json"))[v["key"]]
            assert old["sha256"] == v["object"] and old["url"] == v["url"]
    for k in records:
        assert sorted(
            x["service"] for x in load("indexes").values() if k in x["matches"]
        ) == ["Crossref", "HAL", "OpenAIRE"]
    assert len({v["url"] for v in load("sources").values()}) == 7


def bounds(n, a, b):
    return max(0, a + b - n), min(a, b)


def km(*risk):
    """Single events at successive risk sets, with possible censoring between events."""
    assert all(a > b for a, b in pairwise(risk)) and risk[-1] > 0
    return prod(Fraction(r - 1, r) for r in risk)


def arithmetic():
    # Sunitinib and Patel. Counts restrict membership, not response by treatment.
    assert 6 + 2 + 2 == 10 and 4 + 2 == 6 and bounds(10, 6, 6) == (2, 6)
    assert km(10, 9) == Fraction(8, 10) and km(10, 2) == Fraction(45, 100)
    assert min(9, 6) + min(2, 4) == 8 and min(7, 3) + 3 == 6
    # Mayo, endpoint-specific examples, not a reconstructed common history.
    assert bounds(16, 13, 13) == (10, 13) and bounds(9, 6, 6) == (3, 6)
    assert 4 + 6 - (13 - 5) == 2
    for r5, later, pct in [
        ((13, 12, 11, 10, 6, 4), (3, 2), (43, 14)),
        ((16, 14), (11, 5), (87, 63)),
        ((23, 22), (13,), (91, 84)),
        ((19, 18), (16, 15, 14, 13, 12), (89, 62)),
        ((19, 18), (16, 15, 14, 12, 11), (89, 61)),
    ]:
        assert (round(100 * km(*r5)), round(100 * km(*r5, *later))) == pct
    # Ogura. With fixed entry, censoring before any event only lowers this maximum.
    assert km(*range(20, 12, -1)) == Fraction(3, 5)
    assert bounds(23, 20, 22) == (19, 20) and 109 * 23 == 2507
    assert [round(100 * (1 - 0.025 ** (1 / n)), 1) for n in (4, 3)] == [60.2, 70.8]
    # Dardick, then Tateishi Table 1 in the order EWS, TAF2N, TFG, NOS.
    assert 12 - 6 == 6 and bounds(12, 2, 4) == (0, 2)
    invasion = [(9, 2, 3, 1), (3, 2, 0, 1), (1, 0, 1, 0), (6, 1, 1, 2)]
    assert [sum(col) for col in zip(*invasion)] == [19, 5, 5, 4]
    intervals = [(max(x), min(n, sum(x))) for n, *x in invasion]
    assert intervals == [(3, 6), (2, 3), (1, 1), (2, 4)]
    assert tuple(map(sum, zip(*intervals))) == (8, 14)
    assert sum(min(x) for n, *x in invasion) == 2
    assert bounds(9, 8, 5) == (4, 5) and bounds(6, 4, 1) == (0, 1)
    assert (round(15.6), round(19.4), round(19.4 - 15.6)) == (16, 19, 4)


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
            and m["abstractText"]
            and m["hasPDF"] == m["inPMC"] == "N"
        )
    for k in load("indexes"):
        get("alternatives", k)
    for v in load("semantic").values():
        if v["pool"]:
            d = json.loads(get(v["pool"], v["object"]))
            assert (
                d["openAccessPdf"] == v["reported_pdf"]
                and "PMID:" + d["externalIds"]["PubMed"] == v["record"]
            )
    new = load("sources")
    fresh = {k: get("priority1559", v["sha256"]) for k, v in new.items() if v["sha256"]}
    for k, doi in [
        ("I1", "BF00666219"),
        ("I2", "s00256-005-0021-0"),
        ("I3", "s00701-002-0949-y"),
    ]:
        assert doi.casefold().encode() in fresh[k].lower()
    assert b"January 1982" in fresh["I1"]
    assert (
        json.loads(fresh["I4"])["_embedded"]["searchResult"]["page"]["totalElements"]
        == 0
    )
    assert b"Request Rejected" in fresh["I5"] and new["I6"]["status"] == "404"
    assert [x["identifier"] for x in json.loads(fresh["I7"])["response"]["docs"]] == [
        "sim_american-journal-of-clinical-pathology_1978_69_index"
    ]
    ft = load("../2026-12-19-emc-text-access/sources")

    def earlier(i):
        return json.loads(get("top100", ft[f"FT{i:03d}"]["sha256"]))

    assert all(earlier(i)["meta"]["total"] == 0 for i in (52, 64, 69, 100, 103))
    assert earlier(102)["_embedded"]["searchResult"]["page"]["totalElements"] == 0
    for i in (127, 129):
        docs = earlier(i)["response"]["docs"]
        assert len(docs) == 1 and docs[0]["identifier"].endswith("_index")
    assert len(earlier(130)["response"]["docs"]) == 7


if __name__ == "__main__":
    reconcile()
    arithmetic()
    print(
        "Nine partial reviews, 33 checks, 32 independent comparisons and 19 impact decisions verified."
    )
    if len(sys.argv) > 1:
        cache(Path(sys.argv[1]))
        print(
            "Verified MED identifiers, source digests, archive, repository and issue receipts."
        )
