"""Verify the expansion denominators, overlap bounds and bibliographic comparisons."""

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
receipts = json.loads((here / "sources.json").read_text())["records"]


def intersect(n, *counts):
    # Reachable overlap sizes of sets of the given sizes in a universe of size n.
    answers = {n}
    for group in counts:
        answers = {
            both
            for prev in answers
            for both in range(min(prev, group) + 1)
            if prev + group - both <= n
        }
    return answers


def arithmetic():
    # Half-open interval for nearest whole percent, with ties rounded up.
    def rounds_to(x, n, pct):
        return (2 * pct - 1) * n <= 200 * x < (2 * pct + 1) * n

    groups = [(2, 9), (18, 82), (2, 9)]
    assert sum(x for x, _ in groups) == 22
    assert [n for n in range(18, 25) if rounds_to(18, n, 82)] == [22]
    assert all(rounds_to(x, 22, pct) for x, pct in groups)
    assert intersect(24, 13, 23) == {12, 13}
    assert {23 - 6 - naive for naive in intersect(24, 13, 23)} == {4, 5}
    assert intersect(24, 2, 22) == {0, 1, 2}
    assert intersect(23, 2, 6) == {0, 1, 2}
    assert min(intersect(24, 18, 22)) == 16
    assert min(intersect(24, 16, 22)) == 14
    assert intersect(24, 16, 18) == set(range(10, 17))
    assert intersect(24, 16, 18, 22) == set(range(8, 17))
    assert intersect(23, 16, 18) == set(range(11, 17))
    assert intersect(23, 16, 18, 21) == set(range(9, 17))
    print(
        "22 classified responses. At least 4 of 17 previously treated. At least 8 in triple overlap."
    )


def verify(raw):
    from lxml import etree as et

    for name, rec in receipts.items():
        if "sha256" in rec:
            data = (raw / name).read_bytes()
            assert len(data) == rec["bytes"]
            assert hashlib.sha256(data).hexdigest() == rec["sha256"], name

    def j(k):
        return json.loads((raw / k).read_text())

    def pages(k):
        return [
            " ".join(x.split())
            for x in subprocess.check_output(
                [
                    "pdftotext",
                    *(["-layout"] if k.endswith(".pdf") else []),
                    str(raw / k),
                    "-",
                ]
            )
            .decode()
            .split("\f")
        ]

    a = j("source")["message"]
    b = " ".join(re.sub("<[^>]+>", " ", a["abstract"]).split())
    for phrase in [
        "Twenty-four pts were accrued",
        "Thirteen (54%) pts were treatment naïve and 22 (92%) pts had metastatic disease",
        "among the 23 evaluable pts",
        "16/23 pts free of progression",
        "Two (9%) pts achieved a RECIST 1.1 partial response while 18 (82%) and 2 pts (9%)",
        "Pts (6/23) previously treated with antiangiogenic",
        "stable disease and progresion as the best response",
        "7mos vs 13 mos, p = 0.11",
        "28 mos vs NR, p = 0.038",
        "upfront lines",
    ]:
        assert phrase in b, phrase
    assert "Choi" not in b
    prot = pages("contract_8.pdf")
    for page, phrase in [
        (30, "even if not previously treated"),
        (31, "Previous therapy with antiangiogenics is allowed"),
        (50, "Choi/RECIST criteria"),
        (61, "response according to Choi criteria"),
        (62, "response evaluable subjects"),
        (65, "Radiologically evaluable population"),
        (65, "at least one dose of nivolumab"),
    ]:
        assert phrase in prot[page - 1], (page, phrase)
    assert "Choi" not in prot[61]
    # Reconcile the bibliographic records.
    emc = a["DOI"].lower()
    ss = j("ss")
    pozas = j("pozref")
    cross = j("pozcr")["message"]
    assert ss["title"] == a["title"][0]
    assert len(ss["citations"]) == 2
    assert any(c["title"] == pozas["citingPaperInfo"]["title"] for c in ss["citations"])
    assert len(pozas["data"]) == 150
    assert any(
        q["citedPaper"]["paperId"] == ss["paperId"]
        and q["citedPaper"]["externalIds"]["DOI"].lower() == emc
        for q in pozas["data"]
    )
    assert emc in [q.get("DOI", "").lower() for q in j("gercr")["message"]["reference"]]
    assert j("oa")["id"] not in j("oapoz")["referenced_works"]
    xml = et.parse(str(raw / "pozas"))
    assert len(xml.findall(".//ref")) == len(cross["reference"]) == 151
    dois = {d.lower() for d in xml.xpath('//ref//pub-id[@pub-id-type="doi"]/text()')}
    assert len(dois) == 148
    assert dois == {r["DOI"].lower() for r in cross["reference"] if "DOI" in r}
    assert emc not in dois
    printed = pages("pozpdf")
    for ref, doi, page in [
        ("0095", "10.1200/jco.2025.43.16_suppl.11514", 11),
        ("0142", "10.1200/jco.2024.42.16_suppl.11513", 13),
    ]:
        assert (
            xml.xpath(f'//ref[@id="cit{ref}"]//pub-id[@pub-id-type="doi"]/text()')[
                0
            ].lower()
            == doi
        )
        assert doi in "".join(printed[page - 1].lower().split())
    assert emc not in "".join("".join(printed).lower().split())
    assert (
        len(xml.xpath('//tr[contains(., "NCT05836571") and contains(., "EMC")]')) == 1
    )
    n = j("nct")
    assert (
        n["hasResults"] is False
        and "extraskeletal myxoid chondrosarcoma"
        in n["protocolSection"]["eligibilityModule"]["eligibilityCriteria"]
    )
    assert n["protocolSection"]["designModule"]["enrollmentInfo"] == {
        "count": 66,
        "type": "ESTIMATED",
    }
    ar = j("ar")["response"]
    assert len(ar["results"]["result"]) == ar["header"]["total"]["$"] == 27
    assert (
        sum(
            emc in str(k["metadata"]["oaf:entity"]["oaf:result"].get("pid", "")).lower()
            for k in ar["results"]["result"]
        )
        == 1
    )
    assert j("cn")["meta"]["total"] == 0 and j("fig") == []
    hits = j("epnew")
    assert len(hits["resultList"]["result"]) == hits["hitCount"] == 22
    found = []
    for paper in hits["resultList"]["result"]:
        key = paper["pmcid"]
        body = xml if key == "PMC13367083" else et.parse(str(raw / key))
        s = " ".join(" ".join(body.getroot().itertext()).lower().split())
        assert emc not in s
        if key in {"PMC12416487", "PMC13203055"}:
            assert (
                "nivolumab and sunitinib combination in advanced soft tissue sarcomas"
                in s
            )
        if key == "PMC12404982":
            assert (
                "10.1200/jco.2021.39.15_suppl.11513" in s
                and "activity of sunitinib in extraskeletal myxoid" in s
            )
        if re.search(r"\bemc\b|extraskeletal myxoid|11513", s):
            found.append(key)
    assert sorted(found) == ["PMC12404982", "PMC12416487", "PMC13203055", "PMC13367083"]
    print("Protocol, abstract, bibliographic checks and 22 full texts verified.")


if __name__ == "__main__":
    arithmetic()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
