"""Replay the arithmetic and, optionally, compare the downloaded public records."""

import csv
import gzip
import hashlib
import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
PMIDS = ["32152445", "38111543", "38259711"]
PMCS = ["PMC7062725", "PMC10726336", "PMC10801126"]
DOIS = [
    "10.1038/s41598-020-61345-z",
    "10.1016/j.radcr.2023.10.075",
    "10.1016/j.radcr.2023.12.026",
]
SOURCES = json.loads((HERE / "sources.json").read_text())
ITEMS = SOURCES["items"]


def rows(name, fields):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == fields.split()
        result = list(reader)
        assert all(None not in r and all(r.values()) for r in result)
        return result


checks = rows(
    "checks",
    "id report stream domain locator reported test status reader_guidance root",
)
coverage = rows("coverage", "record area locator assessment outcome")
passages = rows("passages", "target citing_doi locator use assessment")
assert [r["id"] for r in checks] == [f"maxgraft-{n:02d}" for n in range(1, 31)]
assert {r["report"] for r in checks} == set(DOIS)
assert {r["stream"] for r in checks} <= {
    "mixed_context",
    "secondary",
    "primary",
    "downstream",
}
assert {r["status"] for r in checks} == {
    "conflict_as_printed",
    "conditional",
    "unresolved",
    "compatible",
}
assert {r["root"] for r in checks if r["status"] == "conflict_as_printed"} == {
    "maxgraft-" + s
    for s in ("type-c", "biopsy", "diagram", "mri", "brown", "index", "license")
}
assert len(coverage) == 39
assert {r["record"] for r in coverage} == {"PMID:" + v for v in PMIDS}
assert {r["outcome"] for r in coverage} == {"Checked", "Unresolved", "Not applicable"}
for pmid, pmc, doi, figures in zip(PMIDS, PMCS, DOIS, [8, 5, 0]):
    assert SOURCES["identifiers"][pmid]["doi"] == doi
    assert SOURCES["identifiers"][pmid]["pmcid"] == pmc
    c = [r for r in coverage if r["record"] == "PMID:" + pmid]
    assert {r["area"] for r in c} == {
        "text",
        "tables",
        "figures",
        "results",
        "linked sources",
        "supplements",
    }
    assert (
        sum(r["area"] == "figures" and r["outcome"] != "Not applicable" for r in c)
        == figures
    )
    assert any(r["outcome"] == "Unresolved" for r in c)
assert len(passages) == 13
assert len({(r["target"], r["citing_doi"]) for r in passages}) == 12
assert {r["target"] for r in passages} == set(DOIS[:2])
for item in ITEMS.values():
    assert item["url"].startswith("https://") and item["checked"]
    if "error" not in item:
        assert str(item["status"]) == "200" and re.fullmatch(
            "[a-f0-9]{64}", item["sha256"]
        )

# Table 1 checks are summarized here, independently recounted in raw mode.
assert 6 + 11 == 13 + 3 + 1 == 8 + 1 + 8 == 14 + 3 == 17
assert round(840 / 17, 1) == 49.4
assert 7 + 1 == 8 and 8 - 1 == 7
assert round(33 / 10) == 3 and 29 - 18 == 11
assert 12 + 7 == 19 and 9 + 3 + 1 == 13 and 13 + 6 == 19
assert round(16 / 26 * 100) == 62 and round(31 / 88 * 100, 1) == 35.2
assert (date(2024, 1, 3) - date(2023, 11, 27)).days == 37


def text(node):
    return " ".join("".join(node.itertext()).split())


