"""Audit the public diagnostic statements and contextual checks in Zhang et al."""

import csv
import hashlib
import json
import math
import re
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

here = Path(__file__).resolve().parent


def read(name):
    with (here / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


def norm(element):
    return " ".join("".join(element.itertext()).split())


def stats(a, b):
    """Two independent positive counts and totals, with no multiple-comparison correction."""
    x, n = a
    y, m = b
    total = n + m
    k = x + y
    den = n * m * k * (total - k)
    det = abs(x * m - y * n)
    # Pearson chi-squared with one degree of freedom, without and with Yates correction
    p = [
        math.erfc(max(0, det - delta) * math.sqrt(total / (2 * den)))
        for delta in (0, total / 2)
    ]

    # Sum all fixed-margin tables at least as unlikely as observed.
    def weight(v):
        return math.comb(n, v) * math.comb(m, k - v)

    w = weight(x)
    p.append(
        sum(weight(v) for v in range(max(0, k - m), min(n, k) + 1) if weight(v) <= w)
        / math.comb(total, k)
    )
    return [round(t, 3) for t in p]


def hospital():
    h = read("hospital")
    t = {r["group"]: (int(r["positive"]), int(r["total"])) for r in h}
    assert len(h) == len(t) == 32
    assert [
        tuple(
            sum(int(r[k]) for r in h if r["table"] == q) for k in ("positive", "total")
        )
        for q in ("2", "3")
    ] == [(69, 289), (41, 287)]
    assert 289 + 287 == 576 and t["chond"] == (3, 6)
    assert [
        r["group"]
        for r in h
        if round(100 * int(r["positive"]) / int(r["total"]), 1) != float(r["percent"])
    ] == ["DLBCL"]
    assert t["DLBCL"] == (5, 19) and round(500 / 19, 1) == 26.3
    assert t["AITL"] == (18, 38) and round(1800 / 38, 1) == 47.4 and 1800 / 48 == 37.5
    # Figure 7. Match each bracket to at least one named test.
    bars = {
        "PBL": 1,
        "BL": 0.296,
        "FL": 0.214,
        "MZL": 0.083,
        "DLBCL": 0.212,
        "MCL": 0.003,
        "LBL": 0.001,
        "HL": 0.008,
        "SLL": 0.001,
        "NKT": 0.031,
        "ALCL": 0.004,
    }
    assert [g for g, shown in bars.items() if shown not in stats(t["AITL"], t[g])] == [
        "DLBCL"
    ]
    assert stats(t["AITL"], t["DLBCL"]) == [0.127, 0.215, 0.159]
    # Figure 9 brackets in left-to-right order by start point and then end point.
    pairs = [("DDLPS", "MLS"), ("DDLPS", "WDLPS"), ("MLS", "WDLPS")]
    tests = [stats(t[a], t[b]) for a, b in pairs]
    assert [x[-1] for x in tests] == [0.241, 0.015, 0.593]
    assert 0.593 not in tests[0] and 0.241 not in tests[2]
    return h


def offline():
    checks = read("checks")
    assert [r["id"] for r in checks] == [f"INSMREV-{i:02}" for i in range(1, 23)]
    assert all(
        r["report"] == "10.1155/2022/1580410" and all(r.values()) for r in checks
    )
    cov = read("coverage")
    assert {r["record"] for r in cov} == {"PMID:36531655"}
    assert {r["area"] for r in cov} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert len({r["record"] for r in read("passages")}) == 7
    s = read("series")
    assert len(s) == 85
    assert [i + 1 for i, r in enumerate(s) if r["taxon"] != "Homo sapiens"] == [75, 76]
    assert [(a["category"], a["accession"]) for a in s[73:76]] == [
        ("CCS", f"GSE{i}") for i in [43046, 43047, 43048]
    ]
    assert {r["accession"] for r in s if r["category"] == "chon"} == {
        "GSE12532",
        "GSE30835",
        "GSE30844",
    }
    assert [
        k
        for k, v in Counter((r["category"], r["accession"]) for r in s).items()
        if v > 1
    ] == [("MLS", "GSE55466")]
    series = {r["accession"]: int(r["listings"]) for r in s}
    assert len(series) == 65 and sum(series.values()) == 5946
    assert 5946 - 158 - 27 - 55 == 5706
    p = read("pairs")
    assert [r["row"] for r in p if (float(r["p"]) < 0.05) != bool(int(r["star"]))] == [
        "18",
        "64",
        "106",
    ]
    assert {
        r["first"]: round(float(r["p"]), 4) for r in p if r["second"] == "WDLPS"
    } == {"MLS": 0.0248, "DDLPS": 0.0239}
    # Separate case series, definitions and totals.
    assert 9 + 2 + 5 + 12 == 28 and round((2 + 5 + 12) / 31 * 100, 1) == 61.3
    assert 5 + 2 + 6 == 7 + 2 + 2 + 2 == 13 and 13 + 3 == 16 and 13 / 16 * 100 == 81.25
    assert [i for i in range(17) if round(100 * i / 16) == 31] == [5]
    assert [i for i in range(32) if round(100 * i / 31, 1) == 38.7] == [12]
    # Lenz abstract. Tabulate all overlaps of the molecularly resolved group
    # with positive, negative and unstained cases. No individual links supplied.
    resolved = 8 + 2 + 1 + 1
    assert resolved == 12
    joint = {
        (pos, pos + neg)
        for pos in range(14)
        for neg in range(4)
        for unstained in range(2)
        if pos + neg + unstained == resolved
    }
    assert joint == {(pos, den) for den in [11, 12] for pos in range(den - 3, den + 1)}
    assert min(pos / den for pos, den in joint) == 8 / 11
    assert max(pos / den for pos, den in joint) == 1
    assert [
        round(100 * a / b)
        for a, b in [(24, 94), (7, 62), (3, 76), (6, 28), (4, 28), (5, 28)]
    ] == [26, 11, 4, 21, 14, 18]
    return hospital(), s, p


def doc_rows(table):
    rr = [[norm(c) for c in r.findall("{*}tc")] for r in table.findall("{*}tr")[1:]]
    n = len(rr[0]) // 2
    vals = [r[i : i + n] for r in rr for i in (0, n) if r[i]]
    return sorted(vals, key=lambda a: int(a[0]))


def raw_check(raw, h, s, p):
    def doc(k):
        return ET.parse(raw / k)

    def meta(k):
        return json.loads((raw / k).read_text())

    book = json.loads((here / "sources.json").read_text())
    for k, v in book["items"].items():
        if "sha256" in v:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
    x = doc("PMC9750778")
    assert len(x.findall(".//ref")) == 34
    assert len(x.findall(".//fig")) == 9
    assert len(x.findall(".//supplementary-material")) == 1
    assert len(doc("listings").findall(".//{*}Key")) == 14
    main = norm(x.find("body"))
    assert "synapsin (Syn)" in main and "SYP (synaptophysin)" in main
    assert (
        "Tongji Hospital" in main
        and "18/38" in main
        and "18/48" in norm(x.find(".//abstract"))
    )
    for r in h:
        table = x.find(f'.//table-wrap[@id="tab{r["table"]}"]')
        val = norm(table.findall(".//tbody/tr")[int(r["row"]) - 1].findall("td")[1])
        assert val == f"{r['positive']}/{r['total']} ({r['percent']}%)"
    with ZipFile(raw / "supp") as z:
        assert len([k for k in z.namelist() if k.startswith("word/media/")]) == 7
        w = ET.fromstring(z.read("word/document.xml"))
        assert "bone tumors" in norm(w) and "Chondrosarcoma A and D" in norm(w)
        s1, s2, s3 = map(doc_rows, w.findall(".//{*}tbl"))
    assert s1 == [[r["row"], r["category"], r["accession"]] for r in s]
    for i, rows in [(2, s2), (3, s3)]:
        assert len(rows) == {2: 66, 3: 136}[i]
        groups = {v for a in rows for v in a[1:3]}
        assert len(groups) == {2: 12, 3: 17}[i] and "CCS" not in groups
        assert {frozenset(a[1:3]) for a in rows} == set(
            map(frozenset, combinations(groups, 2))
        )
        assert (
            sorted(
                int(a[0])
                for a in rows
                if a[3].endswith("*") != (float(a[3].strip("*")) < 0.05)
            )
            == {2: [], 3: [18, 64, 106]}[i]
        )
        for r in p:
            if r["table"] == str(i):
                assert rows[int(r["row"]) - 1] == [
                    r["row"],
                    r["first"],
                    r["second"],
                    r["p"] + "*" * int(r["star"]),
                ]
    # A listing is a sample accession within a series. Shared accessions cannot prove analytic duplication.
    d = meta("gdsmeta")["result"]
    g = {d[k]["accession"]: d[k] for k in d["uids"]}
    assert len(g) == 65
    ids = {k: {i["accession"] for i in v["samples"]} for k, v in g.items()}
    for r in s:
        v = g[r["accession"]]
        assert v["taxon"] == r["taxon"] and int(r["listings"]) == v["n_samples"] == len(
            ids[r["accession"]]
        )
        assert v["pdat"] < "2022/12/07"
        fields = [v["title"], v["summary"]] + [i["title"] for i in v["samples"]]
        assert not any(
            re.search(
                r"extra[- ]?skeletal|NR4A3|\bEMC\b|myxoid chond|myxochond",
                a,
                re.IGNORECASE,
            )
            for a in fields
        )
    assert len(set().union(*ids.values())) == 5706
    assert {
        (a, b): len(ids[a] & ids[b])
        for a, b in combinations(sorted(ids), 2)
        if ids[a] & ids[b]
    } == {
        ("GSE21122", "GSE21124"): 158,
        ("GSE30835", "GSE30844"): 27,
        ("GSE70910", "GSE70927"): 55,
    }

    def readtext(k):
        return (raw / k).read_text()

    assert readtext("s43045").count("!Sample_source_name_ch1 = clear cell sarcoma") == 3
    assert (
        readtext("s43045").count("!Sample_source_name_ch1 = solitary fibrous tumor")
        == 7
    )
    assert (
        readtext("s43046").count("!Sample_characteristics_ch1 = cell line: HCT116") == 3
    )
    assert "Colon carcinoma" in readtext("hct")
    assert readtext("s43047").count("!Sample_organism_ch1 = Apis mellifera") == 3
    assert readtext("s43048").count("!Sample_organism_ch1 = Ogataea angusta") == 4
    assert "Clear Cell Sarcoma" in readtext("s2553")
    assert "7FL" in readtext("GSE16455") and "6 GIST" in readtext("GSE13861")
    assert readtext("s68015").count("disease state: rhabdomyosarcoma") == 8
    assert (
        readtext("s30835").count("!Sample_characteristics_ch1 = tumor: chondrosarcoma")
        == 14
    )
    assert readtext("s12475").count("RNA from fresh frozen chondrosarcoma biopsy") >= 17
    assert "Genome variation profiling" in readtext("GSE12439")
    assert "GSE12475" in readtext("GSE12532") and "SubSeries of: GSE30844" in readtext(
        "GSE30835"
    )
    # Supporting abstracts, current nomenclature, notices and citing passages
    abstracts = {
        q.findtext("PMID"): norm(q.find(".//Abstract"))
        for k in ["pubmain", "yosh", "later"]
        for q in doc(k).findall(".//MedlineCitation")
        if q.find(".//Abstract") is not None
    }
    assert (
        "synaptophysin (87%)" in abstracts["11737310"]
        and "chromogranin A+" in abstracts["14708728"]
    )
    assert all(
        "synaptophysin" in abstracts[n].lower()
        for n in ["18487991", "24846674", "29533277"]
    )
    assert "moderate or higher intensity" in abstracts["29327709"]
    giner = doc("ncbi").find('.//MedlineCitation[PMID="36376703"]//Abstract')
    assert "22.6% and 38.7%" in norm(giner)
    assert all(
        token in abstracts["36563884"]
        for token in (
            "Sixteen of 17",
            "any staining intensity",
            "12/17 cases",
            "13 INSM1-positive",
            "3 INSM1-negative",
            "moderate in 2 cases",
            "strong in 6 cases",
            "8 EWSR1",
            "2 TAF15",
            "1 TCF12",
            "1 NR4A3",
            "more than 25%",
        )
    )
    assert all(token in abstracts["33210141"] for token in ("24/94", "7/62", "3/76"))
    assert "14, 18, 21, and 46%" in abstracts["31529158"]
    assert all(token in abstracts["33629710"] for token in ("57 chordomas", "5%"))
    assert (
        "weak in 5 cases" in abstracts["36563884"]
        and "only 31%" in abstracts["36563884"]
    )
    assert meta("domansDOI")["message"]["DOI"] == meta("domansDOI2")["message"]["DOI"]
    assert meta("incr")["message"]["published-online"]["date-parts"] == [[2022, 12, 7]]
    assert meta("lateop")["publication_date"] == "2022-12-20"
    assert (
        meta("synbare")["esearchresult"]["count"] == "0"
        and meta("synkey")["esearchresult"]["count"] == "23"
    )
    assert doc("syn1g").findtext('.//str[@name="name"]') == "synapsin I"
    assert doc("sypg").findtext('.//str[@name="name"]') == "synaptophysin"
    assert "synapsin" in norm(doc("PMC8990829").find('.//fig[@id="f3"]'))
    assert meta("cnotice")["message"]["total-results"] == 0
    assert not doc("pubmain").findall(
        './/MedlineCitation[PMID="36531655"]//CommentsCorrections'
    )
    assert meta("titlefix")["esearchresult"]["idlist"] == ["36531655"]
    assert len(meta("citing")["results"]) == 6
    edges = {
        "PMID:" + i for i in meta("citpub")["linksets"][0]["linksetdbs"][0]["links"]
    }
    for r in meta("citing")["results"]:
        if "pmid" in r["ids"]:
            edges.add("PMID:" + r["ids"]["pmid"].rsplit("/", 1)[1])
        else:
            edges.add("DOI:" + r["doi"].split("doi.org/")[1].lower())
    assert edges == {r["record"] for r in read("passages")}
    assert len(doc("PMC11849276").findall(".//ref")) == 53
    assert not re.search(
        "INSM1|1580410|36531655", readtext("PMC11849276"), re.IGNORECASE
    )
    assert any(
        "WDLPS" in norm(q)
        and "INSM1" in norm(q)
        and q.find('.//xref[@rid="B43-cancers-16-00271"]') is not None
        for q in doc("PMC10813500").findall(".//p")
    )


if __name__ == "__main__":
    h, s, p = offline()
    if len(sys.argv) > 1:
        raw_check(Path(sys.argv[1]), h, s, p)
    print(
        "Diagnostic comparisons, hospital counts, statistical checks and series labels verified"
    )
