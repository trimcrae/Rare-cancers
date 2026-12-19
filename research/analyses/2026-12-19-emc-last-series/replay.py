"""Reproduce the comparisons and source receipts from packet 71."""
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
               and d["tier"] == "Tier 1" and d["votes"] in ("HH", "SS", "PP")
               and d["status"] in ("Inaccessible", "Partial", "Fully audited") for d in decisions.values())
    assert Counter(d["decision"] for d in decisions.values()) == {
        "Access exhausted": 5, "Complete with limitations": 1, "Audited to available evidence": 4
    }
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in decisions for area in areas
    )
    evidence = {r["id"]: r for r in rows("evidence")}
    assert len(evidence) == len(rows("evidence")) == 44
    assert Counter(r["record"] for r in evidence.values()) == {
        k: int(d["new_checks"]) for k, d in decisions.items()
    }
    assert Counter(r["id"] for r in rows("challenge")) == Counter(evidence.keys())
    for r in rows("challenge"):
        assert r["record"] == evidence[r["id"]]["record"]
        assert r["reader"] == decisions[r["record"]]["challenger"]
        assert r["grade"] in ("Major", "Not major")
    run, = rows("run")
    assert int(run["priority_before"]) - int(run["priority_after"]) == 5 + 4 + 1
    assert (run["net_full"], run["access_exhausted"], run["available_only"]) == ("1", "5", "4")
    assert {k for k, v in decisions.items() if v["status"] == "Fully audited"} == {"CorpusId:224425764"}
    assert all(r["outcome"] == "Checked" for r in rows("coverage")
               if r["record"] == "CorpusId:224425764")
    assert int(run["routed"]) == sum(r["routed"] == "Yes" for r in rows("challenge")) + len(rows("reports"))
    assert {r["record"] for r in rows("reports")} == set(decisions) - {"W944570451"}
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({v["url"] for v in sources.values()}) == 207
    assert len({v["url"].partition("#")[0] for v in sources.values()}) == 205
    assert sum(bool(x["sha256"]) for x in sources.values()) == 177
    assert len({x["sha256"] for x in sources.values() if x["sha256"]}) == 173
    assert set(decisions) == {v["record"] for v in sources.values()}
    assert run["new_major"] == "4" and run["verified_new_texts"] == "5"
    findings = rows("judgments")
    assert {r["root"] for r in findings if r["grade"] == "Major"} == {
        "series71-2215-09", "series71-3001-06", "series71-4001-01", "series71-5137-08"
    }
    assert {r["root"] for r in findings} == {
        k for k, v in evidence.items() if v["status"] in ("conditional", "conflict_as_printed")
    }
    assert {r["root"] for r in findings if len({r["grade"], r["first_grade"], r["second_grade"]}) > 1} == {
        r["id"] for r in rows("rechecks")
    }
    assert all(r["decision"] == "Audited to available evidence" and "Independence" in r["gap"]
               for r in decisions.values() if r["screen_rank"] in ("3001", "5137"))
    # Differences in published postoperative survival estimates, not patient fractions.
    assert 8 + 27 == 35
    assert [round(75 - x, 1) for x in (96.1, 73.2)] == [-21.1, 1.8]
    assert round(100 * 23 / 34, 1) == 67.6 and round(100 * 28 / 42, 1) == 66.7
    assert round(100 * 40 / 83, 1) == 48.2 and 5 / 10 == 0.5
    assert [round(100 * i / 18) for i in (16, 13, 5, 3)] == [89, 72, 28, 17]
    assert 36 + 76 == 112 and 23 + 10 == 33 and 33 + 8 == 41
    assert 27 + 19 - 36 == 10 and 100 - 21 == 79
    assert sum((10, 10, 11, 10, 10, 12)) == 63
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
    assert len(prior) == len(rows("versions")) == 70
    assert data["S149"] == data["S150"]
    texts = ("S138", "S149", "S180", "S181", "S182")
    assert len({data[k] for k in texts}) == 5
    for k in texts:
        assert data[k].startswith(b"%PDF") and b"%%EOF" in data[k][-1024:]
    assert len(json.loads(data["S109"])["message"]["items"]) == 63
    zagars, = [r for r in json.loads(data["S184"])["resultList"]["result"] if r["id"] == "8892453"]
    match = sources["S184"]["matched_record"]
    assert match["identifier"] == "PMID " + zagars["pmid"]
    assert all(match[k] == zagars[k] for k in ("title", "doi", "authorString", "pubYear", "source"))
    assert all(t in zagars["abstractText"] for t in ("112 consecutive", "36 patients", "76 patients"))
    assert b"morphologically similar to the primary tumors" in prior["PMC1868116h"]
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
    print("Ten records, 44 checks, four Major findings, one full audit, four available only and five access closures")
