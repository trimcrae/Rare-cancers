"""Reproduce the comparisons and source receipts from packet 69."""
import csv
import json
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def check():
    decisions = {x["record"]: x for x in rows("decisions")}
    assert len(decisions) == len(rows("decisions")) == 10
    assert all(d["gap"] and d["reopen"] and d["reader"] != d["challenger"]
               and d["tier"] == "Tier 1" and d["votes"] in ("HH", "UP", "PP")
               and d["status"] in ("Inaccessible", "Partial") for d in decisions.values())
    assert Counter(d["decision"] for d in decisions.values()) == {
        "Access exhausted": 9, "Open": 1
    }
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in decisions for area in areas
    )
    evidence = {r["id"]: r for r in rows("evidence")}
    assert len(evidence) == len(rows("evidence")) == 22
    assert Counter(r["record"] for r in evidence.values()) == {
        k: int(d["new_checks"]) for k, d in decisions.items()
    }
    assert Counter(r["id"] for r in rows("challenge")) == Counter(evidence.keys())
    for r in rows("challenge"):
        assert r["record"] == evidence[r["id"]]["record"]
        assert r["reader"] == decisions[r["record"]]["challenger"]
        assert r["grade"] == "Not major"
    run, = rows("run")
    assert int(run["priority_before"]) - int(run["priority_after"]) == 9
    assert run["net_full"] == "0" and run["access_exhausted"] == "9"
    assert int(run["routed"]) == sum(r["routed"] == "Yes" for r in rows("challenge")) + 9
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({v["url"] for v in sources.values()}) == 152
    assert sum(bool(x["sha256"]) for x in sources.values()) == 122
    assert set(decisions) == {v["record"] for v in sources.values()}
    assert decisions["W7225960303"]["decision"] == "Open"
    assert run["new_major"] == "0" and run["verified_new_texts"] == "0"
    assert set(k for k, v in evidence.items() if v["status"] == "conflict_as_printed") == {"series69-2201-01"}
    assert 3 + 1 == 4 and 7 + 2 == 9
    assert [round(n * 100 / 9, 1) for n in (9, 7, 6, 2)] == [100, 77.8, 66.7, 22.2]
    # Intersection from the two reported margins, no invented case cross-tab.
    assert (max(0, 5 + 5 - 7), min(5, 5)) == (3, 5)
    assert min(2, 6) + min(5, 1) == 3
    assert 13 + 8 + 1 + 7 == 29
    assert 9 + 7 == 16
    return sources


def versions(scratch, sources):
    def verified(p, x):
        b = p.read_bytes()
        assert len(b) == int(x["bytes"] if "bytes" in x else x["size"])
        assert sha256(b).hexdigest() == x["sha256"]
        return b

    prior = {v["item"]: verified(scratch / v["file"], v) for v in rows("versions")}
    objects = scratch / "emc-source-pool" / "priority1635" / "objects"
    data = {k: verified(objects / v["sha256"], v) for k, v in sources.items() if v["sha256"]}
    for key, work, terms in [
        ("S021", "W2373966478", ["40.2", "30.3", "50%"]),
        ("S028", "W2387732084", ["52.78", "77.8%", "66.7%", "22.2%", "180"]),
        ("S002", "W7225960303", ["Seven cases", "2︰5", "Five cases"]),
    ]:
        record = json.loads(data[key])
        assert record["id"].endswith(work)
        words = sorted((j, w) for w, indexes in record["abstract_inverted_index"].items() for j in indexes)
        text = " ".join(w for j, w in words)
        assert all(term in text for term in terms)
    assert b"zdblxzz201908015" in data["S050"]
    assert b"zgazzz201309006" in data["S093"]
    assert all("登录" in data[key].decode() for key in ("S062", "S064"))
    assert b"PDF (2483KB)" in data["S099"] and b"1007-3969.2013.09.006" in data["S146"]
    assert b"1999" in data["S140"] and b"1993" not in data["S140"]
    assert b"1998" in prior["2209-openaire"] and b"420878" in prior["2209-openaire"]
    assert b"502615" in prior["2264-openaire"]
    for key, year in (("S149", "13"), ("S150", "14")):
        assert data[key].startswith(b"%PDF") and f"SGO{year}_hauptprogramm" in sources[key]["url"]
    assert b"2014" in data["S051"] and b"familyName\">Gay<" in data["S051"]
    assert b"73. Jahrestagung" in data["S147"] and b"Juni 2013" in data["S147"]
    papers = {p.findtext("MedlineCitation/PMID") for body in prior.values()
              if b"<PubmedArticle" in body[:800] for p in ElementTree.fromstring(body).iter("PubmedArticle")}
    assert {"21997693", "23252871", "26791550", "24713246", "27591381"} <= papers


if __name__ == "__main__":
    result = check()
    if len(sys.argv) > 1:
        versions(Path(sys.argv[1]), result)
    print("Ten Tier 1 decisions, nine access closures, one open lead, 22 checks, no new Major findings")
