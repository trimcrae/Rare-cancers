"""Replay the calendar and mixed subgroup challenges. No individual identifiers."""

import csv
import json
import sys
from datetime import date, timedelta
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import erfc, isclose, sqrt
from pathlib import Path

from scipy.stats import CensoredData, logrank

here = Path(__file__).resolve().parent


def read(key):
    with (here / (key + ".csv")).open() as f:
        return list(csv.DictReader(f))


def parse(p):
    return json.loads(p.read_text())


def ordered(endpoint):
    return sorted(
        (float(r[endpoint + "_months"]), int(r[endpoint + "_event"]), r["arm"])
        for r in read("survival")
    )


def check_endpoint(endpoint):
    obs = ordered(endpoint)
    assert len(obs) == len({t for t, e, a in obs}) == 8
    cset = {i for i, (_, _, a) in enumerate(obs) if a == "B"}
    assert len(cset) == 3

    def test(controls, weight=0):
        score = variance = 0
        for i, (_, event, _) in enumerate(obs):
            if not event:
                continue
            risk = len(obs) - i
            frac = Fraction(sum(k >= i for k in controls), risk)
            w = risk**weight
            score += w * ((i in controls) - frac)
            variance += w * w * frac * (1 - frac)
        return score * score / variance if variance else 0

    def matrix(arm):
        return CensoredData(
            **{
                field: [t for t, e, a in obs if a == arm and e == flag]
                for field, flag in [("uncensored", 1), ("right", 0)]
            }
        )

    def median(arm):
        same = [(t, e) for t, e, a in obs if a == arm]
        left = len(same)
        height = Fraction(1)
        for t, e in same:
            height *= Fraction(left - e, left)
            left -= 1
            if height <= Fraction(1, 2):
                return t

    stat = test(cset)
    p = erfc(sqrt(stat / 2))
    std = logrank(matrix("T"), matrix("B"))
    assert isclose(p, std.pvalue, abs_tol=1e-10)
    assert isclose(stat, std.statistic**2, abs_tol=1e-10)
    splits = [test(row) for row in combinations(range(8), 3)]
    assert len(splits) == 56
    count = sum(x >= stat for x in splits)
    medians = median("T"), median("B")
    assert (medians, round(p, 5), count) == {
        "os": ((26.4, 6.4), 0.13833, 8),
        "pfs": ((12.5, 1), 0.01699, 2),
    }[endpoint]
    print(
        endpoint,
        medians,
        "two-sided ordinary log-rank",
        round(p, 6),
        "splits",
        count,
        "of",
        len(splits),
        "risk-weighted log-rank",
        round(erfc(sqrt(test(cset, 1) / 2)), 6),
    )


