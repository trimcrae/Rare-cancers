"""Reproduce the comparisons and source receipts from packet 70."""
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
    assert len(decisions) == len(rows("decisions")) == 9
    assert all(d["gap"] and d["reopen"] and d["reader"] != d["challenger"]
               and d["tier"] == "Tier 1" and d["votes"] in ("HH", "UP", "PP")
               and d["status"] in ("Inaccessible", "Partial") for d in decisions.values())
    assert Counter(d["decision"] for d in decisions.values()) == {
        "Access exhausted": 6, "Open": 2, "Audited to available evidence": 1
    }
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in decisions for area in areas
    )
    evidence = {r["id"]: r for r in rows("evidence")}
    assert len(evidence) == len(rows("evidence")) == 27
    assert Counter(r["record"] for r in evidence.values()) == {
        k: int(d["new_checks"]) for k, d in decisions.items()
    }
    assert Counter(r["id"] for r in rows("challenge")) == Counter(evidence.keys())
    for r in rows("challenge"):
        assert r["record"] == evidence[r["id"]]["record"]
        assert r["reader"] == decisions[r["record"]]["challenger"]
        assert r["grade"] in ("Major", "Not major")
    link, = rows("linkage")
    assert link["alias"] == "W2785851846" and link["retained"] == "DOI:10.11359/chubu.2013.1165"
    assert {link["alias"], link["retained"]}.isdisjoint(decisions)
    run, = rows("run")
    assert int(run["priority_before"]) - int(run["priority_after"]) == 6 + 1 + 1
    assert (run["net_full"], run["access_exhausted"], run["available_only"], run["merged"]) == ("0", "6", "1", "1")
    assert int(run["routed"]) == sum(r["routed"] == "Yes" for r in rows("challenge")) + 29
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({v["url"] for v in sources.values()}) == 188
    assert sum(bool(x["sha256"]) for x in sources.values()) == 154
    assert set(decisions) | {link["alias"]} == {v["record"] for v in sources.values()}
    assert run["new_major"] == "2" and run["verified_new_texts"] == "1"
    assert {k for k, v in evidence.items() if v["status"] == "conflict_as_printed"} == {
        "series70-2163-01", "series70-2186-06", "series70-2186-11"
    }
    findings = rows("judgments")
    assert {r["root"] for r in findings if r["grade"] == "Major"} == {
        "series70-2186-06", "series70-2186-11"
    }
    assert {r["root"] for r in findings if r["first_grade"] != r["second_grade"]} == {
        "series70-2162-02", "series70-2186-05"
    }
    assert {r["root"] for r in findings} == {
        k for k, v in evidence.items() if v["status"] in ("conditional", "conflict_as_printed")
    }
    # Casadei Table I, observed months of follow-up only.
    durations = [[19, 36, 60, 108, 132], [33, 13, 48, 87]]
    assert [sum(x >= 120 for x in group) for group in durations] == [1, 0]
    assert round(100 * 4 / 9) == 44 and 2 / 5 == 0.4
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
    assert len(prior) == 38
    assert data["S079"] == data["S118"] == data["S119"]
    assert len(data["S079"]) == 95628
    assert all(data[k].startswith(b"%PDF") for k in ("S079", "S172"))
    assert data["S117"].startswith(bytes.fromhex("ffd8"))
    assert b"130004144062" in data["S078"] and b"10.11359/chubu.2013.1165" in data["S078"]
    assert b"1007-9572.2010.32.018" in data["S144"]
    rec = json.loads(data["S018"])
    assert rec["id"].endswith("W2380516673")
    words = sorted((j, w) for w, indexes in rec["abstract_inverted_index"].items() for j in indexes)
    assert "Local radical excision can't cure" in " ".join(w for j, w in words)
    wu, = [x for x in json.loads(data["S133"])["resultList"]["result"] if x["pmid"] == "7358750"]
    assert "most likely is less than 81.2 per cent" in wu["abstractText"]
    assert "known disease-related fatalities" in wu["abstractText"]
    table = ElementTree.fromstring(prior["PMC3879193"]).find(".//table-wrap[@id='T2']")
    patients = list(table.iter("tr"))[1:]
    response = {int(r[0].text): "".join(r[8].itertext()) for r in patients}
    assert {i for i, outcome in response.items() if outcome == "PR"} == {1, 3, 5, 7}
    assert {i for i, outcome in response.items() if outcome == "NV"} == {4}
    assert Counter(response.values()) == {"PR": 4, "PD": 3, "SD": 3, "NV": 1}
    assert 4 / (len(response) - 1) == 0.4


if __name__ == "__main__":
    result = check()
    if len(sys.argv) > 1:
        versions(Path(sys.argv[1]), result)
    print("Nine reports and one duplicate, 27 checks, two Major findings in one report")
