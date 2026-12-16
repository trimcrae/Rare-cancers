"""Check denominators and evidence links, then optionally inspect the source snapshots."""

import csv
import hashlib
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_bytes())
rows = list(csv.DictReader((here / "checks.csv").read_text().splitlines()))
assert len({r["report"] for r in rows}) == 1
assert sources["table"]["url"].endswith(rows[0]["report"] + "/tables/1")
assert [r["root"] for r in rows[:2]] == ["szk-histology"] * 2
assert rows[9]["stream"] == "mixed_context"
pr, stable, pd = 2, 18, 2
classified = pr + stable + pd
assert classified == 22
assert [
    (round(pr * 100 / n), round((pr + stable) * 100 / n)) for n in [classified, 23, 24]
] == [(9, 91), (9, 87), (8, 83)]
assert round(100 * 2 / 38) == 5 and 17 + 10 + 4 + 8 + 1 == 40
assert [r["status"] for r in rows] == [
    "conflict_as_printed",
    "conditional",
    "unresolved",
    "compatible",
    "compatible",
    "conditional",
    "compatible",
    "compatible",
    "conditional",
    "compatible",
]
if len(sys.argv) > 1:
    import pymupdf
    from lxml import etree, html

    base = Path(sys.argv[1])

    def j(k):
        return json.loads((base / k).read_bytes())

    def x(k):
        return etree.parse(base / k)

    def text(n):
        return " ".join(" ".join(n.itertext()).split())

    def page(k, n):
        with pymupdf.open(base / k, filetype="pdf") as doc:
            return " ".join(doc[n - 1].get_text().split()).replace("ﬁ", "fi")

    for k, s in sources.items():
        if "sha256" in s:
            assert hashlib.sha256((base / k).read_bytes()).hexdigest() == s["sha256"], k
    table = [
        [text(c) for c in r.xpath("./td|./th")]
        for r in html.parse(base / "table").xpath("//tr")
    ]
    assert table[0][1] == "First-line standard"
    assert [
        "Myxoid extraskeletal chondrosarcoma",
        "Ewing sarcoma-type chemotherapy",
        "No standard regimen",
        "Sunitinib + nivolumab",
    ] in table
    p = page("paper1p0", 3)
    assert (
        "major bone sarcoma subtypes" in p
        and "mesenchymal chondrosarcomas are treated with Ewing sarcoma regimens [28]"
        in p
    )
    assert (
        "ORR of 9% and a clin- ical benefit rate (CBR) of 91%, with a median PFS of 13.2 months and a 12-months OS of 90% [30]"
        in p
    )
    assert (
        "adding immune checkpoint" in p
        and "3.8 months, a median OS of 11.9 months" in p
    )
    refs = j("cr")["message"]["reference"]
    assert [i["DOI"].lower() for i in refs[27:30]] == [
        sources[k]["doi"].lower() for k in ["guide181", "bone", "abstract"]
    ]
    assert (
        "Mesenchymal CS is usually considered to be sensitive to adjuvant or neoadjuvant therapy [IV, C] and is treated using a Ewing-type ChT regimen"
        in page("guide181", 11)
    )
    assert "does not show cartilage differentiation" in page("guide211", 3)
    assert "Localised MCSs" in page("guide211", 13)
    assert (
        "Extraskeletal myxoid chondrosarcoma is considered a soft tissue sarcoma"
        in text(x("PMC11723950").find("body"))
    )
    g = x("geis")
    assert any(
        "NR4A3" in text(r)
        and "Extraskeletal myxoid" in text(r)
        and "1st line: pazopanib" in text(r)
        and "2nd line: anthracycline-based CT" in text(r)
        for r in g.xpath("//tr")
    )
    assert "advanced disease" in text(
        g.xpath('//xref[@rid="cancers-17-03158-t001"]')[0].getparent()
    )
    assert "extraskeletal myxoid chondrosarcoma [47]" in page(
        "selnet", 5
    ) and "upfront therapy" in page("selnet", 5)
    assert (
        "extraskeletal myxoid chondrosarcoma, in which pazopanib was administered"
        in page("esmosts", 10)
    )
    assert (
        "after failure to respond to first-line anthracycline-based chemotherapy"
        in text(x("pazoabstract").getroot())
    )
    assert "Vincristine, doxorubicin, cyclophosphamide" in text(
        x("mich").find(".//table-wrap")
    )
    assert "as single agent in 1 case, in combination with ifosfamide in 10" in text(
        x("ita").find("body")
    )
    a = j("abstract")["message"]["abstract"]
    for term in [
        "NCT03277924",
        "Twenty-four pts",
        "23 evaluable",
        "Two (9%) pts",
        "18 (82%) and 2 pts (9%)",
        "median PFS of 13.2 mos",
        "12m-OS was 90%",
        "May 2020 to July 2024",
    ]:
        assert term in a, term
    assert "clinical benefit" not in a.lower()
    assert (
        j("ct")["protocolSection"]["designModule"]["designInfo"]["interventionModel"]
        == "SINGLE_GROUP"
    )
    assert "Six patients had a Response Evaluation Criteria" in text(
        x("suns").xpath('//PubmedArticle[.//PMID="24703573"]')[0]
    )
    b = text(x("bone").find(".//abstract"))
    assert (
        "10 conventional, four dedifferentiated" in b
        and "two of 38" in b
        and "3.8 months" in b
        and "11.9 months" in b
        and "NCT03277924" in b
    )
    assert all(
        j(k)["message"]["total-results"] == 0
        for k in ["cor", "combocor", "bonecor", "guidelinecor", "geiscor"]
    )
    assert j("selcor")["message"]["items"][0]["DOI"] == sources["corrigendum"]["doi"]
    assert "correct affiliation" in page("corrigendum", 2).replace("ﬃ", "ffi")
    print(
        "Original table, disease and setting, trial endpoints, update notices and comparison sources verified."
    )
print("Response and disease-control sensitivity and cohort separation checked.")
