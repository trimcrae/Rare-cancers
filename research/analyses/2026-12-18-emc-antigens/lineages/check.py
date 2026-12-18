"""Audit packet and, optionally, the original stored public objects."""

import csv
import hashlib
import io
import json
import re
import statistics as stats
import subprocess
import sys
import xml.etree.ElementTree as E
import zipfile
from pathlib import Path

here = Path(__file__).resolve().parent
pmids = [
    "18855877",
    "38278606",
    "30723300",
    "31972596",
    "28745570",
    "32607268",
    "27218413",
    "22420726",
    "29992069",
    "40342726",
    "36614077",
    "37627196",
]
book = json.loads((here / "sources.json").read_text())


def read(name, cols):
    with (here / name).open(encoding="utf-8") as f:
        r = csv.DictReader(f)
        assert r.fieldnames == cols.split()
        rows = list(r)
        assert rows and all(None not in x and all(x.values()) for x in rows)
        return rows


def audit():
    c = read(
        "checks.csv",
        "id report stream domain locator reported test status reader_guidance root",
    )
    v = read("coverage.csv", "record area locator assessment outcome")
    p = read("passages.csv", "origin citing locator comparison root")
    assert {x["report"] for x in c} == {book["identifiers"][i]["doi"] for i in pmids}
    assert [x["id"] for x in c] == [f"lineages-{i:02}" for i in range(1, 41)]
    assert {x["stream"] for x in c} == {"primary", "secondary", "mixed_context"}
    assert {x["status"] for x in c} == {
        "compatible",
        "conditional",
        "conflict_as_printed",
        "unresolved",
    }
    assert {x["root"] for x in c if x["status"] == "conflict_as_printed"} == {
        "lineages-label",
        "lineages-inventory",
        "lineages-chromosomes",
    }
    assert {x["outcome"] for x in v} == {"Checked", "Unresolved", "Not applicable"}
    assert {x["record"] for x in v} == {"PMID:" + i for i in pmids}
    for i in pmids:
        a = [x for x in v if x["record"] == "PMID:" + i]
        assert {x["area"] for x in a} == {
            "text",
            "tables",
            "results",
            "figures",
            "supplements",
            "linked sources",
        }
        assert {x["locator"] for x in a if x["area"] == "results"} == {
            x["locator"] for x in c if x["report"] == book["identifiers"][i]["doi"]
        }
    assert len(p) == 9
    assert all(
        any(
            x["root"] == y["root"]
            and book["identifiers"][x["origin"][5:]]["doi"] == y["report"]
            for y in c
        )
        for x in p
    )
    for k, r in book["items"].items():
        assert r["url"].startswith("https://") and r["checked"] and Path(k).name == k
        assert r.get("error") or (
            str(r["status"]) == "200" and re.fullmatch("[a-f0-9]{64}", r["sha256"])
        )
    assert round(100 / 31, 1) == 3.2 and 31 - 1 - 1 == 29
    assert (
        168 - 12 - 1 == 155 and 95 + 78 - 125 == 48 and 95 - 13 == 82 and 78 - 9 == 69
    )
    for hits, n, rate in ((58, 82, 88), (17, 69, 94)):
        assert [d for d in range(hits, n + 1) if round(hits * 100 / d) == rate] == [
            66 if hits == 58 else 18
        ]
    assert 1903 + 884 - 2705 == 82 and 1610 + 1425 + 16 == 3051
    assert 23 - 3 - 2 == 18 and round(1400 / 18) == 78 and round(1200 / 14) == 86
    assert round(354211164 / 78072) == 4537
    print(len(c), "checks,", len(v), "coverage entries,", len(p), "citing passages")


def norm(x):
    return " ".join("".join(x.itertext()).split())


def grid(a, j=0):
    return [
        [norm(cell) for cell in r]
        for r in a.findall(".//table-wrap")[j].findall(".//tr")
    ]


def pdf(b):
    return subprocess.run(
        ["pdftotext", "-layout", "-", "-"], input=b, stdout=subprocess.PIPE, check=True
    ).stdout.decode()


def sheet(b):
    with zipfile.ZipFile(io.BytesIO(b)) as w:
        labels = [norm(x) for x in E.fromstring(w.read("xl/sharedStrings.xml"))]
        rows = []
        for r in E.fromstring(w.read("xl/worksheets/sheet1.xml")).findall(".//{*}row"):
            d = {}
            for cell in r:
                v = cell.findtext("{*}v")
                if v is not None:
                    d[cell.get("r")[0]] = (
                        labels[int(v)] if cell.get("t") == "s" else float(v)
                    )
            if d.get("E") in ("C", "D"):
                rows.append(d)
        return rows


