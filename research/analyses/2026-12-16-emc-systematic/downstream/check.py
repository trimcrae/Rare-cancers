"""Validate the discovery union offline and replay high-value table reads with an archive."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

SEED = "10.1186/2045-3329-3-16"


def union(raw):
    def load(k):
        return json.loads((raw / k).read_bytes())

    out = {}

    def ent(doi, network, pmid="", corpus=""):
        key = (
            doi.lower().removeprefix("https://doi.org/").strip()
            if doi
            else "CorpusId:" + str(corpus)
        )
        r = out.setdefault(
            key, {"report": key, "pmid": "", "corpus": "", "networks": ""}
        )
        assert network not in r["networks"]
        for name, s in [("pmid", pmid), ("corpus", corpus)]:
            if s:
                assert r[name] in ["", str(s)]
                r[name] = str(s)
        r["networks"] += network

    alex = load("oac")
    assert len(alex["results"]) == alex["meta"]["count"]
    for x in alex["results"]:
        ent(x["doi"], "A", x["ids"].get("pmid", "").split("/")[-1])
    for x in load("sem")["citations"]:
        e = x["externalIds"]
        ent(e.get("DOI"), "S", e.get("PubMed"), e["CorpusId"])
    assert {r["paperId"] for r in load("sem")["citations"]} == {
        r["citingPaper"]["paperId"] for r in load("semtext")["data"]
    }
    pmids = {v["pmid"]: k for k, v in out.items() if v["pmid"]}
    cited = load("cited")
    assert cited["hitCount"] == len(cited["citationList"]["citation"])
    for x in cited["citationList"]["citation"]:
        assert x["source"] == "MED"
        ent(pmids[x["id"]], "E")
    for x in load("pubmedc")["linksets"][0]["linksetdbs"][0]["links"]:
        ent(pmids[x], "P")
    for x in load("oc"):
        assert SEED in x["cited"]
        ent(re.search(r"doi:(\S+)", x["citing"])[1], "O")
    return list(out.values())


def table(raw):
    def xml(name):
        return ET.parse(raw / name).getroot()

    def text(node):
        return " ".join("".join(node.itertext()).split())

    def rows(node):
        return [[text(t) for t in tr] for tr in node.iter("tr")]

    b, s = xml("PMC5011171"), xml("PMC3879193")
    tab = list(b.iter("table-wrap"))
    origin = list(s.iter("table-wrap"))
    assert "ETV6-NTK3" in text(tab[3].find("caption"))
    assert rows(tab[3])[0][2] == "EWSR1-NR4A3"
    refs = list(b.iter("ref"))
    assert "Ogura" in text(refs[3]) and "Xiu-feng" in text(refs[4])
    assert "Ogura et al. [5]" in text(tab[0])
    assert all("Ogura et al. [4]" in text(tab[i]) for i in (1, 2, 4))
    z = [r for r in rows(tab[3]) if "Stacchiotti" in r[0]]
    assert len(z) == 1 and z[0][1:] == [
        "11",
        "11",
        "NA",
        "1",
        "7",
        "3",
        "NA",
        "NA",
        "9",
    ]
    assert "EWS was rearranged in 9 of 11" in text(s)
    patients = rows(origin[1])[1:]
    assert len(patients) == 11 and all(p[4] == "yes" for p in patients)
    assert Counter(p[-2] for p in patients) == {"PR": 4, "SD": 3, "PD": 3, "NV": 1}
    ihc = rows(origin[2])[1:]
    assert len(ihc) == 11
    # Source Table 3 reports S100, Synaptophysin, EMA, PPAR gamma in that order.
    for j, k in [(1, 6), (2, 4), (3, 5), (4, 9)]:
        assert sum(row[j].startswith("+") for row in ihc) == int(z[0][k])
    assert "Mean Follow up" in text(tab[2]) and "median follow-up of 30 months" in text(
        s
    )
    assert [r[3] for r in rows(tab[2]) if "Stacchiotti" in r[0]] == ["30"]
    assert [r[-2] for r in rows(tab[5]) if "Present" in r[0]] == ["3"]
    assert "six months post-surgery" in text(b)
    assert [r[1] for r in rows(tab[5]) if "Zhou" in r[0] or "Ichimura" in r[0]] == [
        "2004",
        "2013",
    ]
    assert xml("pul").findtext("front/article-meta/pub-date/year") == "2012"
    assert xml("ich").findtext(".//JournalIssue/PubDate/Year") == "2005"
    reg = json.loads((raw / "reg").read_bytes())["protocolSection"][
        "descriptionModule"
    ]["detailedDescription"]
    assert "3 responses or more (RECIST criteria), out of the 24" in reg
    assert any(
        r.get("DOI", "").lower() == SEED and r["key"].endswith("_bib15")
        for r in json.loads((raw / "cross1").read_bytes())["message"]["reference"]
    )


def main():
    docs = json.loads(Path("sources.json").read_text())
    with Path("roster.csv").open() as file:
        roster = list(csv.DictReader(file))
    with Path("checks.csv").open() as file:
        checks = list(csv.DictReader(file))
    assert len({r["report"] for r in roster}) == len(roster) == 46
    assert len({r["family"] for r in roster}) == 45
    assert Counter("".join(r["networks"] for r in roster)) == {
        "A": 41,
        "S": 44,
        "E": 29,
        "P": 19,
        "O": 38,
    }
    assert [r["report"] for r in roster if r["use"] == "six_month"] == [
        "10.5603/ocp.108816"
    ]
    assert len({x["id"] for x in checks}) == len(checks)
    assert {r["report"] for r in checks} <= set(docs["reports"])
    assert all(i in docs["routes"] for r in roster for i in r["evidence"].split())
    if len(sys.argv) > 1:
        d = Path(sys.argv[1])
        for k, r in docs["routes"].items():
            if r["sha256"]:
                assert (
                    hashlib.sha256((d / k).read_bytes()).hexdigest() == r["sha256"]
                ), k
        assert union(d) == [
            {k: r[k] for k in ("report", "pmid", "corpus", "networks")} for r in roster
        ]
        table(d)
    print(
        "Verified",
        len(checks),
        "checks and",
        len(roster),
        "records",
        dict(Counter(r["extent"] for r in roster)),
        dict(Counter(r["use"] for r in roster)),
    )


if __name__ == "__main__":
    main()
