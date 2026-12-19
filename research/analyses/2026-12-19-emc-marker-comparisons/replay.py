"""Reproduce packet 74 checks on the public record. Optional argument is the local cache parent."""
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
        ("Tier 2", "Open"): 3, ("Tier 1", "Access exhausted"): 1, ("Tier 2", "Access exhausted"): 6}
    votes = {v["record"]: v["first"] + v["second"] for v in rows("screen_links")}
    assert len(votes) == 10 and votes["PMID:22804337"] == "PH"
    assert all(d["gap"] and d["reopen"] and d["reader"] != d["challenger"]
               and d["votes"] == votes[k] and d["status"] in ("Inaccessible", "Partial")
               for k, d in ds.items())
    assert all(d["eligibility"] == "Eligible" for d in ds.values())
    assert {x["record"] for x in rows("reports")} == {
        k for k in ds if ds[k]["decision"] == "Access exhausted"}
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in ds for area in areas)
    ev = {r["id"]: r for r in rows("evidence")}
    assert len(ev) == len(rows("evidence")) == 31
    assert Counter(r["record"] for r in ev.values()) == Counter({
        k: int(d["new_checks"]) for k, d in ds.items() if int(d["new_checks"])})
    assert Counter(r["id"] for r in rows("challenge")) == Counter(ev.keys())
    assert all(r["grade"] == ("Major" if r["id"] in {"series74-305-02", "series74-305-04"} else "Not major")
               and r["reader"] == ds[r["record"]]["challenger"]
               for r in rows("challenge"))
    assert sum(x["routed"] == "Yes" for x in rows("challenge")) == 22
    assert len(rows("judgments")) == 6
    run, = rows("run")
    assert int(run["priority_before"]) - int(run["priority_after"]) == int(run["access_exhausted"]) == 7
    assert (run["net_full"], run["new_major"], run["regraded_major"]) == ("0", "0", "1")
    assert int(run["routed"]) == 22 + len(rows("reports"))
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({v["url"] for v in sources.values()}) == 91
    assert sum(bool(x["sha256"]) for x in sources.values()) == 86
    assert len({x["sha256"] for x in sources.values() if x["sha256"]}) == 77
    assert set(ds) == {v["record"] for v in sources.values()}
    major, = [r for r in rows("judgments") if r["grade"] == "Major"]
    assert major["root"] == "boyd-resistance"
    assert major["grade"] == major["first_grade"] == major["second_grade"]
    assert {x["root"] for x in ev.values() if x["status"] == "conflict_as_printed"} == {major["root"]}
    assert ds["PMID:22804337"]["tier"] == "Tier 1"
    assert 4 + 1 + 1 == 6 and 4 + 3 + 3 + 1 == 11
    assert round(100*4/11, 1) == 36.4 and 100*4/10 == 40
    assert [(max(0, n+13-16), min(n, 13)) for n in (11, 12)] == [(8, 11), (9, 12)]
    assert 7 + 2 + 2 + 2 == 5 + 2 + 6 == 13 and round(100*5/16) == 31
    return sources


def verify_cache(scratch, sources):
    def verify(p, s):
        b = p.read_bytes()
        assert len(b) == int(s.get("bytes", s.get("size")))
        assert sha256(b).hexdigest() == s["sha256"]
        return b

    prior = {s["sha256"]: verify(scratch / s["file"], s) for s in rows("versions")}
    assert len(prior) == len(rows("versions")) == 71
    objects = scratch / "emc-source-pool/priority1635/objects"
    data = {s["sha256"]: verify(objects / s["sha256"], s) for s in sources.values() if s["sha256"]}
    assert b"EMC is uniformly resistant" in data[sources["S070"]["sha256"]]
    recs = json.loads((HERE / "records.json").read_text())
    assert len({r["pmid"] for r in recs}) == 7
    for r in recs:
        items = json.loads(prior[r["sha256"]])["resultList"]["result"]
        hit, = (v for v in items if v["pmid"] == r["pmid"])
        assert r["title"] == hit["title"] and r["identifier"] == "PMID " + hit["pmid"]
        assert r["year"] == hit["pubYear"] and r["doi"] == hit.get("doi", "")
    by_item = {r["item"]: prior[r["sha256"]] for r in rows("versions")}
    assert b"the tumor regressed in one" in by_item["firstpm0400.xml"]
    assert b"one partial" in by_item["mcgrory"]
    assert by_item["before.pdf"].startswith(b"%PDF")
    import xlrd

    selected = []
    for n, size in ((2, 317), (3, 41)):
        sheet = xlrd.open_workbook(file_contents=by_item["gene317" + str(n)]).sheet_by_index(0)
        raw = [sheet.row_values(j) for j in range(4, sheet.nrows)]
        assert len(raw) == len({r[0] for r in raw}) == 47323
        found = [r for r in raw if r[3] > 2 and r[4] < .05]
        assert len(found) == size
        if n == 2:
            assert len({r[1] for r in found}) == 290
            assert len({r[2] for r in found if r[2]}) == 272
            assert sum(not r[2] for r in found) == 4
        selected.append({r[0] for r in found})
    assert len(selected[0] & selected[1]) == 11


if __name__ == "__main__":
    receipts = check()
    if len(sys.argv) > 1:
        verify_cache(Path(sys.argv[1]), receipts)
    print("Packet 74 verified. Ten records, 31 checks, one regraded Major, seven access closures.")
