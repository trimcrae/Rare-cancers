import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as E

here = Path(__file__).resolve().parent


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def pmdata(f):
    for a in E.parse(f).findall("PubmedArticle"):
        z = {
            r.get("IdType"): norm(r)
            for r in a.findall("./PubmedData/ArticleIdList/ArticleId")
        }
        assert z["pubmed"] == a.findtext("./MedlineCitation/PMID")
        yield {
            "pmid": z["pubmed"],
            "pmcid": z.get("pmc", ""),
            "doi": z.get("doi", "").lower(),
            "title": norm(a.find(".//ArticleTitle")),
            "year": norm(a.find(".//PubDate/Year"))
            or norm(a.find(".//PubDate/MedlineDate"))[:4],
        }


def verify(raw):
    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    return book


cases = {
    "18827568": "10.1097/cad.0b013e328312c0e5",
    "22761648": "10.1371/journal.pone.0032458",
    "23053256": "10.1007/s00280-012-1968-x",
    "29238848": "10.1007/s00223-017-0372-2",
}
checks = read("checks.csv")
coverage = read("coverage.csv")
passages = read("passages.csv")
assert [r["id"] for r in checks] == [f"ifos-{i:02}" for i in range(1, 24)]
assert {r["report"] for r in checks} == set(cases.values())
for pid in cases:
    rows = [r for r in coverage if r["record"] == "PMID:" + pid]
    assert {r["area"] for r in rows} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert "Unresolved" in {r["outcome"] for r in rows}
assert len(coverage) == 33 and len(passages) == 37
assert len({(p["source"], p["citing"]) for p in passages}) == len(passages)
assert all(c["root"].startswith("ifos-") for c in checks)
assert all((c["stream"] == "secondary") == (c["root"] == "ifos-design") for c in checks)
assert {c["root"] for c in checks if c["status"] == "conflict_as_printed"} == {
    "ifos-size",
    "ifos-panel",
}
metadata = json.loads((here / "sources.json").read_text())
for p in passages:
    for k in ("source", "citing"):
        assert p[k].split(":", 1)[1] in metadata["identifiers"]
assert {r["source"] for r in passages} == {
    "PMID:18827568",
    "PMID:23053256",
    "PMID:22761648",
    "PMID:29238848",
}

# Verify rates and two competing denominator readings.
assert 1 + 6 + 3 == 10 and (100 * 1 / 10, 100 * 6 / 10, 100 * 7 / 10) == (10, 60, 70)
assert round(100 / 9) == 11 and not any(round(100 * i / 49) == 60 for i in range(50))
assert 18 + 28 == 46 and 9 + 15 == 24 and 46 + 24 == 70
assert 34 + 36 + 26 == 96
base = [189, 215, 229, 231]
last = [2165, 2130, 1139, 1501]
ratios = [b / a for a, b in zip(base, last)]
folds = [11.5, 9.9, 5, 6.5]
assert [round(r, 1) for r in ratios] == folds and min(ratios) > 1
target = [13.8, 56.7, 43.4]
assert [round(100 * (1 - r / ratios[0]), 1) for r in ratios[1:]] == [13.5, 56.6, 43.3]


# Show joint feasibility allowing ordinary rounding of volume means to 1 mm³
# and inhibition percentages to 0.1 percentage point. Restrict the
# unobserved folds to values also consistent with the displayed fold row.
def plausible():
    for i in range(11451, 11550):
        control = i / 1000
        if not (2164.5 / 189.5 < control < 2165.5 / 188.5):
            continue
        if all(
            max(
                (last[j] - 0.5) / (base[j] + 0.5),
                folds[j] - 0.05,
                control * (1 - (rate + 0.05) / 100),
            )
            < min(
                (last[j] + 0.5) / (base[j] - 0.5),
                folds[j] + 0.05,
                control * (1 - (rate - 0.05) / 100),
            )
            for j, rate in enumerate(target, start=1)
        ):
            return True
    return False


assert plausible()
print(
    "23 checks, 33 coverage entries, 37 passage records. Arithmetic and scope verified."
)


