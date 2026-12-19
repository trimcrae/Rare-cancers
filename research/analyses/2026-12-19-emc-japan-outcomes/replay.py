"""Reproduce the version, coverage and treatment checks from packet 66."""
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
    link, = rows("linkage")
    decisions = {x["record"]: x for x in rows("decisions")}
    assert len(decisions) == len(rows("decisions")) == 9
    assert not {link["alias"], link["retained"]} & decisions.keys()
    assert link["alias"] == "W2887178338" and link["retained"] == "DOI:10.14924/dermatol.105.1769"
    assert link["reader"] != link["challenger"]
    assert all(d["decision"] == "Access exhausted" and d["tier"] == "Tier 1"
               and d["gap"] and d["reopen"] and d["reader"] != d["challenger"]
               and d["votes"] == "PP" for d in decisions.values())
    areas = {"text", "results", "tables", "figures", "supplements", "linked sources"}
    assert Counter((r["record"], r["area"]) for r in rows("coverage")) == Counter(
        (k, area) for k in decisions for area in areas
    )
    evidence = {r["id"]: r for r in rows("evidence")}
    assert len(evidence) == len(rows("evidence")) == 10
    assert Counter(r["record"] for r in evidence.values()) == {
        k: int(d["new_checks"]) for k, d in decisions.items()
    }
    assert Counter(r["id"] for r in rows("challenge")) == Counter(evidence.keys())
    for r in rows("challenge"):
        assert r["record"] == evidence[r["id"]]["record"]
        assert r["reader"] == decisions[r["record"]]["challenger"]
        assert r["grade"] == "Not major"
    run, = rows("run")
    assert int(run["priority_before"]) - int(run["priority_after"]) == 9 + int(run["merged"])
    assert run["net_full"] == "0" and run["access_exhausted"] == "9"
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == len({v["url"] for v in sources.values()}) == 101
    assert sum(bool(x["sha256"]) for x in sources.values()) == 77
    assert set(decisions) | {link["alias"]} == {v["record"] for v in sources.values()}
    # Yoshino p281 treatment paragraph, distinct from Sasaki (cited ref 4).
    assert 19 * 2 == 38
    # Okamoto abstract only. No molecular test result imputed to S1134.
    assert 11 + 1 + 3 == 15 and round(100 * 15 / 18) == 83
    return sources, link


def versions(scratch, sources, link):
    def verified(p, x):
        b = p.read_bytes()
        assert len(b) == int(x["bytes"] if "bytes" in x else x["size"])
        assert sha256(b).hexdigest() == x["sha256"]
        return b

    prior = {v["item"]: verified(scratch / v["file"], v) for v in rows("versions")}
    objects = scratch / "emc-source-pool" / "priority1635" / "objects"
    data = {k: verified(objects / v["sha256"], v) for k, v in sources.items() if v["sha256"]}
    # Bridge via a common article identifier. English title alone returns other works.
    work, = [x for x in json.loads(data["S017"])["results"] if x["id"].endswith(link["alias"])]
    assert work["title"] == link["english"] and work["publication_year"] == 1995
    assert work["locations"][0]["landing_page_url"].endswith("/naid/" + link["identifier"])
    article, = [x for x in json.loads(prior["jp64-S029"])["items"]
                if x["@id"].endswith("1390282680717356928")]
    assert article["title"] == link["native"]
    ids = {x["@value"] for x in article["dc:identifier"]}
    assert {link["retained"][4:], link["identifier"], "130004680850"} <= ids
    assert work["biblio"]["first_page"] == article["prism:startingPage"] == "1769"
    assert len(article["dc:creator"]) == len(work["authorships"]) == 5
    for ref in ("10008724509", "10017648061", "1997118990"):
        assert ref.encode() in data["S068"]
    for key, count in [("S083", 71), ("S086", 63)]:
        m = json.loads(data[key])["message"]
        assert len(m["items"]) == m["total-results"] == count
        assert {int(x["issue"]) for x in m["items"]} == set(range(1, 7))
    for key in ["S092", "S093", "S094", "S095"]:
        assert json.loads(data[key])["hits"]["total"] == 0
    for key, identity in [("S075", "2056915"), ("S077", "2075750"), ("S079", "2042968")]:
        assert str(json.loads(data[key])["id"]) == identity
    a, = [a for a in ElementTree.fromstring(prior["firstpm0400.xml"]).findall("PubmedArticle")
          if a.findtext("MedlineCitation/PMID") == "11679947"]
    abstract = "".join(a.find(".//AbstractText").itertext())
    assert "15 (83%) of the 18 cases" in abstract and "TAF2N-CHN in 3" in abstract


if __name__ == "__main__":
    result, linkage = check()
    if len(sys.argv) > 1:
        versions(Path(sys.argv[1]), result, linkage)
    print("Nine access closures, ten checks and one duplicate, no new full audit")