def pilot(raw):
    with zipfile.ZipFile(raw / "cancers-15-04168-s001.zip") as z:
        rows = sheet(z.read("Table S1.xlsx"))
        pages = pdf(z.read("File S1.pdf")).split("\f")
    assert len(rows) == 18
    assert sum(x.count("Nanopore sequencing report") for x in pages) == 20
    assert "7436 CpG" in pages[40] and "confidence score of 0.03" in pages[40]
    assert "20895 CpG" in pages[58] and "confidence score of 0.05" in pages[58]
    c = [r for r in rows if r["E"] == "C"]
    assert len(c) == 14 and sum(r.get("J") == "Y" for r in c) == 12
    (e,) = [r for r in rows if r["D"] == "EMCS"]
    assert (
        e["B"] == "EMCS"
        and e["J"] == "Y"
        and e["K"] == 22.85
        and e["N"] == 26439
        and e["G"] == 4537
        and e["H"] == 0.11
        and round(100 * e["O"], 1) == 2.3
    )
    scores = [r["F"] for r in c]
    assert (
        max(scores) == e["F"]
        and round(max(scores), 2) == 0.88
        and int(max(scores) * 100) == 87
    )
    assert round(stats.median(scores), 2) == 0.18 and round(min(scores), 2) == 0.08
    assert (
        sum(x > 0.15 for x in scores) == 8
        and sum(round(x, 2) > 0.15 for x in scores) == 7
    )
    assert [
        round(stats.mean(r[k] for r in rows), d)
        for k, d in [("G", 0), ("H", 2), ("N", 0)]
    ] == [3966, 0.53, 27594]
    assert stats.mean(r["K"] for r in c) == 11.225
    for r in rows:
        (p,) = [x for x in pages if r["A"] in x]
        reads, total = [
            int(x.replace(",", ""))
            for x in re.findall(r"(?:Number of reads:|Total bases:)\s*([\d,]+)", p)
        ]
        assert reads == r["L"] and total > r["M"]
        if r is e:
            assert (
                p == pages[12]
                and total == 354211164
                and r["M"] == 343810248
                and reads == 78072
            )
    assert (
        "340,155,607" in pages[12]
        and "confidence score of 0.88" in pages[13]
        and "Extraskeletal myxoid chondrosarcoma" in pages[14]
    )


def verify(raw):
    for i, other in [(10, "ijms-24-00632-s001.zip"), (11, "cancers-15-04168-s001.zip")]:
        assert (raw / f"official{i}").read_bytes() == (raw / other).read_bytes()
    for k, r in book["items"].items():
        if "sha256" in r:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"], k
    pub = {
        a.findtext(".//PMID"): a
        for k in ["meta", "refs", "ref2", "ref3", "ref4", "ref5"]
        for a in E.parse(raw / k).findall(".//PubmedArticle")
    }
    a = []
    for i in pmids:
        x = pub[i]
        assert not any(
            y.get("RefType", "").startswith(
                ("Erratum", "Retraction", "Update", "ExpressionOfConcern")
            )
            for y in x.findall(".//CommentsCorrections")
        )
        t = E.parse(raw / x.findtext('.//ArticleId[@IdType="pmc"]'))
        assert t.findtext('.//article-id[@pub-id-type="pmid"]') == i
        a.append(t)
    assert [len(t.findall(".//fig")) for t in a] == [
        4,
        14,
        4,
        6,
        13,
        1,
        3,
        34,
        2,
        3,
        5,
        1,
    ]
    assert [len(t.findall(".//media")) for t in a] == [
        4,
        0,
        0,
        0,
        0,
        0,
        1,
        0,
        0,
        1,
        1,
        1,
    ]
    assert "at least 95%" in norm(a[0].find("body")) and "five cases" in norm(
        pub["12598313"]
    )
    assert "AGGREGAN" in norm(a[1].find("body")) and "Twenty-eight of the 31" in norm(
        pub["29327709"]
    )
    assert [r[0] for r in grid(a[2]) if "NUT sarcoma" in r[2]] == [
        "20",
        "22",
        "25",
        "26",
    ]
    assert all(
        x in norm(a[2].find("body")) for x in ("1/31, 3.2%", "94 of 100", "focal weak")
    )
    pairs = [tuple(map(int, r[1].split()[0].split("/"))) for r in grid(a[3], 1)[2:]]
    assert tuple(map(sum, zip(*pairs))) == (13, 168)
    series = grid(a[2])[1:]
    assert (
        len(series) == 26
        and sum(r[6] == "Pos" for r in series) == 11
        and sum(r[6] == "NT" for r in series) == 15
    )
    assert sum(r[5] == "X-NUTM1" for r in series) == 2
    assert all(series[i - 1][6] == "Pos" for i in (20, 26))
    assert "at least 5%" in norm(a[3].findall(".//table-wrap")[1])
    assert "CD117 (30%)" in norm(a[4].findall(".//table-wrap")[4])
    assert "NR4A3-EWSR1" in norm(a[5].findall(".//table-wrap")[1])
    assert grid(a[6])[-1][
        -1
    ] == "NR4A5 FISH negative" and "NR4A3 FISH testing was negative" in norm(
        a[6].find("body")
    )
    assert "frameshift mutation" in norm(
        pub["18580682"]
    ) and "Six additional EMCs" in norm(E.parse(raw / "PMC4226650").getroot())
    assert "S-100 <20%" in norm(a[7].find(".//table-wrap"))
    assert "excluded by FISH: extraskeletal" in norm(a[8].find("body"))
    assert "Skeletal/extraskeletal" in norm(a[9].findall(".//table-wrap")[1])
    rows = grid(a[10])[1:]
    assert [sum(int(r[k]) for r in rows if r[k].isdigit()) for k in (1, 2, 3)] == [
        2705,
        1683,
        1504,
    ]
    assert [r[1:] for r in rows if r[0].startswith("Extraskeletal")] == [
        ["125", "95", "78", "58", "17", "13", "9"]
    ]
    assert "t(t15;22) t(17;22)" in norm(a[10].findall(".//table-wrap")[1])
    with zipfile.ZipFile(raw / "ijms-24-00632-s001.zip") as z:
        s, t, u = [pdf(z.read(f"SUPP TABS{i}.pdf")) for i in (1, 2, 3)]
        assert "t(9;17)" in s and "t(9;15)" in s and "NR4A3" in t and "t(9-15)" in u
    assert "EMCS" in grid(a[11])[5] and "0.88" in grid(a[11])[5]
    pilot(raw)
    print("Public sources and supplementary comparisons verified")


if __name__ == "__main__":
    audit()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
