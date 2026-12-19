"""Recheck the Japanese clinical series. Pass the scratch root for source checks."""

from collections import Counter
import csv
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from math import prod
from pathlib import Path
import sys
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def arithmetic():
    # Nakamura et al., p513 Table 1, rows 1–11 in print order.
    status = "CDF NED DOD CDF CDF DOD CDF AWD DOD DOOC AWD".split()
    month = [28, 126, 79, 82, 80, 7, 60, 64, 7, 10, 12]
    assert sum(month) == 555 and (sum(month) - month[9]) / 10 == 54.5
    summary = dict(CDF=4, NED=3, AWD=2, DOD=3, DOOC=1)
    assert Counter(status) == {**summary, "NED": 1}
    assert sum(summary.values()) == 13
    assert summary["NED"] + summary["CDF"] == 7
    assert sum(x in {"CDF", "NED"} for x in status) == 5
    assert {i for i, x in enumerate(status, 1) if x == "NED"} == {2}
    local = {2, 3, 9}
    distant = {2, 3, 6, 8, 11}
    assert len(local | distant) == 6 and local & distant == {2, 3}

    def km(risks):
        return prod(Fraction(n - 1, n) for n in risks)

    # Tied deaths give the same product as consecutive failures at the tie.
    # Every ordinary single-entry risk sequence is a subset in decreasing order.
    possible = {km(s) for d in range(12) for s in combinations(range(11, 0, -1), d)}
    assert not any(8205 <= p * 10000 <= 8215 for p in possible)
    assert max(p for p in possible if 1000 * p < 821) == Fraction(9, 11)
    assert min(p for p in possible if 1000 * p > 821) == Fraction(5, 6)
    for causes, numerator in [({"DOD", "DOOC"}, 8), ({"DOD"}, 9)]:
        survival = Fraction(1)
        for t in sorted({x for x in month if x <= 60}):
            deaths = sum(m == t and s in causes for m, s in zip(month, status))
            risk = sum(m >= t for m in month)
            survival *= Fraction(risk - deaths, risk)
        assert survival == Fraction(numerator, 11)

    # Existence only. The illustrative event months below are NOT observations.
    def witness(events, exclude=()):
        exits = {i: t for i, t in enumerate(month, 1) if i not in exclude}
        assert all(0 < t <= min(exits[i], 60) for i, t in events.items())
        exits.update(events)
        return [sum(m >= t for m in exits.values()) for t in sorted(events.values())]

    hypothetical = {9: 5, 2: 35, 3: 42}
    lc = witness(hypothetical)
    dfs = witness({**hypothetical, 6: 6, 11: 11}, exclude={8})
    assert lc == [11, 6, 5] and dfs == [10, 9, 7, 5, 4]
    assert (round(km(lc) * 100), round(km(dfs) * 100)) == (61, 41)


def checks():
    reports = {d["record"]: d for d in rows("decisions")}
    assert len(reports) == len(rows("decisions")) == 10
    assert all(d["decision"] == "Access exhausted" and d["tier"] == "Tier 1"
               and d["gap"] and d["reopen"] and d["reader"] != d["challenger"]
               for d in reports.values())
    assert sum(int(d["prior_checks"]) for d in reports.values()) == 22
    evidence = {r["id"]: r for r in rows("evidence")}
    assert len(evidence) == len(rows("evidence")) == 16
    assert Counter(r["record"] for r in evidence.values()) == {
        k: int(d["new_checks"]) for k, d in reports.items()
    }
    assert Counter(r["id"] for r in rows("challenge")) == Counter(evidence.keys())
    for check in rows("challenge"):
        assert check["record"] == evidence[check["id"]]["record"]
        assert check["reader"] == reports[check["record"]]["challenger"]
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in reports for area in areas
    )
    concerns = {x["root"] for x in evidence.values()
                if x["status"] in {"conditional", "conflict_as_printed"}}
    assert concerns == {"forearm-ned", "forearm-km"}
    assert {x["finding"] for x in rows("corrections")} == concerns
    assert {x["root"] for x in rows("impact")} == concerns
    for x in rows("impact"):
        assert x["reader"] != x["challenger"]
        assert x["grade"] == x["first_grade"] == x["second_grade"]
        assert (x["grade"] == "Major") == (x["root"] == "forearm-ned")
        if x["grade"] == "Major":
            assert x["support"] == "jp64-1070-01"
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == 68 and sum(bool(x["sha256"]) for x in sources.values()) == 60
    assert {x["record"] for x in sources.values()} == reports.keys()
    assert len({unquote(x["url"]).lower().rstrip("/") for x in sources.values()}) == len(sources)
    return sources


def versions(scratch, sources):
    prior = {}
    for v in rows("versions"):
        data = (scratch / v["file"]).read_bytes()
        assert sha256(data).hexdigest() == v["sha256"] and len(data) == int(v["bytes"])
        prior[v["item"]] = data
    assert prior["k2011first"].startswith(b"\x89PNG")
    objects = scratch / "emc-source-pool" / "priority1635" / "objects"
    bodies = {}
    for key, item in sources.items():
        if item["sha256"]:
            b = (objects / item["sha256"]).read_bytes()
            assert sha256(b).hexdigest() == item["sha256"] and len(b) == item["size"]
            bodies[key] = b
    for body in (prior["pdf8"], bodies["S051"]):
        for token in ("11例", "continuous disease freeが4例", "no evidence of diseaseが3例",
                      "alive with diseaseが2例", "died of diseaseが3例", "died of other causeが1例",
                      "82.1%", "61%", "41%"):
            assert token.encode() in body
    kamei = json.loads(bodies["S013"])["items"]
    authors = [set(x["dc:creator"]) for x in kamei]
    assert sorted(map(len, authors)) == [6, 8] and len(set.intersection(*authors)) == 6
    assert "2013.04" in bodies["S065"].decode() and "2013.09" in bodies["S063"].decode()
    assert "10982652" in prior["Takeda"].decode()


if __name__ == "__main__":
    arithmetic()
    source_rows = checks()
    if len(sys.argv) > 1:
        versions(Path(sys.argv[1]), source_rows)
    print("10 Tier 1 access decisions, 16 checks, 1 Major reclassification, 0 new full audits")
