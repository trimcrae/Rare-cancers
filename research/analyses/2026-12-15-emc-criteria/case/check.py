"""Verify timing sensitivities, clinical links and age sources."""

import hashlib
import json
import sys
from datetime import date
from pathlib import Path

here = Path(__file__).resolve().parent
records = json.loads((here / "sources.json").read_text())
a = json.loads((here / "extract.json").read_text())
interim, final, cutoff = [
    date.fromisoformat(a[k]) for k in ("latest_interim_entry", "latest_entry", "cutoff")
]
assert (cutoff - interim).days == 423
assert (cutoff - interim.replace(year=interim.year + 1)).days == 58
assert (cutoff - final).days == 315
assert (cutoff - final.replace(year=final.year + 1)).days == -51
assert a["interim_histologies"][-1] == 3
assert sum(a["interim_histologies"]) == 50
assert sum(a["final_histologies"]) == 52
# The first eight named categories gained four people in total.
assert (
    sum(
        max(0, j - i)
        for i, j in zip(a["interim_histologies"][:-1], a["final_histologies"][:-1])
    )
    == 4
)
assert a["interim_histologies"][6] == a["final_histologies"][6] == 4
assert sum(a["off_trial"]) == 47
assert a["expansion_age_years"][0] - a["age_at_diagnosis"] - 1 == 9
assert a["expansion_age_years"][2] - a["upper_limit"] == 3
assert max(a["phase_I_ages"] + a["phase_II_ages"]) < 18 * 12
assert a["phase_II_ages"][0] < a["correlative_ages"][0]


def verify(raw):
    import pymupdf as pdf
    from lxml import etree as et

    def norm(s):
        return " ".join(s.replace("\u00ad", "").replace("–", "-").split())

    def read(f):
        return json.loads((raw / f).read_text())

    def page(f, n):
        with pdf.open(raw / f) as p:
            return norm(p[n - 1].get_text())

    def passage(f):
        return norm("".join(et.parse(raw / f).getroot().itertext()))

    for k, v in records.items():
        if "sha256" in v:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
    case = passage("case")
    for s in (
        "32-year-old woman",
        "Nine months later",
        "a month later",
        "discontinued after one year due to severe neurotoxicity",
        "stability for 16 months",
        "metastasis in the chest wall",
        "diagnosed as EMCS, featuring the novel EWSR1::NR4A2 fusion",
        "NCT03277924",
    ):
        assert s in case, s
    trial = passage("trial")
    for s in (
        "aged over 18 years",
        "April 18, 2019",
        "February 27, 2020",
        "5 (10%) of the 52 patients were still under treatment",
        "40 (77%) discontinued due to progression",
        "4 (7%) following patient decision",
        "3 (6%) due to toxicity",
        "grade 2 cystitis",
        "grade 4 psoriatic arthritis",
        "grade 3 peripheral ischemia",
    ):
        assert s in trial, s
    t = page("trial.pdf", 4)
    assert "Median age (range) (months) 38 (25-78) 43 (19-77)" in t
    assert "median age was 40 years (range, 20-78 years)" in page("main.pdf", 17)
    assert "Median age (range) (months) 40 (20-78) 39 (20-78) 37 (20-78)" in page(
        "main.pdf", 45
    )
    words = read("oa18")["abstract_inverted_index"]
    assert "median age 38y (25-78)" in " ".join(
        x for _, x in sorted((i, w) for w, z in words.items() for i in z)
    )
    meeting = norm(read("ss")["abstract"])
    for s in (
        "Nov 2017 to Dec 2018",
        "median age 45y (19-77)",
        "ECM in 4 (8%)",
        "other in 3 (6%)",
    ):
        assert s in meeting, s
    for abbr, number in zip(
        ["SS", "CCS", "SFT", "UPS", "ES", "AS", "ECM", "ASPS", "other"],
        a["interim_histologies"],
        strict=True,
    ):
        assert f"{abbr} in {number} (" in meeting
    labels = [
        "Synovial sarcoma",
        "Clear cell sarcoma",
        "Solitary fibrous tumor",
        "UPS",
        "Epithelioid sarcoma",
        "Angiosarcoma",
        "Extraskeletal myxoid chondrosarcoma",
        "Alveolar soft part sarcoma",
        "Epithelioid hemangioendothelioma",
    ]
    report = et.parse(raw / "trial")
    cells = {
        x[0].text.strip(): int(x[2].text.split()[0])
        for x in report.xpath("//table-wrap[1]//tr")[22:31]
    }
    assert [cells[name] for name in labels] == a["final_histologies"]
    for k, n in [
        ("protocol", 30),
        ("contract_11.pdf", 13),
        ("summary_8.pdf", 9),
        ("synopsis", 7),
    ]:
        assert "12-80" in page(k, n)
    assert (
        read("registry")["protocolSection"]["eligibilityModule"]["maximumAge"]
        == "80 Years"
    )
    assert "median age of 58y (42-83)" in read("abstract")["message"]["abstract"]
    c = {x["id"] for x in read("epcites")["citationList"]["citation"]}
    assert len(c) == 13 and c == {
        x["citingPaper"]["externalIds"]["PubMed"] for x in read("sem")["data"]
    }
    d = c | set(read("pub")["esearchresult"]["idlist"])
    papers = et.parse(raw / "papers")
    assert len(d) == 19 and d == set(papers.xpath("//MedlineCitation/PMID/text()"))
    for doi, token in [
        ("10.1016/j.humpath.2025.105719", "EWSR1::NR4A2"),
        ("10.1007/s00428-025-04352-7", "HSPA8::NR4A2"),
        ("10.1111/his.70131", "FUS::NR4A2"),
    ]:
        matches = papers.xpath("//PubmedArticle[.//ArticleId=$doi]//Abstract", doi=doi)
        assert matches and token in "".join(matches[0].itertext())
    for k in range(3):
        assert read("update" + str(k))["message"]["total-results"] == 0
    assert read("pubtrial")["esearchresult"]["count"] == "0"


if __name__ == "__main__":
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    print("Timing, group counts and age checks passed")
