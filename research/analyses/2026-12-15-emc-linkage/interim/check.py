"""Verify the reference destination and separate the interim and final abstracts."""

import hashlib
import json
import sys
from pathlib import Path


def check():
    # interim RECIST and Choi versus mature phase II RECIST
    assert sum([1, 3, 26, 13]) == 43 and round(100 * 4 / 43, 1) == 9.3
    assert 3 < len({"AS", "ESMC", "SS", "ASPS"})
    assert sum([19, 8, 4]) == 31
    assert sum([1, 5, 33, 7]) == 46 and round(100 * 6 / 46, 1) == 13.0
    assert sum([2, 1, 1, 1]) == 5
    print(
        "Interim 4/43 total responses including 3 partial. Later 6/46 including 5 partial."
    )


def evidence(raw):
    import pymupdf
    from lxml import etree, html

    def text(node):
        return " ".join(" ".join(node.itertext()).split())

    def j(k):
        return json.loads((raw / k).read_bytes())

    for key, data in json.loads(Path("sources.json").read_text()).items():
        assert hashlib.sha256((raw / key).read_bytes()).hexdigest() == data["sha256"]
    link = "10.1200/JCO.2018.36.15_suppl.11515"
    paper = etree.parse(raw / "x12")
    ref = paper.xpath('//ref[label="62."]')[0]
    assert "phase II-soft tissue sarcoma cohort" in text(ref)
    assert ref.findtext(".//pub-id") == link
    assert (
        "one RECIST and two Choi partial responses out of four patients with EMC"
        in text(paper.find("body"))
    )
    row = (
        html.parse(raw / "mdpi")
        .xpath('//a[@href="https://doi.org/' + link + '"]')[0]
        .getparent()
    )
    assert "phase II-soft tissue sarcoma cohort" in text(row)
    assert "2019" in text(row)
    with pymupdf.open(raw / "rev20", filetype="pdf") as d:
        p = d[12]
        r = p.search_for("62.")[0]
        hits = [a for a in p.get_links() if a.get("uri", "").endswith(link)]
        assert len(hits) == 1 and 0 < hits[0]["from"].y0 - r.y0 < 82
        assert "IMMUNOSARC" in p.get_text()
    cross = next(a for a in j("mdpi10")["message"]["reference"] if a["key"] == "ref_62")
    assert (
        cross["year"] == "2019"
        and "phase II" in cross["article-title"]
        and "DOI" not in cross
    )
    first = j("oa18")
    assert (
        first["doi"].lower().endswith(link.lower())
        and "Results of the phase I part" in first["title"]
    )
    ab = " ".join(
        w
        for _, w in sorted(
            (i, w) for w, a in first["abstract_inverted_index"].items() for i in a
        )
    )
    assert (
        "16 pts (M/F 10/6)" in ab
        and "14 evaluable pts" in ab
        and "myxoid" not in ab.lower()
    )
    assert (
        j("cr")["message"]["DOI"] == "10.1093/annonc/mdz283.002"
        and j("cr")["message"]["page"] == "v684"
    )
    ss = " ".join(j("ss")["abstract"].split())
    for s in [
        "NCT03277924",
        "50 eligible pts",
        "ECM in 4",
        "median PFS of 5.9",
        "69% and 50%",
        "1 CR (2.3%), 3 PR (7%), 26 SD",
        "13 PD (30%)",
        "19 PR (61.3%), 8 SD (25.8%) and 4 PD",
    ]:
        assert s in ss, s
    rev = etree.parse(raw / "PMC10166169")
    assert "Sunitinib/nivolumab 64 9.3 5.9 PRs in AS, ESMC, SS, ASPS" in text(
        rev.find("body")
    )
    for i in (56, 64):
        assert "1669O" in text(rev.xpath("//ref")[i - 1])
    full = etree.parse(raw / "PMC7674086")
    assert "Extraskeletal myxoid chondrosarcoma 0 4 (7)" in text(
        full.find(".//table-wrap")
    )
    for s in [
        "1 complete response in 46 evaluable patients",
        "5 partial responses",
        "33 stabilizations",
        "7 progressions",
        "ASPS (n=2), angiosarcoma (n=1), extraskeletal myxoid chondrosarcoma (n=1) and synovial sarcoma (n=1)",
        "48% (95% CI 41 to 55) and 51%",
        "5.6 months (3.0–8.1) and 6.0 months",
    ]:
        assert s in text(full.find("body")), s


if __name__ == "__main__":
    check()
    if len(sys.argv) > 1:
        evidence(Path(sys.argv[1]))
