"""Reproduce the comparisons and source receipts from packet 68."""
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
               and d["tier"] == "Tier 1" and d["votes"] in ("HH", "PP")
               and d["status"] in ("Inaccessible", "Partial") for d in decisions.values())
    assert Counter(d["decision"] for d in decisions.values()) == {
        "Access exhausted": 10
    }
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in decisions for area in areas
    )
    evidence = {r["id"]: r for r in rows("evidence")}
    assert len(evidence) == len(rows("evidence")) == 21
    assert Counter(r["record"] for r in evidence.values()) == {
        k: int(d["new_checks"]) for k, d in decisions.items()
    }
    assert Counter(r["id"] for r in rows("challenge")) == Counter(evidence.keys())
    for r in rows("challenge"):
        assert r["record"] == evidence[r["id"]]["record"]
        assert r["reader"] == decisions[r["record"]]["challenger"]
        assert r["grade"] == ("Major" if r["id"] == "series68-2152-01" else "Not major")
    run, = rows("run")
    assert int(run["priority_before"]) - int(run["priority_after"]) == 10
    assert run["net_full"] == "0" and run["access_exhausted"] == "10"
    assert int(run["routed"]) == sum(r["routed"] == "Yes" for r in rows("challenge")) + 10
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({v["url"] for v in sources.values()}) == 139
    assert sum(bool(x["sha256"]) for x in sources.values()) == 112
    assert set(decisions) == {v["record"] for v in sources.values()}
    assert decisions["10.7096/jpsa.200009.0007"]["eligibility"] == "Eligible"
    assert run["new_major"] == "1" and run["verified_new_texts"] == "0"
    # The five and seven-case series are distinct reports. These are arithmetic
    # checks on summaries in their respective abstracts, not pooled estimates.
    assert 2 + 1 + 1 + 1 == 5 and 3 + 2 == 5 and 6 + 1 == 7
    assert round((8.4 * 7 - 2.5 - 15) / 5, 2) == 8.26
    assert round((51 * 5 - 38 - 63) / 3, 1) == 51.3
    assert round(100 * 2 / 7) == 29
    assert 6 / 6 > 6 / 9 and 9 - 6 == 3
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
    work, = json.loads(data["S048"])["results"]
    assert work["id"].endswith("W2295570561")
    assert work["doi"].endswith("10.7096/jpsa.200009.0007")
    assert work["locations"][0]["landing_page_url"].endswith("10251375-200009-9-3-182-187-a")
    assert "1025-1375" in data["S082"].decode()
    terms = sorted((n, t) for t, positions in work["abstract_inverted_index"].items() for n in positions)
    assert [n for n, _ in terms] == list(range(160))
    words = [t for _, t in terms]
    assert "should be considered" in " ".join(words[37:68])
    assert "distant metastasis" in " ".join(words[37:68])
    assert "lung metastasis" in " ".join(words[68:119]) and "refused" in words[68:119]
    assert "no roles of treatment with radiotherapy and chemotherapy" in " ".join(words[119:144])
    for key, paper in [("S093", "zhblx201601011"), ("S115", "zhblx201401007"),
                       ("S116", "zhblx201806023"), ("S117", "zhblx200403037"),
                       ("S118", "zhfsx201905028"), ("S119", "zhfsx201311024")]:
        assert ("PeriodicalPaper_" + paper).encode() in data[key]
    for key in ["S116", "S118"]:
        s = data[key].decode()
        j = s.index("胼胝体原发性骨外黏液样软骨肉瘤一例")
        assert all(code in s[j:j+1900] for code in ("岳振营", "田昭俭", "A001053862", "A000020413"))
    case = json.loads(data["S032"])["results"][0]
    assert case["id"].endswith("W3030437147")
    assert case["abstract_inverted_index"] == json.loads(data["S024"])["results"][1]["abstract_inverted_index"]
    assert "EWSR1-NR4A3" in "".join(case["abstract_inverted_index"])
    assert all(json.loads(data[k])["error"]["code"] == "timeout" for k in ("S129", "S132"))
    assert "登录" in data["S110"].decode()
    papers = {p.findtext("MedlineCitation/PMID"): p for k, body in prior.items()
              if b"<PubmedArticle" in body[:800] for p in ElementTree.fromstring(body).iter("PubmedArticle")}
    assert {"36207929", "29886600", "26791550", "24713246", "15256140", "1725971", "2375744"} <= papers.keys()


if __name__ == "__main__":
    result = check()
    if len(sys.argv) > 1:
        versions(Path(sys.argv[1]), result)
    print("Ten access decisions, 21 checks, one Major indexed treatment conflict, no new full audit")
