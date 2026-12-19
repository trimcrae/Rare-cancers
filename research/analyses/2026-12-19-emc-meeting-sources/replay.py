"""Reproduce packet 75 checks on the public record. Optional argument is the local cache parent."""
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
    assert len(ds) == len(rows("decisions")) == 10
    assert Counter((d["tier"], d["decision"]) for d in ds.values()) == {
        ("Tier 2", "Open"): 3, ("Tier 2", "Access exhausted"): 4,
        ("Tier 2", "Complete with limitations"): 2, ("Tier 2", "Audited to available evidence"): 1}
    votes = {v["record"]: v["first"] + v["second"] for v in rows("screen_links")}
    assert len(votes) == 10 and votes["10.1093/annonc/mdz283.054"] == "PU"
    assert all(d["gap"] and d["reopen"] and d["reader"] != d["challenger"]
               and d["votes"] == votes[k] and d["status"] in ("Inaccessible", "Partial", "Fully audited")
               for k, d in ds.items())
    assert all(d["eligibility"] == "Eligible" for d in ds.values())
    assert {x["record"] for x in rows("reports")} == {
        k for k in ds if ds[k]["decision"] != "Open"}
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in ds for area in areas)
    ev = {r["id"]: r for r in rows("evidence")}
    assert len(ev) == len(rows("evidence")) == 34
    assert Counter(r["record"] for r in ev.values()) == Counter({
        k: int(d["new_checks"]) for k, d in ds.items() if int(d["new_checks"])})
    assert Counter(r["id"] for r in rows("challenge")) == Counter(ev.keys())
    assert all(r["grade"] == "Not major" and r["reader"] == ds[r["record"]]["challenger"]
               for r in rows("challenge"))
    assert sum(x["routed"] == "Yes" for x in rows("challenge")) == 16
    assert len(rows("judgments")) == 5
    run, = rows("run")
    assert int(run["priority_before"]) - int(run["priority_after"]) == 7
    assert (run["net_full"], run["available_only"], run["access_exhausted"]) == ("2", "1", "4")
    assert int(run["routed"]) == 16 + len(rows("reports"))
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({v["url"] for v in sources.values()}) == 99
    assert sum(bool(x["sha256"]) for x in sources.values()) == 88
    assert len({x["sha256"] for x in sources.values() if x["sha256"]}) == 79
    assert set(ds) == {v["record"] for v in sources.values()}
    assert len(rows("texts")) == 3
    assert {r["record"] for r in rows("texts")} == {k for k in ds if ds[k]["decision"] in
        {"Complete with limitations", "Audited to available evidence"}}
    assert 7 + 5 == 12 and 4 + 1 + 2 == 7 and 12 + 7 == 19
    counts = [16, 262, 1812, 859, 10652]
    assert sum(counts) == 13601
    assert [round(100*n/sum(counts), 1) for n in counts] == [0.1, 1.9, 13.3, 6.3, 78.3]
    assert 60/69 <= .88 < 61/69 and 69 - 3*(69-61) == 45
    assert (12+3, 15+9, 12+7, 14+9) == (15, 24, 19, 23)
    assert sum([6, 6, 5, 11, 17, 11, 19, 1, 6, 16, 1]) == 99
    both = 15 + 19 - 22
    assert (both, 15-both, 19-both, 24-22) == (12, 3, 7, 2)
    return sources


def verify_cache(scratch, sources):
    def verify(p, s):
        b = p.read_bytes()
        assert len(b) == int(s.get("bytes", s.get("size")))
        assert sha256(b).hexdigest() == s["sha256"]
        return b

    prior = {s["sha256"]: verify(scratch / s["file"], s) for s in rows("versions")}
    assert len(prior) == len(rows("versions")) == 55
    objects = scratch / "emc-source-pool/priority1635/objects"
    data = {s["sha256"]: verify(objects / s["sha256"], s) for s in sources.values() if s["sha256"]}
    all_files = {**data, **prior}
    for row in rows("texts"):
        assert len(all_files[row["sha256"]]) == int(row["bytes"])
    archived = data[sources["S095"]["sha256"]]
    assert b"15/24" in archived and b"19/23" in archived and b"22/24" in archived
    aacr, = [z for z in rows("texts") if z["record"].endswith("7173")]
    registered = json.loads(prior[aacr["sha256"]])["message"]
    assert registered["DOI"].casefold() == aacr["record"]
    assert "Citation Format" in registered["abstract"] and "7173" in registered["abstract"]

    def strings(x):
        if isinstance(x, dict):
            for v in x.values():
                yield from strings(v)
        elif isinstance(x, list):
            for v in x:
                yield from strings(v)
        elif isinstance(x, str):
            yield x

    page, = [s for s in strings(json.loads(data[sources["S025"]["sha256"]])) if len(s) == 3787]
    assert "EMC (12 cases)" in page and "MT (7 cases)" in page and "Disclosure" in page


if __name__ == "__main__":
    receipts = check()
    if len(sys.argv) > 1:
        verify_cache(Path(sys.argv[1]), receipts)
    print("Packet 75 verified. 34 checks, two limited full audits, one available-only and four access closures.")
