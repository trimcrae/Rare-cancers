"""Check the Pollack trial and secondary descriptions using saved fields or source files."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent
doi = "10.1001/jamaoncol.2020.3689"
asco = "10.1200/jco.2019.37.15_suppl.11009"


def clean(s):
    return " ".join(s.split())


def body(n):
    return clean(" ".join(n.itertext()))


def verify_report():
    x = json.loads((BASE / "counts.json").read_text())
    n = sum(x["phase_sizes"])
    assert n == 37
    assert x["partial"] == [0, 3, 4]
    assert sum(x["partial"]) == 7
    assert n - sum(x["partial"]) - x["stable"] - x["progressive"] - x["unassessed"] == 0
    assert x["stable"] + sum(x["partial"]) == x["pfs_events"] == 29

    def rounded_counts(percent, n):
        return [
            i
            for i in range(n + 1)
            if (2 * percent - 1) * n <= 200 * i < (2 * percent + 1) * n
        ]

    assert rounded_counts(78, n) == [29]
    assert rounded_counts(13, 31) == [4] and rounded_counts(19, 37) == [7]
    assert rounded_counts(22, n) == [8] and rounded_counts(59, n) == [22]
    assert rounded_counts(81, n) == [30]
    assert x["time_subsets"] == [5, 5] and x["partial"][2] < x["time_subsets"][0] < sum(
        x["partial"]
    )
    assert (
        x["journal_pfs_months"]
        == x["asco_pfs_months"]
        == x["registry_pfs_months"]
        == 8.1
    )
    assert x["review_table_pfs_months"] == 7.8 and x["os_months"] == 27.6
    assert x["emc_in_37"] == 1
    max_pr = x["partial"][2] + (35 - x["phase_sizes"][2]) + x["unassessed"]
    assert max_pr == 9 and max_pr < 10
    assert x["phase_sizes"][2] == 31
    assert x["review_prose_complete_pct"] == 78 > x["review_table_overall_pct"] == 22
    rows = list(csv.DictReader((BASE / "screen.csv").open()))
    assert len(rows) == len({r["pmcid"] for r in rows})
    assert sum("Husain" in r["routes"] for r in rows) == 5
    assert {r["pmcid"] for r in rows if r["literal_78_cr"] == "1"} == {"PMC10166169"}
    print(
        len(rows),
        "distinct reports screened. Zero complete responses among 37 across diagnoses.",
    )


def getscreen(raw):
    from lxml import etree

    key = defaultdict(set)
    for src, label in [("cita", "Pollack"), ("cite5", "Husain")]:
        for node in etree.parse(raw / src).xpath(
            '//PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]'
        ):
            key[node.text].add(label)
    for src, label in [("ep1", "author"), ("cmp2", "identifiers")]:
        obj = json.loads((raw / src).read_text())
        assert len(obj["resultList"]["result"]) == obj["hitCount"]
        for row in obj["resultList"]["result"]:
            if row.get("pmcid"):
                key[row["pmcid"]].add(label)
    del key["PMC7489365"]
    for pmcid, routes in sorted(key.items()):
        if (raw / pmcid).exists():
            text = body(etree.parse(raw / pmcid).find(".//body"))
            src = pmcid
        else:
            src = pmcid + "pdf"
            text = clean(
                subprocess.check_output(["pdftotext", str(raw / src), "-"], text=True)
            )
        assert len(text) > 400
        yield [
            pmcid,
            src,
            "+".join(sorted(routes)),
            str(int("NCT02888665" in text)),
            str(
                int(
                    bool(
                        re.search(
                            r"NR4A3|extraskeletal myxoid|extra.?skeletal.{1,10}chondrosarcoma",
                            text,
                            re.IGNORECASE,
                        )
                    )
                )
            ),
            str(
                int(
                    bool(
                        re.search(
                            r"78\s*%\s+complete response rate", text, re.IGNORECASE
                        )
                    )
                )
            ),
        ]


def verify_sources(raw):
    from lxml import etree

    docs = json.loads((BASE / "sources.json").read_text())
    for name, d in docs.items():
        if "sha256" in d:
            b = (raw / name).read_bytes()
            assert (
                hashlib.sha256(b).hexdigest() == d["sha256"] and len(b) == d["bytes"]
            ), name

    def f(k):
        return json.loads((raw / k).read_text())

    def pdf(k):
        return [
            clean(s)
            for s in subprocess.check_output(
                ["pdftotext", "-layout", str(raw / k), "-"], text=True
            ).split("\f")
        ]

    def xml(k):
        return etree.parse(raw / k)

    assert list(getscreen(raw)) == list(csv.reader((BASE / "screen.csv").open()))[1:]
    for q, m, n in [("cl", "cita", 98), ("rcl", "cite5", 5)]:
        hits = f(q)["linksets"][0]["linksetdbs"][0]["links"]
        assert len(hits) == n
        assert set(hits) == set(xml(m).xpath("//MedlineCitation/PMID/text()"))
    for k in ["corr", "sero"]:
        assert f(k)["message"]["total-results"] == 0
    for k in ["36905579", "32910151"]:
        [paper] = xml("meta").xpath(f'//PubmedArticle[MedlineCitation/PMID="{k}"]')
        assert not paper.xpath('.//CommentsCorrections[@RefType="ErratumIn"]')
    assert f("qc0")["esearchresult"]["idlist"] == ["36905579"]
    assert set(f("qc1")["esearchresult"]["idlist"]) == {"33507214", "32910151"}
    assert f("pmccorr")["esearchresult"]["idlist"] == ["10166169"]
    assert (
        f("dc")["meta"]["total"] == 0 and "No items found" in (raw / "geo").read_text()
    )
    rev = xml("PMC10166169")
    assert "10.1093/oncolo/oyad052" in rev.xpath("//article-id/text()")
    [row] = rev.xpath('//p[contains(.,"78% complete response rate")]')
    assert row.xpath(".//xref/@rid")[0] == "CIT0055"
    assert "A randomized phase I/II trial ( NCT02888665 )" in body(row)
    assert (
        "78% complete response rate with a median OS that has not been reached"
        in body(row)
    )
    assert doi in body(rev.find('.//ref[@id="CIT0055"]'))
    assert asco in body(rev.find('.//ref[@id="CIT0063"]'))
    [line] = rev.xpath('//tr[contains(.,"Doxorubicin/pemrolizumab")]')
    assert line.xpath(".//xref/@rid") == ["CIT0055", "CIT0063"]
    assert "22 7.8 uLMS" in body(line)
    pages = pdf("review.pdf")
    assert (
        "e235" in pages[2]
        and "NCT02888665" in pages[2]
        and "yielded a 78%" in pages[2]
        and "complete response rate" in pages[2]
    )
    assert "e237" in pages[4] and "Doxorubicin/pemrolizumab55,63 22 7.8" in pages[4]
    paper = xml("p")
    assert doi in paper.xpath("//article-id/text()")
    table = body(paper.xpath("//table-wrap")[0])
    assert (
        "Not evaluable 1 (3) Partial response 7 (19) Progressive disease 7 (19) Stable disease 22 (59)"
        in table
    )
    assert "Extraskeletal myxoid chondrosarcoma 1" in table
    for s in [
        "confirmed PRs were seen in 7 of 37 patients",
        "4 in the phase 2 cohort (13%) and 3 in the 75 mg/m 2 phase 1 cohort",
        "29 of 37 patients (78.4%) having had an event",
        "Median PFS was 8.1",
        "Median OS was 27.6",
        "Three patients with chondrosarcoma had tumor regression",
        "Two patients had unconfirmed PRs",
    ]:
        assert s in body(paper.find(".//body")), s
    data = f("ab")["message"]
    assert data["DOI"].lower() == asco
    for s in [
        "NCT02888665",
        "22% , including phase I patients",
        "59% of patients had stable disease",
        "disease control rate = 81%",
        "8.1 mo",
    ]:
        assert s in data["abstract"], s
    assert not re.search(r"78%|7\.8", data["abstract"])
    registry = f("reg")
    assert (
        registry["protocolSection"]["designModule"]["designInfo"]["interventionModel"]
        == "SINGLE_GROUP"
    )
    outcomes = registry["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"]
    assert [
        int(m["numSubjects"])
        for m in registry["resultsSection"]["participantFlowModule"]["periods"][0][
            "milestones"
        ][0]["achievements"]
    ] == [3, 3, 31]
    assert [
        int(measure["denoms"][0]["counts"][0]["value"]) for measure in outcomes[1:]
    ] == [31, 5, 37, 37, 5]
    assert [
        float(measure["classes"][0]["categories"][0]["measurements"][0]["value"])
        for measure in outcomes[1:]
    ] == [13, 247, 8.1, 27.6, 152.2]
    assert all(
        "Only 5 appropriate" in outcomes[i]["populationDescription"] for i in [2, 5]
    )
    assert "confirmed" in outcomes[1]["description"]
    prot = pdf("pr")
    assert (
        "for example chondrosarcoma" in prot[18]
        and "additional patients will be treated in their place" in prot[34]
    )
    assert (
        "of the chest, abdomen and pelvis at each imaging visit" in prot[45]
        and "10 responses are seen out of the 35" in prot[59]
    )
    assert (
        "chondrosarcoma"
        in f("reg2")["protocolSection"]["eligibilityModule"]["eligibilityCriteria"]
    )
    other = f("reg2")["resultsSection"]["baselineCharacteristicsModule"]["measures"][7]
    assert other["title"] == "Histology" and "chondrosarcoma" not in str(other).lower()
    assert (
        sum(
            int(k["measurements"][0]["value"])
            for k in other["classes"][0]["categories"]
        )
        == 30
    )
    for i in (4, 7, 10, 13, 16):
        meta = f(f"fig{i}")["files"][0]
        assert (
            hashlib.md5((raw / f"fig{i}f0").read_bytes()).hexdigest()
            == meta["computed_md5"]
        )
    assert "chondrosarcoma" in " ".join(pdf("fig7f0")).lower()
    assert "Extraskeletal myxoid chondrosarcoma -Nivolumab" in body(
        xml("PMC9853527").xpath("//table-wrap")[0]
    )
    assert "extraskeletal myxoid chondrosarcoma ( n =1) were included" in body(
        xml("PMC12362722").find(".//body")
    )
    print(
        "Trial reports, PDF, registry, reference links, correction records and screening checks passed."
    )


if __name__ == "__main__":
    verify_report()
    if len(sys.argv) > 1:
        verify_sources(Path(sys.argv[1]))
