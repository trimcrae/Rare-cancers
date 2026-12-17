"""Check the dated Bonilla comparisons offline and optionally against public receipts."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

here = Path(__file__).resolve().parent
doi = "10.30574/gscarr.2025.24.1.0194"
manifest = json.loads((here / "sources.json").read_text())


def rows(file):
    with (here / file).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


refs = rows("references.csv")
alts = rows("alternatives.csv")
tests = rows("checks.csv")
scope = rows("coverage.csv")
assert [int(r["ref"]) for r in refs] == list(range(1, 25))
keys = {r["url"] for r in refs}
assert len(keys) == 23 and refs[6]["url"] == refs[15]["url"]
assert len(alts) == len({r["url"] for r in alts}) == 29
assert {r["record"] for r in scope} == {doi} == {r["report"] for r in tests}
assert {r["area"] for r in scope} == {
    "tables",
    "text",
    "results",
    "figures",
    "supplements",
    "linked sources",
}
assert all(r["outcome"] in {"Checked", "Unresolved", "Not applicable"} for r in scope)
assert [r["id"] for r in tests] == [f"ankle-{i:02}" for i in range(1, 45)]
assert Counter(r["status"] for r in tests) == {
    "compatible": 14,
    "unresolved": 8,
    "conditional": 21,
    "conflict_as_printed": 1,
}
assert all(all(r.values()) for r in refs + alts + scope + tests)

# Compatibility and sensitivity tests. No clinical cut point or patient data inferred.
size = 6.5
assert 6 < size < 7 and [size > x for x in (5, 7)] == [True, False]
assert [30 > x for x in (20, 30)] == [True, False]
assert (max(0, 84 + 89 - 100), min(84, 89)) == (73, 84)
assert 2 + 2 == 3 + 1 == 4
assert 50 + 10 + 1 + 1 == 62 and 67 - 62 == 5
assert round(100 * 26 / 67, 1) == 38.8 and 23 + 4 + 14 > 26
n_rt = 6 + 3
assert n_rt == 9 and n_rt < 12 and 12 / 0.3 == 40
assert 13 - 6 == 7 and round(100 * 7 / 18, 1) == 38.9 and 7 < 18 / 2
assert 54 / 13 > 3 and 37 / 22 < 2
assert round(100 * 1 / 16, 2) == 6.25 and round(100 * 3 / 7, 1) == 42.9


def norm(node):
    return " ".join("".join(node.itertext()).split())


def challenge(raw):
    import pymupdf

    for key, item in manifest["items"].items():
        if item.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == item["sha256"]
            ), key

    def data(k):
        return json.loads((raw / k).read_text())

    assert (raw / "bonpdf").read_bytes() == (raw / "bonz").read_bytes()
    doc = pymupdf.open(raw / "bonpdf")
    assert len(doc) == 9 and not doc.embfile_names()
    page = {i + 80: " ".join(p.get_text().split()) for i, p in enumerate(doc)}
    for i, phrases in {
        80: [doi, "26", "post metastasectomy"],
        81: ["6-7 cm", "84% and 89%", "30% nuclear staining"],
        82: [
            "6.5 cm",
            "2 cm free margins",
            "3 cm in diameter",
            "declined chemotherapy",
            "26 months",
            "Figure 1",
        ],
        83: [
            "usually reactive for synaptophysin",
            "negative for cytokeratins",
            "PET-CT",
        ],
        84: ["Synaptophysin+", "CK−", "29 months", "[19]"],
        85: [
            "stable disease even in the absence of systemic treatment. [19]",
            "durable control. [17]",
            "High (>20–30%)",
            ">5–7 cm",
        ],
        86: ["All relevant data are included in the paper", "superior results"],
        87: ["Zhang L, Hashimoto H", "Hisaoka M, Hashimoto H", "Paoluzzi"],
        88: ["[24]", "radiotherapy"],
    }.items():
        for t in phrases:
            assert t in page[i], (i, t)
    assert [
        int(v)
        for v in re.findall(r"\[(\d+)\]", " ".join(page[i] for i in range(86, 89)))
    ] == list(range(1, 25))
    assert sum(page[i].count("[17]") for i in [84, 85]) == 3
    assert doc[2].get_images()[0][2:4] == (1508, 657)
    work = data("bonzup")
    articles = data("oarefs")["results"]
    assert work["doi"] == "https://doi.org/" + doi
    assert set(work["referenced_works"]) == {r["id"] for r in articles}
    assert {
        r["ids"]["pmid"] + "/" if "pmid" in r["ids"] else r["doi"] for r in articles
    } == keys
    assert data("boncr")["message"]["reference-count"] == 0
    assert (
        data("bonup")["message"]["total-results"] == 0
        and data("updm")["esearchresult"]["count"] == "0"
    )
    assert (
        not data("boncite")["results"]
        and not data("bonoc")
        and not data("bonse")["data"]
    )

    meta = {}
    for f in [*sorted(raw.glob("pm*.xml")), raw / "search", raw / "searchb"]:
        for node in ET.parse(f).findall("PubmedArticle"):
            meta.setdefault(node.findtext(".//PMID"), node)
    for r in refs + alts:
        u = r["url"]
        if "pubmed" in u:
            ident = u.rstrip("/").split("/")[-1]
            assert meta[ident].findtext(".//Author/LastName") == r["first_author"]
        else:
            assert u == "https://doi.org/" + data("ref21")["message"]["items"][0]["DOI"]
    for ident, phrases in {
        "36754860": [
            "Four keratin-positive",
            "diffusely (N = 2)",
            "focally (N = 2)",
            "coexpressed epithelial membrane antigen",
            "TAF15::NR4A3 (N = 1)",
            "EWSR1::NR4A3 (N = 3)",
            "Two cases were initially",
        ],
        "32572850": [
            "Sixty-seven",
            "26 had distant",
            "50 (80%)",
            "10 (16%)",
            "1 (2%) NR4A3-TCF12",
            "1 (2%) NR4A3-TFG",
            "0.08",
            "0.09",
        ],
        "36948401": ["size >10 cm", "prognostically independent"],
        "11679947": ["synaptophysin (22%)"],
        "27402218": ["synaptophysin (36%)"],
        "11737310": ["synaptophysin (87%)"],
        "26791550": ["CKpan (2/7)"],
        "24746215": ["1 of 16", "3 (43%) of 7"],
        "31933740": ["86.21%", "78.57%"],
    }.items():
        for t in phrases:
            assert t in norm(meta[ident].find(".//Abstract")), (ident, t)
    assert "PET" not in norm(meta["9781944"].find(".//Abstract"))
    for k, phrases in {
        6280406: [
            "3 clinical trials",
            "continued pazopanib",
            "overall stability",
            "4 years",
            "systemic treatment with pazopanib",
        ],
        7492874: [
            "50 months",
            "70 months",
            "126 months",
            "shortness of breath with activity",
        ],
        6065618: ["appearance of new nodules", "patient remained asymptomatic"],
        7563993: [
            "survive for many years even with no treatment",
            "remain stable for many months",
            "More than 80%",
            "previously mapped to 9q22",
        ],
        7308468: ["Lung23", "Bone4", "Other14", "1972", "1953", "22.8 months"],
        3371325: ["S100 and EMA were each expressed in two of five cases"],
        4110079: [
            "three patients with metastases who demonstrated progressive disease"
        ],
        8167394: ["Table XI.", "Extraskeletal myxoid chondrosarcoma"],
    }.items():
        b = norm(ET.parse(raw / f"PMC{k}").find(".//body"))
        for phrase in phrases:
            assert phrase in b, (k, phrase)
        if k == 7492874:
            assert b.count("No systemic treatment was received") == 3
            assert b.count("slow progression of his pulmonary nodules") == 2
    mayo = pymupdf.open(raw / "olipdf")
    t = mayo[3].get_text().splitlines()

    # Here the PDF text layer encodes a printed plus as 1 and minus as 2.
    def stain(k):
        start = t.index(k) + 1
        return Counter(t[start : start + 18])

    assert stain("Synaptophysin") == {"1": 7, "2": 5, "f1": 6}
    assert stain("EMA") == {"1": 4, "2": 13, "f1": 1}
    assert stain("Cytokeratin") == {"2": 18}
    assert "focal immunoreactivity was present in six cases" in mayo[5].get_text()
    assert "0.563" in mayo[5].get_text() and ",0.0001" in mayo[5].get_text()
    print(
        "Source hashes, links, public passages and stain counts checked. Inspect the original figures and table glyphs independently."
    )


if len(sys.argv) > 1:
    challenge(Path(sys.argv[1]))
print(
    "Ankle report reviewed. 44 additional checks, 24 references mapping to 23 works. Human review pending."
)
