"""Offline by default. Optional directory of raw public source files keyed by receipt."""

import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

data = json.loads(Path(__file__).with_name("sources.json").read_text())
s = data["sources"]
search = ["team", "site", "sac", "center"]
assert [len(s[k]["ids"]) for k in search] == [4, 17, 14, 19]
allids = set().union(*(s[k]["ids"] for k in search))
assert len(allids) == 51
hits = s["ss"]["candidates"]
assert len(hits) == 13 and len(s["oc"]["doi"]) == 10 and len(s["ncite"]["ids"]) == 6
assert {x.lower() for x in s["oc"]["doi"]} <= {x.get("DOI", "").lower() for x in hits}
assert set(s["ncite"]["ids"]) <= {x.get("PubMed") for x in hits}
refs = data["pmid_by_reference"]
a, b = refs["PMC3534218"], refs["PMC3879193"]
assert (
    [a[k] for k in ("20", "21", "23", "24")]
    == [b[k] for k in ("11", "13", "12", "19")]
    == [18951519, 11153986, 7900708, 22315646]
)
assert b["15"] == 22678528
m = data["mcgrory"]
assert [
    x + y for x, y in zip(m["localized"], m["pulmonary_at_presentation"], strict=True)
] == m["overall"]
assert sum(m["overall"]) == 16 and sum(m["treated_by_group"]) == 6
stage = sum(m["treated_deaths_by_group"])
response = sum(m["treated_deaths_by_response"].values())
assert stage == m["overall"][2] - m["untreated_died"] == 4 < response == 5
print(
    "51 search records, 13 citation candidates, reference map consistent. Treated deaths conflict:",
    stage,
    response,
)
if len(sys.argv) > 1:
    import pymupdf
    from lxml import html

    root = Path(sys.argv[1])
    for k, v in s.items():
        if "sha256" in v:
            assert hashlib.sha256((root / k).read_bytes()).hexdigest() == v["sha256"], k
    for k in search:
        assert (
            json.loads((root / k).read_text())["esearchresult"]["idlist"] == s[k]["ids"]
        )
    assert allids <= {
        x.text for x in ET.parse(root / "met").findall(".//MedlineCitation/PMID")
    }
    for k, items in refs.items():
        doc = ET.parse(root / k)
        for ref, pmid in items.items():
            assert doc.findtext(
                f'.//ref[@id="B{ref}"]//pub-id[@pub-id-type="pmid"]'
            ) == str(pmid)

    def prose(k):
        return " ".join(
            " ".join(t.text_content().split())
            for t in html.parse(str(root / k)).xpath("//p")
        )

    mc = prose("arclww")
    assert mc.count("mean survival after onset of metastases was 45 months") == 3
    for fragment in [
        "Three patients presented with pulmonary metastases",
        "three additional patients in whom metastases subsequently developed",
        "five had died of disease",
        "refused chemotherapy",
        "three patients who were treated with chemotherapy",
        "all were treated with chemotherapy",
        "one was alive with metastases",
        "experienced disease progression, and died",
        "with eventual relapse and death",
        "6 years after occurrence of metastases",
    ]:
        assert fragment in mc, fragment
    assert "ifosfamide (5 g) by continuous intravenous infusion for 3 days" in prose(
        "primary"
    )
    assert (
        json.loads((root / "cr6").read_text())["message"]["reference"][21]["DOI"]
        == "10.1136/bcr.07.2009.2128"
    )
    for k, page, terms in [
        ("j25", 13, ["Median survival after metastasis", "45 months"]),
        ("j25", 14, ["5 g/day"]),
        ("j13", 4, ["[11,13]", "[13] published in 1995", "Ogura", "[12]"]),
        ("p12", 4, ["series [23] of 10 patients"]),
    ]:
        with pymupdf.open(root / k, filetype="pdf") as pdf:
            t = " ".join(pdf[page - 1].get_text().split())
            for term in terms:
                assert term in t, term
    print("Saved bytes and selected text anchors verified.")