def verify(raw):
    def js(key):
        return json.loads((raw / key).read_bytes())

    def xml(key):
        return ET.parse(raw / key)

    for k, item in ITEMS.items():
        if "sha256" in item:
            data = (raw / k).read_bytes()
            assert (
                len(data) == int(item["bytes"])
                and hashlib.sha256(data).hexdigest() == item["sha256"]
            ), k
    docs = [xml(k) for k in PMCS]
    for n, (doc, pmid, doi) in enumerate(zip(docs, PMIDS, DOIS)):
        assert doc.findtext('.//article-meta/article-id[@pub-id-type="pmid"]') == pmid
        assert doc.findtext('.//article-meta/article-id[@pub-id-type="doi"]') == doi
        assert len(doc.findall(".//table-wrap")) == [3, 0, 0][n]
        assert len(doc.findall(".//fig")) == [8, 5, 0][n]
        assert not doc.findall(".//supplementary-material")
        package = xml("list" + str(n))
        keys = [v.text for v in package.findall(".//{*}Key")]
        assert (
            len(keys) == [12, 10, 4][n]
            and package.findtext(".//{*}IsTruncated") == "false"
        )
        assert sum(v.endswith(".jpg") for v in keys) == [8, 6, 0][n]
        known = {
            re.search(r"doi:(\S+)", k["citing"]).group(1).lower()
            for k in js("oc" + str(n))
        }
        known.update(
            k["citingPaper"]["externalIds"]["DOI"].lower()
            for k in js("op" + str(n))["data"]
        )
        assert known == {r["citing_doi"] for r in passages if r["target"] == doi}
    a, b, c = docs
    t = [[text(v) for v in row] for row in a.find(".//table-wrap").findall(".//tr")[1:]]
    assert [int(r[0]) for r in t] == list(range(1, 18))

    def counts(i):
        return Counter(r[i] for r in t)

    assert counts(1) == {"Female": 6, "Male": 11}
    ages = [int(r[2]) for r in t]
    assert (sum(ages), min(ages), max(ages)) == (840, 13, 69)
    assert counts(4) == {"SCC": 13, "Sarcoma": 3, "ACC": 1}
    assert counts(6) == {"Type A": 8, "Type B": 1, "Type C": 8}
    assert counts(8) == {"Survived": 17} and counts(9) == {"Good": 14, "Common": 3}
    tc = [r for r in t if r[6] == "Type C"]
    assert Counter(r[7] for r in tc) == {"fibular flap": 8}
    assert sum("Mandible" in r[5] for r in tc) == 7
    assert [r[0] for r in tc if r[2:5] == ["44", "Lower gingiva", "SCC"]] == ["6"]
    assert [r[0] for r in tc if "Maxilla" in r[5]] == ["16"]
    assert t[15][4] == "Sarcoma" and t[15][9] == "Good"
    body = text(a.find(".//body"))
    assert "extra-skeletal myxoid chondrosarcoma of the maxilla" in body
    assert (
        "44-year-old male" in body and "free ALT flap only for the soft tissue" in body
    )
    assert "mandible was not reconstructed" in text(a.findall(".//fig")[6])
    assert "fibular free flap plus a metal plate" in text(a.findall(".//fig")[7])
    assert len(js("pubfind")["esearchresult"]["idlist"]) == 6
    assert "45-year-old male" in text(xml("PMC4860919").find(".//body"))
    assert "orbital mass" in text(xml("PMC4174217").find(".//body"))
    assert "biopsy confirmed a histological diagnosis of EMC" in text(
        b.find(".//abstract")
    )
    case = text(b.find(".//body"))
    for phrase in [
        "following a right upper lobe wedge resection",
        "33 mm",
        "4-months",
        "3-months",
        "5-, 12- and 18 months",
        "29 months",
        "series of 12 patients",
        "Brown et al.",
        "270 patients",
    ]:
        assert phrase in case, phrase
    assert "10366145" in text(b.find('.//ref[@id="bib0010"]'))
    assert "16220270" in text(b.find('.//ref[@id="bib0004"]'))
    genes = js("gene")["result"]
    assert [(genes[v]["name"], genes[v]["maplocation"]) for v in ["8013", "2130"]] == [
        ("NR4A3", "9q31.1"),
        ("EWSR1", "22q12.2"),
    ]
    with gzip.open(raw / "chr", "rt") as f:
        bands = [v.split() for v in f]
    assert [v[3] for v in bands if v[0] == "chr9"][-1] == "q34.3"
    records = {
        v.findtext("MedlineCitation/PMID"): v
        for v in xml("metarefs").findall("PubmedArticle")
    }
    for k, part in [
        ("16220270", "12 male subjects and seven female"),
        ("16220270", "19 cases"),
        ("10366145", "117 previously"),
        ("35144048", "270 cases"),
        ("27028835", "All tumours originated in the knee joint"),
        ("19182615", "31 of 88"),
    ]:
        assert part in text(records[k].find(".//Abstract")), part
    assert "16 of 26" in text(xml("PMC4015728").find(".//body"))
    assert "62% had a primary site in the lower extremities" in text(
        xml("PMC2779719").find(".//body")
    )
    for i, other, name, relation in [
        (1, 2, "MBChB", "ErratumIn"),
        (2, 1, "Evans", "ErratumFor"),
    ]:
        assert PMIDS[other] in text(docs[i].find(".//related-article"))
        record = records[PMIDS[i]]
        assert (
            record.findtext(f'.//CommentsCorrections[@RefType="{relation}"]/PMID')
            == PMIDS[other]
        )
        cross = js("cross" + str(i))["message"]
        assert (
            cross["author"][4]["family"]
            == record.findall(".//Author/LastName")[4].text
            == docs[i].findall(".//contrib/name/surname")[4].text
            == name
        )
        assert any(
            v["content-version"] == "vor" and "licenses/by/4.0/" in v["URL"]
            for v in cross["license"]
        )
    notice = text(c.find(".//body"))
    assert (
        "Author Accepted Manuscript" in notice
        and "available within the paper" in notice
        and "Patient consent" in notice
        and notice.endswith("No.")
    )
    assert "informed written consent was obtained" in case
    assert js("updates")["message"]["total-results"] == 1
    assert js("updates")["message"]["items"][0]["DOI"] == DOIS[2]
    assert js("cross2")["message"]["update-to"][0]["DOI"] == DOIS[1]
    assert (
        not js("linked")["linksets"][2].get("linksetdbs")
        and js("open2")["cited_by_count"] == 0
    )
    assert len(xml("PMC12504171").findall('.//xref[@rid="CR114"]')) == 2
    linked = js("rel8")["message"]
    assert linked["DOI"] == "10.1016/j.crad.2024.106752"
    assert any(
        v.get("DOI") == DOIS[1] and v["key"].endswith("_bib34")
        for v in linked["reference"]
    )
    comp = next(
        v
        for v in xml("metaalt").findall("PubmedArticle")
        if v.findtext("MedlineCitation/PMID") == "39689620"
    )
    assert "Sheffield Teaching Hospitals" in text(comp.find(".//AuthorList"))
    assert "Sheffield Teaching Hospitals" in text(b.find(".//article-meta"))
    html = (raw / "full5p").read_text()
    assert 'id="ref035"' in html and 'href="#ref035"' not in html
    if shutil.which("pdftotext"):

        def pdf(k):
            return " ".join(
                subprocess.check_output(["pdftotext", "-layout", str(raw / k), "-"])
                .decode()
                .split()
            )

        assert "CC BY-NC-ND" in pdf("pdf1")
        assert DOIS[1] in pdf("pdf2") and "CC BY license" in pdf("pdf2")
        assert "Yao et al., 2020" in pdf("full1p")
        assert "near joints [41]" in pdf("ocppdf")
    print("Source hashes and data checks passed. Image labels require visual review.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    print("30 checks, 39 coverage entries, 13 passage records. Human review pending.")