def offline():
    rows = read("checks")
    assert [r["id"] for r in rows] == [f"italian-{i:02}" for i in range(1, 47)]
    assert all(all(row.values()) for row in rows)
    for i, row in enumerate(rows, 1):
        assert row["report"] == (
            "10.4172/clinical-practice.1000433"
            if i <= 37
            else "10.1007/s00432-025-06316-5"
        )
    coverage = read("coverage")
    assert {r["area"] for r in coverage if r["record"] == rows[0]["report"]} == {
        "text",
        "results",
        "linked sources",
        "tables",
        "figures",
        "supplements",
    }
    assert all(r["record"] in (rows[0]["report"], "PMID:41055792") for r in coverage)
    assert list(range(1, 37)) == [int(r["ref"]) for r in read("references")]
    log = parse(here / "sources.json")
    assert all(r["key"] in log["items"] for r in read("passages"))
    assert all(
        r["url"].startswith("https://") and (r.get("checked") or r.get("utc"))
        for r in log["items"].values()
    )
    assert 5 * 28 == 140 and 25 * 3 == 75 and 21 / 28 == 0.75
    assert [13 * 3, 8 * 4, 8 * 4, 10 * 3] == [39, 32, 32, 30]
    assert [round(100 * (1 - n / 21), 1) for n in (12, 2)] == [42.9, 90.5]
    assert round(100 * (21 / 17 - 1), 1) == 23.5

    def month(y, m, add=0):
        return y * 12 + m - 1 + add

    assert month(2016, 3, 28) == month(2018, 7) == month(2015, 2, 41)
    assert month(2014, 11, 41) == month(2018, 4)
    assert month(2017, 5) - month(2016, 3) == 14
    for n, y, m in ((15, 2017, 5), (30, 2018, 7)):
        assert date(2016, 3, 31) + timedelta(days=28 * n) <= date(y, m, 31)
    assert [
        round(100 * a / b, 1)
        for a, b in [(14, 603), (6, 13), (9, 16), (11, 23), (9, 10), (40, 83), (35, 76)]
    ] == [2.3, 46.2, 56.2, 47.8, 90, 48.2, 46.1]
    # Ordinary clinical half-up rounding of 9/16 is 56.3%.
    assert (9 * 1000 * 2 // 16 + 1) // 2 == 563
    assert [r["diagnosis"] for r in read("survival") if r["arm"] == "B"] == ["MCS"] * 3
    for endpoint in ["os", "pfs"]:
        check_endpoint(endpoint)


def raw_check(raw):
    import pymupdf
    from lxml import etree as et
    from lxml import html

    log = parse(here / "sources.json")
    n = 0
    for k, r in log["items"].items():
        if "sha256" in r:
            assert sha256((raw / k).read_bytes()).hexdigest() == r["sha256"], k
            n += 1

    def norm(e):
        return " ".join("".join(e.itertext()).split())

    def pdftext(doc, i):
        return " ".join(doc[i - 1].get_text().split())

    def doc(key):
        return pymupdf.open(raw / key, filetype="pdf")

    pdf = doc("pdf")
    assert len(pdf) == 9 and pdf.embfile_count() == 0
    assert [len(p.get_images()) for p in pdf][1:] == [1, 2, 2, 1, 0, 0, 0, 0]
    for i, s in [
        (1, "50%-90%"),
        (1, "41 months"),
        (1, "genetics [9,22]"),
        (2, "February 2015"),
        (2, "7x12x17"),
        (2, "March 2016"),
        (2, "20x10x21"),
        (2, "12x5x10"),
        (3, "2x1.5"),
        (3, "15 cycles"),
        (3, "13x9x21"),
        (3, "lung nodules"),
        (4, "30 cycles"),
        (5, "117 EMC cases"),
        (6, "22 patients"),
        (7, "we confirmed"),
        (8, "Cancer. 3,"),
        (8, "23 patients"),
        (9, "S0360-3016"),
    ]:
        assert s in pdftext(pdf, i), (i, s)
    h = html.parse(str(raw / "html"))
    assert any(
        "supported by immunohistochemistry and genetics that" in norm(p)
        for p in h.xpath("//p")
    )
    assert not h.xpath('//a[contains(@href,"supplement")]')
    assert len([s for s in h.xpath("//img/@src") if "15-SII-953-g" in s]) == 6
    assert [r["key"] for r in parse(raw / "zen")["files"]] == ["fulltext.pdf"]
    assert (
        parse(raw / "zen")["doi"]
        == parse(raw / "casecr")["message"]["DOI"]
        == read("checks")[0]["report"]
    )
    assert all(
        parse(raw / k)["message"]["total-results"] == 0 for k in ["updates", "caseup"]
    )
    edges = {r["doi"].split("doi.org/")[1] for r in parse(raw / "trabcite")["results"]}
    assert len(edges) == 4
    assert {r["citing"].split("doi:")[1].split()[0] for r in parse(raw / "oc")} <= edges

    def xml(key):
        return et.parse(str(raw / key))

    abstracts = {
        r.findtext(".//PMID"): norm(r.find(".//Abstract"))
        if r.find(".//Abstract") is not None
        else ""
        for k in ["metadata", "metadata2", "citingPM", "saleh"]
        for r in xml(k).findall("PubmedArticle")
    }
    for r in read("references"):
        s = r["public_link"]
        if "pubmed.ncbi.nlm.nih.gov" in s:
            assert s.split("/")[-2] in abstracts
    for i, s in [
        ("1451062", "all patients but one"),
        ("10366145", "35 (46%) of 76"),
        ("11153986", "mean survival after onset of metastases was 45 months"),
        ("22678528", "23 consecutive"),
        ("22678528", "22 patients"),
        ("22678528", "Four patients received ifosfamide"),
        ("9711893", "opened up the lumen"),
        ("10626952", "mesenchymal chondrosarcoma"),
        ("27819877", "94% versus 85%"),
        ("25795406", "primary endpoint was progression-free survival"),
    ]:
        assert s in abstracts[i], (i, s)
    for k, term in [
        ("PMC4587080", "palliative radiotherapy"),
        ("PMC3879193", "series of 22 patients"),
        ("PMC2779719", "39 courses"),
        ("PMC5400622", "usually pulmonary"),
        ("PMC7308468", "showing synergy"),
        ("PMC12659415", "conventional palliative"),
        ("pooled", "0.41–1.31, p = .296"),
    ]:
        assert term in norm(xml(k).find(".//body")), (k, term)
    review = xml("PMC12504171")
    for key, links, pattern in [
        ("CR29", 3, "1000433"),
        ("CR73", 3, "11153986"),
        ("CR76", 2, "s12885-016-2511-y"),
    ]:
        assert pattern in norm(review.xpath(f'.//ref[@id="{key}"]')[0])
        assert len(review.xpath(f'.//body//xref[@rid="{key}"]')) == links
    body = norm(review.find(".//body"))
    for s in [
        "Pulmonary M1 remain",
        "50–90% of patients",
        "Median survival after metastasis",
        "beyond 41 months",
        "stable disease for over 12 months",
        "OS was significantly shorter in the BSC group",
    ]:
        assert s in body, s
    m = doc("morioka")
    assert "1.2 mg/m2" in pdftext(m, 2)
    assert "PFS was significantly prolonged" in pdftext(m, 2)
    # Match all eight public rows including both columns of censoring markers.
    p = next(p for p in m if "Summary of efficacy" in p.get_text())
    rows = p.get_text("words")
    y0 = p.search_for("Summary of efficacy")[0].y0
    for j, r in enumerate(read("survival"), 1):
        y = next(
            w[1]
            for w in rows
            if w[4] == str(j) and 54 < w[0] < 58 and y0 < w[1] < y0 + 185
        )
        tokens = {int(w[0]): w[4] for w in rows if abs(w[1] - y) < 3}
        for ep in ["os", "pfs"]:
            expect = r[ep + "_months"] + ("*" if r[ep + "_event"] == "0" else "")
            assert expect == tokens.get(410 if ep == "os" else 216), (j, expect, tokens)
    assert "1.5 mg/m2" in " ".join(p.get_text() for p in doc("emadrug"))
    assert (
        parse(raw / "trail")["protocolSection"]["designModule"]["designInfo"][
            "interventionModel"
        ]
        == "SINGLE_GROUP"
    )
    assert (
        "myxoid liposarcoma"
        in parse(raw / "cr36")["message"]["items"][0]["abstract"].lower()
    )
    print(
        n,
        "source hashes and selected passages checked. Independent human review pending.",
    )


if __name__ == "__main__":
    offline()
    if len(sys.argv) == 2:
        raw_check(Path(sys.argv[1]))