def replay(raw):
    verify(raw)

    def data(k):
        return json.loads((raw / k).read_text())

    def xml(k):
        return E.parse(raw / k)

    for k in ["updates0", "updates1", "rev", "contextrev"]:
        assert data(k)["message"]["total-results"] == 0
    papers = {
        r["pmid"]: r for k in ["pm", "meta", "potential"] for r in pmdata(raw / k)
    }
    articles = {
        r.findtext("./MedlineCitation/PMID"): r
        for k in ["pm", "meta", "potential", "ctpubs"]
        for r in xml(k).findall("PubmedArticle")
    }
    for pid, doi in cases.items():
        assert papers[pid]["doi"] == doi
        assert not articles[pid].findall(".//CommentsCorrections[@RefType='ErratumIn']")

    def abstract(pid):
        return norm(articles[pid].find(".//Abstract"))

    orig = abstract("18827568")
    assert (
        "rapamycin in combination with cyclophosphamide" in orig
        and "extra" not in orig.lower().replace("extraordinary", "")
        and "ifosfamide" not in orig.lower()
    )
    assert "Bone Neoplasms" in norm(articles["18827568"].find(".//MeshHeadingList"))

    def authors(pid):
        return {norm(e) for e in articles[pid].findall(".//Author/LastName")}

    assert len(authors("18827568") & authors("23053256")) == 3
    later = abstract("23053256")
    for s in [
        "Ten consecutive",
        "2007 and 2012",
        "49 (range 28-68)",
        "22.5 months",
        "21.7 months",
        "One (10 %) objective response",
        "six (60 %)",
        "Three patients",
        "13.4 months (range 3-30.3)",
        "No significant adverse events",
        "70 %",
    ]:
        assert s in later, s
    assert "Forty-nine eligible patients" in abstract("22525224")
    assert (
        "myxoid chondrosarcoma"
        in (raw / "klin").read_text().split('id="ref-CR5"')[1].split("</li>")[0]
    )
    assert any(
        r["citingPaper"]["externalIds"].get("PubMed") == "23053256"
        and "partial response for 25 months" in str(r["contexts"])
        and "[5]" in str(r["contexts"])
        for r in data("s2context")["data"]
    )
    assert (raw / "s3pdf").read_bytes() == (raw / "plospdf").read_bytes()
    for k in ["PMC3384598", "plosxml"]:
        z = xml(k)
        text = norm(z.find(".//body")).lower()
        assert "rapamycin and cyclophosphamide" in text
        assert text.count("myxoid") == 1 and all(
            t not in text for t in ("ifosfamide", "nr4a3", "extraskeletal")
        )
        assert "Merimsky" in norm(z.find(".//ref[@id='pone.0032458-Merimsky1']"))
        assert (
            len(z.findall(".//fig")) == 5
            and len(z.findall(".//supplementary-material")) == 2
        )
        table = [
            [norm(c).split(" ")[0] for c in r.findall("td")[1:]]
            for r in z.findall(".//table-wrap//tbody/tr")
        ]
        assert [[float(v) for v in r if v != "-"] for r in table] == [
            base,
            last,
            folds,
            target,
        ]
        assert (
            "kaplan-meier plots" in text
            and "(figure 5b)" in text
            and "kaplan meyer" in text
        )
    review = xml("PMC5805807")
    phrase = "series of 49 recurrent unresectable chondrosarcomas"
    assert (
        phrase in norm(review.find(".//body"))
        and phrase in (raw / "contextref").read_text()
    )
    assert "23053256" in norm(review.find(".//ref[@id='CR136']"))
    assert "22761648" in norm(review.find(".//ref[@id='CR137']"))
    ids = {k for k in ("NCT02066285", "NCT02821507", "NCT02008019")}
    tr = [
        [norm(c) for c in r.findall("td")]
        for r in review.findall(".//table-wrap[@id='Tab3']//tbody/tr")
    ]
    assert {r[1]: r[-2] for r in tr if r[1] in ids} == {
        "NCT02066285": "70",
        "NCT02821507": "105",
        "NCT02008019": "57",
    }
    for key, count, kind in [
        ("ct2", 57, "ESTIMATED"),
        ("ct3", 70, "ACTUAL"),
        ("ct4", 96, "ACTUAL"),
    ]:
        reg = data(key)["protocolSection"]
        assert reg["identificationModule"]["nctId"] in ids
        assert reg["designModule"]["enrollmentInfo"] == {"count": count, "type": kind}
    design = data("ct4")["protocolSection"]["descriptionModule"]["detailedDescription"]
    assert (
        "total 46 patients" in design
        and "total 24 patients" in design
        and "RECIST" in design
        and "Choi" in design
    )
    assert "26 patients entered" in abstract("31331701") and "23 met" in abstract(
        "31331701"
    )
    assert "advanced CS" in norm(xml("PMC4131227").find(".//table-wrap[@id='T3']"))
    assert "Lymphopenia observed in 50%" in norm(xml("PMC9139258").find(".//body"))
    for pid, claim in [
        ("30578023", "36 were enrolled"),
        ("32066540", "34 patients were enrolled"),
        ("31331701", "26 patients entered"),
    ]:
        assert "NCT02066285" in abstract(pid) and claim in abstract(pid)
    walter = xml("PMC10177611")
    for number, pid, phrase in [
        (43, "29238848", "seed and soil"),
        (74, "23053256", "10 recurrent unresectable chondrosarcomas"),
    ]:
        key = f"B{number}-cancers-15-02556"
        assert pid in norm(walter.find(f".//ref[@id='{key}']"))
        assert any(
            p.find(f".//xref[@rid='{key}']") is not None and phrase in norm(p)
            for p in walter.findall(".//p")
        )
    contexts = [r for k in ("links3", "links4") for r in data(k)["data"]]
    assert len({r["citingPaper"]["paperId"] for r in contexts}) == 153
    assert not any(
        re.search(
            r"sirolimus|rapamycin|49 recurrent|Bernstein|cyclophosphamide",
            str(r["contexts"]),
            re.IGNORECASE,
        )
        for r in contexts
    )
    edges = set()
    for r in data("cit1")["results"]:
        edges.add(
            "PMID:" + r["ids"]["pmid"].split("/")[-1]
            if r["ids"].get("pmid")
            else "DOI:" + r["doi"].split("doi.org/")[1].lower()
        )
    assert len(edges) == 21 and edges == {
        r["citing"] for r in passages if r["source"] == "PMID:18827568"
    }
    assert len(data("links3")["data"]) + len(data("links4")["data"]) == 153
    print(
        "Cached source hashes and selected passages verified. Figures require visual review."
    )


if len(sys.argv) > 1:
    replay(Path(sys.argv[1]))
