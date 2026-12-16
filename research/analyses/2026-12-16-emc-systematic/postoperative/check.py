"""Rebuild comparative survival ranges. Verify identified article versions when provided."""

import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

P = Path(__file__).resolve().parent
doi = "10.12659/AJCR.947135"
review = "10.1016/j.semdp.2026.151061"
sources = json.loads((P / "sources.json").read_text())
# Drilon, Meis-Kindblom and McGrory (localized disease) in years 5, 10, 15.
drilon = (82, 65, 58)
meis = (90, 70, 60)
mcgrory = (87, 63, None)
reported = [(82, 90), (65, 70), (58, 60)]
assert [tuple(sorted(x)) for x in zip(drilon, meis, strict=True)] == reported
assert mcgrory[1] < reported[1][0]
assert all(a > b > c for a, b, c in (drilon, meis))
print(
    "Six limits reproduced across two separate studies. The cited localized cohort gives 63% at ten years."
)


def clean(node):
    return " ".join("".join(node.itertext()).split())


def verify(root):
    import pymupdf
    from lxml import html

    for k, v in sources.items():
        if "sha256" in v:
            assert hashlib.sha256((root / k).read_bytes()).hexdigest() == v["sha256"], k

    def load(k):
        return json.loads((root / k).read_text())

    pdf = pymupdf.open(root / "lai")
    p = [" ".join(el.get_text().replace("\u00ad\n", "").split()) for el in pdf]
    for n, s in [
        (1, "65-year-old"),
        (1, "67-year-old"),
        (1, "Adjuvant radiotherapy"),
        (1, "postoperative adjuvant chemotherapy"),
        (2, "surgery and postoperative chemotherapy"),
        (2, "67-year-old"),
        (2, "9.1×10⁹/L"),
        (3, "common type, grade II"),
        (3, "complete course of radiotherapy"),
        (3, "5-year follow-up"),
        (6, "genetic testing was not performed"),
        (6, "radiotherapy was administered following wound healing"),
        (7, "postoperative adjuvant chemotherapy"),
    ]:
        assert s in p[n - 1], (n, s)
    wbc = "white blood cell count of 9.1×10 /L"
    for file in ["xml", "epxml2", "aws", "pmchtml"]:
        assert wbc in (root / file).read_text()
    for file in ["xml", "epxml2"]:
        d = ET.parse(root / file)
        assert d.findtext('.//article-id[@pub-id-type="doi"]').lower() == doi.lower()
        assert not d.findall(".//supplementary-material")
        assert "Myxoid" in d.findtext(".//article-title")
        abstract = clean(d.find(".//abstract"))
        assert all(
            s in abstract
            for s in [
                "65-year-old",
                "67-year-old",
                "Adjuvant radiotherapy",
                "postoperative adjuvant chemotherapy",
            ]
        )
        intro, case, discussion, end = [clean(s) for s in d.findall(".//body/sec")[:4]]
        assert "surgery and postoperative chemotherapy" in intro
        assert "postoperative adjuvant chemotherapy" in end
        assert "chemotherapy" not in case.lower()
        for phrase in [
            "common type, grade II",
            "45×35 cm",
            "40×31×14 cm",
            "5-year follow-up",
            "complete course of radiotherapy",
            "67-year-old",
        ]:
            assert phrase in case
        assert "genetic testing was not performed" in discussion
        assert "radiotherapy was administered following wound healing" in discussion
        assert "sunitinib malate and pazopanib" in discussion
        assert "82% to 90%, 65% to 70%, and 58% to 60%, respectively [23]" in discussion
        refs = d.findall(".//ref")
        if file == "xml":
            assert "11153986" in clean(refs[22]) and "36326382" in clean(refs[19])
    x = ET.parse(root / "pm")
    assert not x.findall(".//CommentsCorrections")
    assert "Adjuvant radiotherapy" in clean(
        x.find(".//Abstract")
    ) and "postoperative adjuvant chemotherapy" in clean(x.find(".//Abstract"))
    assert load("cr")["message"]["total-results"] == 0
    assert not load("lacr")["message"].get("update-to")
    assert (
        load("notice2")["hitCount"] == 0
        and load("ep2")["resultList"]["result"][0]["hasSuppl"] == "N"
    )
    assert load("cites2")["hitCount"] == 0
    assert review == load("s2")["data"][0]["citingPaper"]["externalIds"]["DOI"]
    assert "https://doi.org/" + review in [
        r["doi"] for r in load("citingOA")["results"]
    ]
    assert any(
        i.get("DOI", "").lower() == doi.lower() and i["key"].endswith("bib0096")
        for i in load("crreview")["message"]["reference"]
    )
    mc = " ".join(
        " ".join(p.text_content().split())
        for p in html.parse(str(root / "mcgrory")).xpath("//p")
    )
    assert (
        "10-year survival for the 13 patients presenting with primary localized disease was 87% and 63%"
        in mc
    )
    upper = next(
        p
        for p in ET.parse(root / "meis").findall(".//PubmedArticle")
        if p.findtext(".//PMID") == "10366145"
    )
    assert "15-year survival rates were 90%, 70%, and 60%" in clean(upper)
    assert "OS at 5, 10, and 15 years were 82%, 65%, and 58%" in clean(
        ET.parse(root / "PMC2779719").find(".//body")
    )
    h = ET.parse(root / "PMC5400622")
    assert "82-90%, 65-70%, and 58-60% of cases, respectively [3, 4]" in clean(
        h.find(".//body")
    )
    assert "10366145" in clean(h.findall(".//ref")[2]) and "18951519" in clean(
        h.findall(".//ref")[3]
    )
    assert "82–90%, 65–70%, and 58–60%" in clean(
        ET.parse(root / "PMC9330136").find(".//body")
    )
    ank = clean(ET.parse(root / "ankara").find(".//body")).lower()
    assert "antiangiogenic" in ank and not re.search("sunitinib|pazopanib", ank)
    print(
        "Verified version differences, patient account, survival sources, update searches and citation edge."
    )


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
