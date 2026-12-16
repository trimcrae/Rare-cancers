"""Recalculate case and source comparisons from compact extractions or original files."""

import csv
import hashlib
import json
import re
import sys
from decimal import Decimal as D
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
DOI = "10.1159/000548238"
PMID = "41323055"
RECEIPT = json.loads((HERE / "sources.json").read_text())
LIMITS = ["25.3", "32", "38", "25", "35", "25", "10", "10"]
DOSES = [
    ["40", "40", "35", "40"],
    ["93.9", "96.2", "95.8", "94.4"],
    ["39.8", "40", "35", "40"],
    ["NR", "NR", "NR", "0.6"],
    ["20.4", "3.8", "3.2", "NR"],
    ["20.2", "20.9", "0.2", "6.6"],
    ["11.2", "10", "0.1", "2.5"],
    ["17.4", "2.2", "34.7", "NR"],
    ["9", "1.3", "17", "NR"],
    ["NR", "1.4", "0.06", "NR"],
    ["NR", "1", "0.03", "0.6"],
]


def read(name):
    with (HERE / f"{name}.csv").open(encoding="utf-8") as src:
        rows = list(csv.DictReader(src))
    assert all(None not in r and all(r.values()) for r in rows)
    return rows


def text(x):
    return " ".join("".join(x.itertext()).split())


def month(s):
    year, m = map(int, s.split("-"))
    assert 0 < m < 13
    return year * 12 + m


def offline():
    checks, coverage, passages, episodes = map(
        read, ["checks", "coverage", "passages", "episodes"]
    )
    assert [r["id"] for r in checks] == [f"localrt-{i:02}" for i in range(1, 34)]
    assert all(r["report"] == DOI and r["root"].startswith("localrt-") for r in checks)
    assert {r["status"] for r in checks} == {
        "unresolved",
        "conditional",
        "compatible",
        "conflict_as_printed",
    }
    assert [r["id"] for r in checks if r["status"] == "conflict_as_printed"] == [
        "localrt-23",
        "localrt-32",
    ]
    assert len(coverage) == 22 and all(
        r["record"] == "PMID:" + PMID and r["outcome"] in {"Unresolved", "Checked"}
        for r in coverage
    )
    assert {r["area"] for r in coverage} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert {int(r["ref"]) for r in passages if r["ref"].isdigit()} == set(range(1, 16))
    assert len(passages) == 25 and all(
        "sha256" in RECEIPT["items"][r["source_key"]] for r in passages
    )
    for r in passages:
        if r["source"].startswith("PMID:"):
            assert r["source"][5:] in RECEIPT["identifiers"]
    assert RECEIPT["identifiers"][PMID]["doi"] == DOI
    assert [int(r["course"]) for r in episodes] == [1, 2, 3, 4]
    assert [int(r["occasion"]) for r in episodes] == [1, 2, 2, 3]
    assert [r["gy"] for r in episodes] == DOSES[0]
    assert [int(r["fractions"]) for r in episodes] == [5] * 4
    totals = [0] * 3
    for r in episodes:
        parts = [int(r[k]) for k in ["complete", "smaller", "unknown"]]
        assert sum(parts) == len(r["size_mm"].split())
        totals = [a + b for a, b in zip(totals, parts)]
    assert totals == [6, 1, 1]
    assert [month(r["followup"]) - month(r["treated"]) for r in episodes[:3]] == [
        8,
        3,
        3,
    ]
    assert [
        month(s) - month("2021-05")
        for s in ["2023-08", "2023-09", "2025-03", "2025-10"]
    ] == [27, 28, 46, 53]
    assert [month(s) - month("2023-09") for s in ["2025-03", "2025-10"]] == [18, 25]
    largest = max(int(x) for r in episodes[1:3] for x in r["size_mm"].split())
    assert (largest - 6) * 100 / largest == 62.5
    assert D(60) / 25 == D("2.4") and D(40) / 5 == 8
    # Assumes three administrations per cycle, including the last two.
    assert [sum([a] * 4 + [b] * 2) * 3 for a, b in [(35, 30), (3000, 2600)]] == [
        600,
        51600,
    ]
    assert round(100 * 14 / 603, 2) == 2.32
    target = [D(d) * D(p) / 100 for d, p in zip(*DOSES[:2])]
    assert target == list(map(D, ["37.56", "38.48", "33.53", "37.76"]))
    assert all(a < D(b) for a, b in zip(target, DOSES[2]))
    margins = [
        (D(limit) - D(x), i, j)
        for i, (limit, row) in enumerate(zip(LIMITS, DOSES[3:]))
        for j, x in enumerate(row, 1)
        if x != "NR"
    ]
    assert len(margins) == 23 and min(margins) == (D("0.3"), 4, 3)
    print(
        "33 checks, 22 coverage entries, 25 source comparisons. Three occasions, four courses, eight targets. Six complete, one smaller, one lacks dated follow-up. 23 numerical organ entries below printed limits."
    )


