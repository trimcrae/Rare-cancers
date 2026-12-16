"""Check proposed exclusions, source hashes and anchors. No eligibility decision."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
base = here.parent
if not (base / "screening/decisions.csv").exists():
    base = here.parents[1] / "tree/research/analyses/2026-12-16-emc-systematic"


def rows(f):
    with f.open(encoding="utf-8") as inp:
        return list(csv.DictReader(inp))


def source(a, path):
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == a["sha256"], path
    return data


def clean(n):
    return " ".join("".join(n.itertext()).split())


screen = [
    r
    for r in rows(base / "screening/decisions.csv")
    if r["action"] == "check_proposed_exclusion"
]
inventory = {
    r["pmid"]: r for r in rows(base / "search/records.csv") if r["route"] == "PubMed"
}
tr = rows(here / "triage.csv")
s = json.loads((here / "sources.json").read_text())
assert len(tr) == len(screen) == len({r["pmid"] for r in tr}) == 94
for t, r in zip(tr, screen):
    assert all(t[k] == r[k] for k in ["rank", "pmid", "abstract"])
    assert t["vote"] == r["first"] == r["second"] and t["first_pass_review"]
    assert all(t[k] == inventory[r["pmid"]][k] for k in ["pmcid", "doi", "language"])
    assert (
        bool(t["article_passage"]) == bool(t["pmcid"]) == (t["next_step"] != "retrieve")
    )
assert {t["pmcid"] for t in tr if t["pmcid"]} == set(s["article"])
assert [t["rank"] for t in tr if t["next_step"] == "consider_secondary"] == [
    "45",
    "77",
    "156",
    "173",
    "179",
    "190",
    "238",
    "340",
    "396",
]
assert [t["rank"] for t in tr if t["next_step"] == "resolve_label"] == ["89"]
assert [t["rank"] for t in tr if t["abstract"] == "no"] == ["418"]
cnt = Counter(t["next_step"] for t in tr)
assert cnt == {
    "consider_secondary": 9,
    "resolve_label": 1,
    "verify_proposal": 7,
    "retrieve": 77,
}
print(cnt)
if len(sys.argv) > 1:
    from lxml import html

    root = Path(sys.argv[1]).resolve()
    rec = {}
    for key, q in s["pubmed"].items():
        for ar in ET.fromstring(source(q, root.parent / key)).iterfind("*"):
            rec[ar.findtext(".//PMID")] = ar
    assert len(rec) == 681
    for t in tr:
        pm = t["pmid"]
        ar = rec[pm]
        assert (
            "yes"
            if ar.findall("MedlineCitation/Article/Abstract/AbstractText")
            else "no"
        ) == t["abstract"]
        assert t["pubmed_links"] == "|".join(
            e.get("RefType") for e in ar.findall(".//CommentsCorrections")
        )
        p = t["pmcid"]
        if not p:
            continue
        q = s["article"][p]
        assert p in q["url"] and pm == q["pmid"]
        if q["path"].endswith(".html"):
            obj = html.fromstring(source(q, root / q["path"]))
            assert obj.xpath('//meta[@name="citation_pmid"]/@content') == [pm]
            body = obj.xpath("//article")[0]
        else:
            obj = ET.fromstring(source(q, root.parent / q["path"]))
            assert obj.findtext('.//article-id[@pub-id-type="pmid"]') == pm
            body = obj.find("body")
        txt = " ".join(clean(n) for n in body.iter() if n.tag in ["p", "tr"])
        assert re.search(
            r"myxoid chondro|chondro.*?myxo|extra.s?keletal|\bEMCs?\b|chordoid sarcoma|NR4A3|EWS.?CHN|EWS.?TEC|myxochondro",
            txt,
            re.IGNORECASE,
        ), p
        if t["next_step"] == "consider_secondary":
            assert re.search(
                r"extra.?skeletal myxoid chondrosarcoma", txt, re.IGNORECASE
            ), p
        if t["rank"] == "77":
            assert all(
                x in txt
                for x in ["radiation and chemotherapy are ineffective", "50% for each"]
            )
        if t["rank"] == "89":
            assert "687 patients" in txt and "low-grade myxoid" in txt
    for pm, anchor in {
        "32572850": "with or without radiotherapy",
        "12599237": "14%",
        "31436747": "63% vs. 100%",
        "24345066": "4 (40 %)",
        "40885991": "No association was found",
    }.items():
        assert anchor in clean(rec[pm].find("MedlineCitation/Article/Abstract"))
    print("Verified archive and selected text anchors")
