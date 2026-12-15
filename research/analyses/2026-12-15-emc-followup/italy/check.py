"""Replay the Italian reports and the bounded forward-citation check."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

from lxml import etree, html

BASE = Path(__file__).resolve().parent
SOURCE = json.loads((BASE / "sources.json").read_text())["retrieval"]
FIELDS = [
    "pmid",
    "pmcid",
    "body_source",
    "abstract_unit_hits",
    "body_unit_hits",
    "body_sunitinib_mentions",
]
# Literal unit check, not a search for every paraphrase or possible abbreviation.
PATTERN = re.compile(r"\b50\s*(?:m(?:illi)?)?g(?:rams?)?\b", re.IGNORECASE)


def text(x):
    return " ".join(" ".join(x.itertext()).split())


def cited(raw):
    result = []
    citations = json.loads((raw / "citing11").read_text())
    for rec in etree.parse(raw / "cl").xpath("/PubmedArticleSet/PubmedArticle"):
        pmid = rec.findtext("MedlineCitation/PMID")
        pmc = rec.findtext(
            'PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]', default=""
        )
        abstract = text(rec.find("MedlineCitation/Article/Abstract"))
        mode, body = "abstract_only", ""
        if pmc and "sha256" in SOURCE[pmc]:
            mode = "xml"
            doc = etree.parse(raw / pmc)
            assert doc.xpath('//article-id[@pub-id-type="pmid"]/text()')[0] == pmid
            body = text(doc.find("body"))
        elif pmc:
            mode = "html"
            doc = html.parse(raw / (pmc + "web"))
            assert doc.xpath('//meta[@name="citation_pmid"]/@content') == [pmid]
            body = text(doc.xpath("//article")[0]).rsplit("References", 1)[0]
        assert abstract and (not pmc or len(body) > 4000)
        result.append(
            [
                pmid,
                pmc,
                mode,
                str(len(PATTERN.findall(abstract))),
                str(len(PATTERN.findall(body))) if body else "",
                str(body.lower().count("sunitinib")) if body else "",
            ]
        )
    assert len(result) == citations["hitCount"] == 27
    assert {r[0] for r in result} == {
        e["id"] for e in citations["citationList"]["citation"]
    }
    return result


def replay(raw):
    for name, item in SOURCE.items():
        if item.get("sha256"):
            data = (raw / name).read_bytes()
            assert hashlib.sha256(data).hexdigest() == item["sha256"], name
            assert len(data) == item["bytes"], name

    def get(n):
        return json.loads((raw / n).read_text())

    def doc(n):
        return etree.parse(raw / n)

    def pages(n):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(raw / n), "-"], text=True
        ).split("\f")

    start, follow = "increased to 50 mg/day", "tentatively increased to 50 g/day"
    case = doc("x11")
    body = text(case.find("body"))
    assert start in text(case.find(".//abstract")) and follow in body
    assert "metastatic to the lung and LN" in body and "6 months from baseline" in body
    assert "5 months after treatment interruption" in body
    assert "disease progressed after 4 months from sunitinib discontinuation" in body
    assert "interrupted after 5 weeks" in body
    assert "Patient2: man, 63 years" in text(case.find(".//abstract"))
    assert "another 67-years old consecutive" in body
    for n in [2, 3]:
        assert "after 2 months from sunitinib interruption" in text(
            case.xpath(f'//fig[label="Figure {n}"]')[0]
        )
    assert start in text(doc("pm11").find(".//Abstract"))
    version = text(html.parse(raw / "sp11").getroot())
    assert start in version and follow in version
    for n in ["x11pdf", "sp11pdf"]:
        pdf = pages(n)
        assert start in " ".join(pdf[0].split()) and follow in " ".join(pdf[2].split())
    assert not doc("pm11").xpath("//CommentsCorrections[@RefType='ErratumIn']")
    assert get("ct11")["message"]["total-results"] == 0
    assert get("err2")["esearchresult"]["idlist"] == ["23058004"]
    cr = get("x3")["message"]
    assert cr["DOI"] == "10.1016/j.ejca.2014.03.013" and cr["alternative-id"] == [
        "S0959804914002561"
    ]
    assert "10.1186/2045-3329-2-22" in {r.get("DOI") for r in cr["reference"]}
    for i in range(1, 6):
        n = f"imggr{i}_lrg.jpg"
        assert SOURCE[n]["url"].endswith(f"/1-s2.0-S0959804914002561-gr{i}_lrg.jpg")
        assert (raw / n).read_bytes().startswith(b"\xff\xd8")
    ocr = subprocess.check_output(
        ["tesseract", str(raw / "imggr2_lrg.jpg"), "stdout", "--psm", "11"], text=True
    )
    assert re.search(
        r"baseline.*?2 mos.*?7 mos.*?24 mos.*?baseline.*?\+6", " ".join(ocr.split())
    )
    series = text(doc("x4").find(".//Abstract"))
    assert "July 2011" in series and "Six patients had a Response" in series
    update = get("m1")
    assert update["doi"].endswith(get("a1")["message"]["DOI"].lower())
    pairs = [
        (pos, word)
        for word, places in update["abstract_inverted_index"].items()
        for pos in places
    ]
    abstract = " ".join(word for pos, word in sorted(pairs))
    for fragment in (
        "10 EMC pts (Eur J Cancer 2014",
        "since July 2007",
        "6 PR, 3 SD, 2 PD",
        "Six pts stopped SM (toxicity: 3; PD: 3",
        "1-54+ mos",
        "At a median FU of 32 mos, median PFS is 34 mos",
        "in one pt a PD was observed after an initial SD",
        "37.5 and 50 mg/day in 4 and 2 cases",
        "4 pts and response was restored in all",
        "One pt had a response to SM after PD while on pazopanib",
    ):
        assert fragment in abstract, fragment
    assert not re.search(r"\blung|pulmonary", abstract, re.IGNORECASE)
    assert cited(raw) == list(csv.reader((BASE / "citing.csv").open()))[1:]


if __name__ == "__main__":
    from durability import check_median

    check_median()
    header, *rows = list(csv.reader((BASE / "citing.csv").open()))
    assert header == FIELDS and len({r[0] for r in rows}) == len(rows) == 27
    assert sum(bool(r[1]) for r in rows) == 15
    assert sum(int(r[5] or 0) > 0 for r in rows) == 10
    assert all(r[3] == "0" and r[4] == ("0" if r[1] else "") for r in rows)
    for item in SOURCE.values():
        assert item["checked"].startswith("2026-12-15") and item["url"].startswith(
            "https://"
        )
        assert re.fullmatch("[a-f0-9]{64}", item.get("sha256", "")) or item.get("error")
    if len(sys.argv) > 1:
        replay(Path(sys.argv[1]))
        print(
            "Raw sources, unit strings, citations, OCR labels and indexed update checked."
        )
    print(
        "27 citing abstracts, 15 PMC texts, 10 with sunitinib, 0 literal unit matches."
    )
