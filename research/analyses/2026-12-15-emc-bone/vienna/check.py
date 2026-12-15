"""Study totals and operation-level versus person-level denominators."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile

base = Path(__file__).resolve().parent


def screen(raw):
    from lxml import etree, html

    def text(e):
        return " ".join("".join(e.itertext()).split())

    def parse(k):
        return etree.parse(str(raw / k))

    rows = []
    for a in (
        parse("pool").findall("PubmedArticle")
        + parse("fullset").findall("PubmedArticle")[-1:]
    ):
        k = a.findtext(".//ArticleId[@IdType='pmc']", "")
        abstract = a.find(".//Abstract")
        s = text(abstract) if abstract is not None else ""
        if k and (raw / k).exists():
            s = text(parse(k).find("body"))
        elif k and (raw / (k + "html")).exists():
            k += "html"
            s = text(html.parse(str(raw / k)).find(".//article"))
        rows.append(
            [
                a.findtext("MedlineCitation/PMID"),
                k,
                "1"
                if re.search(
                    r"NR4A3|extraskeletal|extra-skeletal|chondrosarcoma|\bEMC\b",
                    s,
                    re.IGNORECASE,
                )
                else "0"
                if s
                else "",
                text(a.find(".//ArticleTitle")),
            ]
        )
    return rows


def verify(raw):
    from lxml import etree

    def text(e):
        return " ".join("".join(e.itertext()).split())

    def parse(k):
        return etree.parse(str(raw / k))

    for key, meta in receipts.items():
        if meta.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == meta["sha256"]
            ), key
    assert screen(raw) == titles
    x = parse("PMC8107546")
    tables = {
        e.get("id"): [[text(c) for c in tr] for tr in e.xpath(".//tr")]
        for e in x.xpath("//table-wrap")
    }
    assert [int(t[2]) for t in tables["t2"][1:]] == reported
    assert [
        int(re.search(r"(\d+) resected", r[3])[1]) if "resected" in r[3] else int(r[3])
        for r in tables["t4"][1:]
    ] == operated
    assert tables["t4"][4][4] == "70 (97%)" and tables["t4"][4][12] == "16"
    assert [
        r.xpath('.//pub-id[@pub-id-type="pmid"]')[0].text
        for r in x.xpath("//ref")[6:14]
    ] == pmids
    absdata = {
        z.findtext("MedlineCitation/PMID"): text(z.find(".//Abstract"))
        for z in parse("fullset").findall("PubmedArticle")
    }
    for p, n in zip(pmids, operated, strict=True):
        assert str(n) + " patients" in absdata[p].replace("Seventy four", "74").replace(
            "46 soft tissue sarcoma (STS) patients", "46 patients"
        ), p
    assert all(
        t in absdata["24997493"]
        for t in ["72 pulmonary", "322 metastatic", "97.2%", "32%"]
    )
    d = etree.fromstring(ZipFile(raw / "mmc5.docx").read("word/document.xml"))
    supp = [
        [text(e) for e in r.xpath('./*[local-name()="tc"]')]
        for r in d.xpath('//*[local-name()="tr"]')
    ]
    schur = next(t for t in supp if t and "Schur" in t[0])
    assert (
        "[62]" in schur[0]
        and "Extraskeletal Myxoid Sarcoma Chondrosarcoma" in schur[3]
        and schur[4] == "46 / 322"
    )
    refs = parse("PMC12804006").xpath("//ref")
    assert text(refs[56]).startswith("57Schur") and text(refs[61]).startswith(
        "62Matsumoto"
    )
    assert next(t for t in supp if t and "Nevala" in t[0])[4] == "74 / N/A"
    assert next(t for t in supp if t and "Predina" in t[0])[2] == "48"
    assert next(t for t in supp if t and "Sardenberg" in t[0])[4] == "77 / 268"
    assert "273 nodules" in absdata["21049215"]
    print("Original references, public abstracts, supplement and two reviews verified")


if __name__ == "__main__":
    receipts = json.loads((base / "sources.json").read_text())
    titles = list(csv.reader((base / "screen.csv").open()))[1:]
    assert len({t[0] for t in titles}) == len(titles) == 48
    with (base / "surgery.csv").open() as f:
        rows = list(csv.reader(f))[1:]
    pmids = [r[1] for r in rows]
    reported = [int(r[2]) for r in rows]
    operated = [int(r[3]) for r in rows]
    assert (
        sum(reported) == 1004
        and sum(operated) == 940
        and [a - b for a, b in zip(reported, operated, strict=True)]
        == [8, 56, 0, 0, 0, 0, 0, 0]
    )
    assert [
        (a, b)
        for a in [46, 72, 322]
        for b in range(a + 1)
        if round(b / a * 100, 1) == 97.2
    ] == [(72, 70), (322, 313)]
    assert round(273 / 122, 1) == 2.2 and round(273 / 77, 1) == 3.5
    print("Eight cohorts, 1004 total entries versus 940 operated, 64 difference")
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
