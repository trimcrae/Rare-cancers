"""Reproduce packet 72 checks on the public record. Optional argument is the local cache parent."""
import csv
import json
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def check():
    ds = {r["record"]: r for r in rows("decisions")}
    assert len(ds) == len(rows("decisions")) == 20
    assert Counter((d["tier"], d["decision"]) for d in ds.values()) == {
        ("Tier 1", "Open"): 9, ("Tier 1", "Access exhausted"): 1, ("Tier 2", "Access exhausted"): 10}
    votes = {v["record"]: v["first"] + v["second"] for v in rows("screen_links")}
    assert len(votes) == 20 and votes["PMID:3422040"] == "PU"
    assert all(d["gap"] and d["reopen"] and d["reader"] != d["challenger"]
               and d["votes"] == votes[k] and d["status"] in ("Inaccessible", "Partial")
               for k, d in ds.items())
    assert {k for k, d in ds.items() if d["eligibility"] == "Pending" and d["tier"] == "Tier 2"} == {
        "PMID:8570200", "PMID:3967207"}
    assert {x["record"] for x in rows("reports")} == {
        k for k in ds if ds[k]["decision"] == "Access exhausted"}
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in ds for area in areas)
    ev = {r["id"]: r for r in rows("evidence")}
    assert len(ev) == len(rows("evidence")) == 45
    assert Counter(r["record"] for r in ev.values()) == Counter({
        k: int(d["new_checks"]) for k, d in ds.items() if int(d["new_checks"])})
    assert Counter(r["id"] for r in rows("challenge")) == Counter(ev.keys())
    assert all(r["grade"] == "Not major" and r["reader"] == ds[r["record"]]["challenger"]
               for r in rows("challenge"))
    assert sum(x["routed"] == "Yes" for x in rows("challenge")) == 24
    assert len(rows("judgments")) == 6
    assert {x["root"] for x in rows("judgments") if x["grade"] == "Not major"} == {
        k for k, v in ev.items() if v["status"] == "conditional"}
    run, = rows("run")
    assert int(run["priority_before"]) - int(run["priority_after"]) == int(run["access_exhausted"]) == 11
    assert (run["net_full"], run["available_only"], run["new_major"]) == ("0", "0", "0")
    assert int(run["routed"]) == 24 + len(rows("reports"))
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({v["url"] for v in sources.values()}) == 92
    assert len(sources) + sum("repeated" in s for s in sources.values()) == int(run["new_requests"]) == 101
    assert sum(bool(x["sha256"]) for x in sources.values()) == 87
    assert len({x["sha256"] for x in sources.values() if x["sha256"]}) == 70
    assert set(ds) == {v["record"] for v in sources.values()}
    # Keep illustrative subsets and alternative comparator counts out of observed results.
    assert sum((52, 24, 14, 2, 1)) == 93 and round(4 / 24 * 100) == 17
    assert 3 / 4 == 15 / 20 and 14 / 20 < 3 / 4 < 16 / 20
    assert 13 + 3 == 16 and 15 + 3 == 18 and 12 + 2 == 14 and 1 + 8 + 1 == 10
    assert 2 + 3 == 5 and 3 + 4 == 7
    rates = {round(100 * n / 15): n for n in range(16)}
    assert rates[87] == 13 and rates[40] == 6 and not {25, 50}.intersection(rates)
    assert 6 / 12 == .5 and 3 / 12 == .25
    assert round(3200 / 12) == 267 and 140 / 2.5 == 56
    return sources


def verify_cache(scratch, sources):
    def verify(p, s):
        b = p.read_bytes()
        assert len(b) == int(s.get("bytes", s.get("size")))
        assert sha256(b).hexdigest() == s["sha256"]
        return b

    prior = {s["sha256"]: verify(scratch / s["file"], s) for s in rows("versions")}
    assert len(prior) == len(rows("versions")) == 236
    objects = scratch / "emc-source-pool/priority1635/objects"
    data = {s["sha256"]: verify(objects / s["sha256"], s) for s in sources.values() if s["sha256"]}
    assert all(data[s["sha256"]].startswith(b"\xff\xd8") for s in sources.values() if "repeated" in s)
    recs = json.loads((HERE / "records.json").read_text())
    assert len({r["pmid"] for r in recs}) == 10
    for r in recs:
        items = json.loads(prior[r["sha256"]])["resultList"]["result"]
        hit, = (v for v in items if v["pmid"] == r["pmid"])
        assert r["title"] == hit["title"] and r["identifier"] == "PMID " + hit["pmid"]
        assert r["year"] == hit["pubYear"] and r["doi"] == hit.get("doi", "")
    matches, = [json.loads(b) for h, b in prior.items() if h.startswith("c103c6c8")]
    work, = [w for w in matches["results"] if w["id"].endswith("W7162771947")]
    idx = work["abstract_inverted_index"]
    assert all(n in idx[t] for n, t in enumerate(("23", "October", "2019"), 378))


if __name__ == "__main__":
    receipts = check()
    if len(sys.argv) > 1:
        verify_cache(Path(sys.argv[1]), receipts)
    print("Packet 72 verified. 20 records, 45 checks, 11 access closures, 9 open, no full audits.")