def sources(root):
    def xml(k):
        return ET.parse(root / k)

    def data(k):
        return json.loads((root / k).read_text())

    count = 0
    for name, v in RECEIPT["items"].items():
        assert v["url"].startswith("https://") and v["checked"]
        if "error" in v:
            assert not v.get("sha256")
            continue
        b = (root / name).read_bytes()
        assert len(b) == v["bytes"] and hashlib.sha256(b).hexdigest() == v["sha256"], (
            name
        )
        count += 1
    print(count, "source hashes matched")
    paper = xml("PMC12659415")
    assert paper.findtext('.//article-id[@pub-id-type="doi"]') == DOI
    assert (
        len(paper.findall(".//fig")) == 3 and len(paper.findall(".//table-wrap")) == 1
    )
    assert len(paper.findall(".//media")) == 1
    assert "Case Report" in text(paper.find(".//article-title"))
    kw = [text(t).lower() for t in paper.findall(".//kwd")]
    assert len(kw) == 5 and "case report" not in kw
    keys = [t.text for t in xml("list").findall(".//{*}Key")]
    assert len(keys) == 8 and all(
        v.split("/")[-1] in [k.split("/")[-1] for k in keys]
        for v in [
            RECEIPT["items"][s]["url"]
            for s in ["paper", "supp", "Fig1", "Fig2", "Fig3"]
        ]
    )
    assert (root / "supp").read_bytes().startswith(b"%PDF")
    case = text(paper.find('.//sec[@id="s2"]'))
    for phrase in [
        "60 Gy in 25",
        "August 2020",
        "25-mm",
        "35 mg",
        "3,000 mg",
        "30 mg",
        "2,600 mg",
        "all three sites",
        "May 2021",
        "ki67 10%",
        "August 2023",
        "September 2023",
        "5 consecutive fractions of 8 Gy",
        "In May 2024",
        "complete response on irradiated sites",
        "ki67 40%",
        "12, 9, and 16 mm",
        "6 and 9 mm",
        "December 2024",
        "March 2025",
        "complete response of four",
        "6 mm vs. 16 mm",
        "10-mm nodule of the left",
        "40 Gy in 5 consecutive daily",
        "mild transient",
    ]:
        assert phrase in case, phrase
    assert "lung" not in case.lower() and "NR4A3" not in case
    disc = text(paper.find('.//sec[@id="s3"]'))
    for phrase in [
        "single experience of RT in metastatic EMC",
        "all irradiated sites achieved",
        "more than 4-year period",
        "candidate for further systemic",
    ]:
        assert phrase in disc
    cells = [[text(x) for x in row] for row in paper.findall(".//tr")][1:]
    assert [r[-4:] for r in cells] == DOSES
    assert [r[2] for r in cells[3:]] == ["<" + x + " Gy*" for x in LIMITS]
    guidance = xml("PMC9600677").find(".//table-wrap").findall(".//tr")
    assert text(guidance[1][2]) == "5 Fractions"
    five = {text(row[0]): text(row[4]) for row in guidance[2:] if len(row) > 4}
    assert "0.5 cm3" in five["Bowel Small"] and "0.1 cm3" in five["Bowel Large"]
    for org, limit in zip(
        [
            "Spinal Cord",
            "Cauda Equina",
            "Bowel Large",
            "Bowel Large",
            "Bowel Small",
            "Bowel Small",
            "Kidneys",
            "Kidneys",
        ],
        LIMITS,
    ):
        assert "< " + limit + " Gy" in five[org]
    refs = paper.findall(".//ref")
    pubmed = {
        a.findtext(".//PMID"): a
        for f in ["pm", "pm2", "pm3", "pm4", "pm5"]
        for a in xml(f).getroot()
    }
    assert len(refs) == 15 and set(pubmed) == set(RECEIPT["identifiers"])
    for ref in refs:
        p = ref.findtext('.//pub-id[@pub-id-type="pmid"]')
        if p:
            assert (
                ref.findtext('.//pub-id[@pub-id-type="doi"]').lower()
                == pubmed[p].findtext('.//ArticleId[@IdType="doi"]').lower()
            )
    assert "trabectedin" in data("jcr")["message"]["title"][0]
    assert "4th Edition" in (root / "who").read_text()
    assert "52 years" in text(pubmed["10366145"])
    assert "14 cases" in text(pubmed["7270148"]) and "603" in text(pubmed["7270148"])
    assert (
        "palliation and retarded progression of the metastatic disease were achieved in three"
        in text(pubmed["22678528"])
    )
    assert "brachytherapy" in text(xml("PMC9044308").find(".//abstract"))
    assert "osteosarcoma" in text(xml("PMC10676487").find(".//article-title")).lower()
    assert "24345066" in text(xml("PMC7563993").findall(".//ref")[58])
    assert "Extraskeletal myxoid chondrosarcoma2 (1.4)" in text(
        xml("PMC8848098").find(".//table-wrap")
    )
    assert not re.search(
        "extraskeletal|myxoid|chondrosarcoma",
        text(xml("PMC12199536").find(".//body")),
        re.IGNORECASE,
    )
    rows = xml("PMC4946242").findall(".//table-wrap")[1].findall(".//tr")
    assert [[text(r[i]) for i in (1, 4, 5)] for r in rows[2:5]] == [
        ["EMCS", "SD", "−1"],
        ["EMCS", "SD", "−27"],
        ["MCS", "PR", "−58"],
    ]
    assert (
        pubmed["31579002"].findtext(
            './/CommentsCorrections[@RefType="ErratumFor"]/PMID'
        )
        == "31331701"
    )
    assert not pubmed[PMID].findall(".//CommentsCorrections")
    assert [
        data(k)["protocolSection"]["statusModule"]["completionDateStruct"]["date"]
        for k in ["reg1", "reg2"]
    ] == ["2024-06-30", "2023-03-24"]
    trials = [s["protocolSection"] for s in data("registry")["studies"]]
    assert len(trials) == 23
    for n in ["NCT05836571", "NCT06239272"]:
        study = next(s for s in trials if s["identificationModule"]["nctId"] == n)
        assert any(
            "extraskeletal myxoid" in x.lower()
            for x in study["conditionsModule"]["conditions"]
        )
    assert (
        data("updates")["message"]["total-results"]
        == data("openalex")["cited_by_count"]
        == data("cross")["message"]["is-referenced-by-count"]
        == 0
    )
    assert data("opencites") == [] and not data("PubMedCiting")["linksets"][0].get(
        "linksetdbs"
    )
    assert (
        data("timonpost")["esearchresult"]["idlist"]
        == data("overlap")["esearchresult"]["idlist"]
        == [PMID]
    )
    assert set(data("emcrad")["esearchresult"]["idlist"]) == {
        PMID,
        "35665108",
        "35494187",
        "27819877",
    }
    from register import compare_fields

    compare_fields(root)


if __name__ == "__main__":
    offline()
    if len(sys.argv) > 1:
        sources(Path(sys.argv[1]))
