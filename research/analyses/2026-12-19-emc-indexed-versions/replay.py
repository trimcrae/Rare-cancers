"""Reproduce packet 76 checks on the public record. Optional argument is the local cache parent."""
import csv
import json
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path
from math import erfc, sqrt

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def p_value(first,second):
    blue, yellow = 12, 6
    score = variance = 0
    for token in first+['B']+second+['a','A','B','b','B','A','B','B']:
        n = blue+yellow
        d = len(token) if token.isupper() else 0
        if d and n>1:
            score += token.count('A')-d*blue/n
            variance += blue*yellow*d*(n-d)/(n*n*(n-1))
        blue -= token.upper().count('A')
        yellow -= token.upper().count('B')
    assert blue==yellow==0
    return erfc(abs(score)/sqrt(2*variance))


def check():
    ds = {r["record"]: r for r in rows("decisions")}
    assert len(ds) == len(rows("decisions")) == 15
    assert Counter((d["tier"], d["decision"]) for d in ds.values()) == {
        ("Tier 2", "Open"): 1, ("Tier 2", "Access exhausted"): 13,
        ("Tier 1", "Complete with limitations"): 1}
    votes = {v["record"]: v["first"] + v["second"] for v in rows("screen_links")}
    assert len(votes) == 15 and votes["10.1016/j.labinv.2024.102311"] == "PP"
    assert all(d["gap"] and d["reopen"] and d["reader"] != d["challenger"]
               and d["votes"] == votes[k] and d["status"] in ("Inaccessible", "Partial", "Fully audited")
               for k, d in ds.items())
    assert {k for k, d in ds.items() if d["eligibility"] == "Pending"} == {"IAP:1998:Meis-Kindblom-cellular"}
    assert {x["record"] for x in rows("reports")} == {
        k for k in ds if ds[k]["decision"] != "Open"}
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in ds for area in areas)
    ev = {r["id"]: r for r in rows("evidence")}
    assert len(ev) == len(rows("evidence")) == 53
    assert Counter(r["record"] for r in ev.values()) == Counter({
        k: int(d["new_checks"]) for k, d in ds.items() if int(d["new_checks"])})
    assert Counter(r["id"] for r in rows("challenge")) == Counter(ev.keys())
    assert all(r["grade"] == "Not major" and r["reader"] == ds[r["record"]]["challenger"]
               for r in rows("challenge"))
    assert sum(x["routed"] == "Yes" for x in rows("challenge")) == 28
    assert len(rows("judgments")) == 10
    run, = rows("run")
    assert int(run["priority_before"]) - int(run["priority_after"]) == 14
    assert (run["net_full"], run["available_only"], run["access_exhausted"]) == ("1", "0", "13")
    assert int(run["routed"]) == 28 + len(rows("reports"))
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({v["url"] for v in sources.values()}) == 124
    assert sum(bool(x["sha256"]) for x in sources.values()) == 111
    assert len({x["sha256"] for x in sources.values() if x["sha256"]}) == 100
    assert set(ds) == {v["record"] for v in sources.values()}
    text, = rows("texts")
    assert ds[text["record"]]["status"] == "Fully audited"
    assert text["sha256"] == sources["S120"]["sha256"]
    assert 14 + 2 + 1 + 1 == 18 and round(100*12/18) == 67 and round(100*15/18) == 83
    # Integer counts rounded to one decimal, strict upper half-bin.
    assert not any(67*n <= 20*m < 69*n for n in range(1, 5) for m in range(40))
    assert 17/5 == 3.4 and 18/15 == 1.2 and 35/14 == 2.5
    assert 11/4 == 2.75 and round(19/14, 2) == 1.36 and round(30/18, 2) == 1.67
    assert 22 - (10 + 4 + 1) - 5 == 2
    # The plot cannot distinguish same-time events from adjacent events.
    ps = [p_value(a, b) for a in (["A", "A"], ["AA"])
          for b in (["A"]*7, ["A", "A", "AA", "A", "A", "A"])]
    assert (round(min(ps), 5), round(max(ps), 5)) == (.02243, .02255)
    assert any(round(p, 3) == .022 for p in ps)
    return sources


def verify_cache(scratch, sources):
    def verify(p, s):
        b = p.read_bytes()
        assert len(b) == int(s.get("bytes", s.get("size")))
        assert sha256(b).hexdigest() == s["sha256"]
        return b

    prior = {s["sha256"]: verify(scratch / s["file"], s) for s in rows("versions")}
    assert len(prior) == len(rows("versions")) == 43
    objects = scratch / "emc-source-pool/priority1635/objects"
    data = {s["sha256"]: verify(objects / s["sha256"], s) for s in sources.values() if s["sha256"]}
    html = data[sources["S120"]["sha256"]]
    assert b"20 EMC samples from 18 patients" in html and b"fx1.jpg" in html
    assert data[sources["S123"]["sha256"]].startswith(bytes.fromhex("ffd8"))
    jp = {r["item"]: prior[r["sha256"]] for r in rows("versions")}
    assert "別の1例" in jp["searchCi"].decode()
    assert "有料閲覧" in jp["ci_doi46"].decode()


if __name__ == "__main__":
    receipts = check()
    if len(sys.argv) > 1:
        verify_cache(Path(sys.argv[1]), receipts)
    print("Packet 76 verified. 53 checks, one limited full audit and 13 access closures.")
