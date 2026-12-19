"""Reproduce packet 73 checks on the public record. Optional argument is the local cache parent."""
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
    assert len(ds) == len(rows("decisions")) == 19
    assert Counter((d["tier"], d["decision"]) for d in ds.values()) == {
        ("Tier 2", "Open"): 1, ("Tier 1", "Access exhausted"): 1, ("Tier 2", "Access exhausted"): 17}
    votes = {v["record"]: v["first"] + v["second"] for v in rows("screen_links")}
    assert len(votes) == 19 and votes["PMID:3193302"] == "PP"
    assert all(d["gap"] and d["reopen"] and d["reader"] != d["challenger"]
               and d["votes"] == votes[k] and d["status"] in ("Inaccessible", "Partial")
               for k, d in ds.items())
    assert {k for k, d in ds.items() if d["eligibility"] == "Pending" and d["tier"] == "Tier 2"} == {
        "PMID:7539287"}
    assert {x["record"] for x in rows("reports")} == {
        k for k in ds if ds[k]["decision"] == "Access exhausted"}
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in ds for area in areas)
    ev = {r["id"]: r for r in rows("evidence")}
    assert len(ev) == len(rows("evidence")) == 71
    assert Counter(r["record"] for r in ev.values()) == Counter({
        k: int(d["new_checks"]) for k, d in ds.items() if int(d["new_checks"])})
    assert Counter(r["id"] for r in rows("challenge")) == Counter(ev.keys())
    assert all(r["grade"] == ("Major" if r["id"] == "series73-1917-04" else "Not major")
               and r["reader"] == ds[r["record"]]["challenger"]
               for r in rows("challenge"))
    assert sum(x["routed"] == "Yes" for x in rows("challenge")) == 36
    assert len(rows("judgments")) == 15
    assert {x["root"] for x in rows("judgments")} == {
        k for k, v in ev.items() if v["status"] in ("conditional", "conflict_as_printed")}
    run, = rows("run")
    assert int(run["priority_before"]) - int(run["priority_after"]) == int(run["access_exhausted"]) == 18
    assert (run["net_full"], run["available_only"], run["new_major"]) == ("0", "0", "1")
    assert int(run["routed"]) == 36 + len(rows("reports"))
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({v["url"] for v in sources.values()}) == 175
    assert len(sources) + sum("repeated" in s for s in sources.values()) == int(run["new_requests"]) == 180
    assert sum(bool(x["sha256"]) for x in sources.values()) == 162
    assert len({x["sha256"] for x in sources.values() if x["sha256"]}) == 145
    assert set(ds) == {v["record"] for v in sources.values()}
    major, = [r for r in rows("judgments") if r["grade"] == "Major"]
    assert major["root"] == "series73-1917-04"
    assert major["grade"] == major["first_grade"] == major["second_grade"]
    assert ds["PMID:3193302"]["tier"] == "Tier 1"
    assert ds["PMID:28383167"]["decision"] == "Open"
    assert ds["10.1097/00022744-199706000-00001"]["status"] == "Inaccessible"
    assert [round(100*n/18) for n in (16, 13, 5, 3)] == [89, 72, 28, 17]
    # Inclusion-exclusion, conditional on both probes in a common set of 18.
    both = 13 + 11 - 15
    assert (both, 13-both, 11-both, 18-15) == (9, 4, 2, 3)
    assert round(100*(15-13)/18, 1) == 11.1
    assert 1 + 18 - 2 - 14 == 3
    assert 10 + 26 == 36 and 16 + 7 + 1 + 2 == 26
    return sources


def verify_cache(scratch, sources):
    def verify(p, s):
        b = p.read_bytes()
        assert len(b) == int(s.get("bytes", s.get("size")))
        assert sha256(b).hexdigest() == s["sha256"]
        return b

    prior = {s["sha256"]: verify(scratch / s["file"], s) for s in rows("versions")}
    assert len(prior) == len(rows("versions")) == 123
    objects = scratch / "emc-source-pool/priority1635/objects"
    data = {s["sha256"]: verify(objects / s["sha256"], s) for s in sources.values() if s["sha256"]}
    assert all(data[s["sha256"]].startswith(b"\xff\xd8") for s in sources.values() if "repeated" in s)
    recs = json.loads((HERE / "records.json").read_text())
    assert len({r["pmid"] for r in recs}) == 17
    for r in recs:
        items = json.loads(prior[r["sha256"]])["resultList"]["result"]
        hit, = (v for v in items if v["pmid"] == r["pmid"])
        assert r["title"] == hit["title"] and r["identifier"] == "PMID " + hit["pmid"]
        assert r["year"] == hit["pubYear"] and r["doi"] == hit.get("doi", "")
    by_item = {r["item"]: prior[r["sha256"]] for r in rows("versions")}
    assert b"only positive for vimentin" in prior[next(h for h in prior if h.startswith("cc871b50"))]
    assert by_item["10955458pdf0"].startswith(b"%PDF")
    assert b"Distinct immunoreactivity for chromogranin" in by_item["PMC1868116h"]
    assert b"Strong S100 protein expression" in by_item["PMC4015728"]
    assert json.loads(data[sources["S085"]["sha256"]])[0]["accession"] == "AJ243810"


if __name__ == "__main__":
    receipts = check()
    if len(sys.argv) > 1:
        verify_cache(Path(sys.argv[1]), receipts)
    print("Packet 73 verified. 19 records, 71 checks, one Major, 18 access closures, no new full audits.")
