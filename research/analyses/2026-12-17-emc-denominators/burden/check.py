import csv
import hashlib
import json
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


from collections import Counter


def build(p):
    return E.parse(p)


import re
from statistics import mean, median
from subprocess import check_output
from zipfile import ZipFile


def table(x, num):
    a = x.findall(".//table-wrap")[num - 1]
    return [[norm(e) for e in row] for row in a.iter("tr")]


def pdf(path):
    return " ".join(
        check_output(["pdftotext", "-layout", str(path), "-"]).decode().split()
    )


def matrix(x, reg):
    return [
        r
        for row in x.findall(".//tr")
        if re.search(reg, norm(row), re.IGNORECASE)
        for r in [[norm(v) for v in row]]
    ]


assert {r["record"] for r in read("versions.csv")} == {
    r["record"] for r in read("coverage.csv")
}
for v in read("versions.csv"):
    assert {r["area"] for r in read("coverage.csv") if r["record"] == v["record"]} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert any(r["report"] == v["record"].lower() for r in read("checks.csv"))

from fractions import Fraction


def min_mean(n, low, mid, high):
    # Minimize with fixed range and ordinary median. For an even size,
    # lowering the lower middle value raises the upper middle and all
    # subsequent values up to the fixed maximum. Equality minimizes.
    assert n >= 4 and 0 <= low <= mid <= high
    a = (n - 1) // 2
    sample = [low] * a + [mid] * (n - 1 - a) + [high]
    assert median(sample) == mid
    return mean(sample)


assert len(read("versions.csv")) == 16
for r in read("bounds.csv"):
    n = int(r["events"])
    lo, md, hi, y = [Fraction(r[x]) for x in ["minimum", "median", "maximum", "mean"]]
    eps = Fraction(1, 20)
    assert (md - eps) / 2 > y + eps
    assert round(float(min_mean(n, lo, md, hi)), 4) == float(r["minimum_mean"])
    assert min_mean(n, lo - eps, md - eps, hi - eps) > y + eps
assert [11 + 7 + 4 + 2 + 1, 2 + 4 + 2 + 1 + 1, 58 + 7 + 4 + 4 + 2 + 2 + 1 + 1] == [
    25,
    10,
    79,
]
assert round(100 * 76 / 242, 1) == 31.4
assert [round(a * 100 / 7, 1) for a in (5, 2, 6, 1)] == [71.4, 28.6, 85.7, 14.3]
assert 32 - 29 == 3 and 873 - 647 == 226 and 6 + 5 == 11
assert sum([168, 18, 24, 61]) == 271 and 271 + 3 != 276
assert (round(100 * 168 / 274, 1), round(100 * 168 / 276, 1)) == (61.3, 60.9)
assert 102 - 60 == 22 + 20 == 42
assert (round(100 * 193 / 242, 1), round(100 * 193 / (242 - 23), 1)) == (79.8, 88.1)
assert 1 / 2 > 2 / 7 > 8 / 35 > 2 / 9
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)
    data = {r["pmid"]: r["pmcid"] for r in pmdata(raw / "pm")}
    assert len(data) == 16
    for r in read("versions.csv"):
        name = data[r["record"][5:]]
        assert name == r["version"]
        assert (
            E.parse(raw / name).findtext('.//article-id[@pub-id-type="pmid"]')
            == r["record"][5:]
        )
        assert (raw / (name + ".1.pdf")).read_bytes().startswith(b"%PDF")
        keys = E.parse(raw / ("list" + name[3:])).findall(".//{*}Key")
        assert all(
            (raw / t.text.split("/")[-1]).exists()
            for t in keys
            if not t.text.endswith((".txt", ".json", ".xml"))
        )

    def xml(n):
        return E.parse(raw / ("PMC" + str(n)))

    x = xml(13465277)
    a = table(x, 4)[2:18]
    assert [sum(int(r[j].split()[0]) for r in a) for j in range(1, 8)] == [
        242,
        27,
        12,
        79,
        162,
        63,
        10,
    ]
    assert sum(int(v) for r in a for v in re.findall(r"[(]([0-9]+)[)]", r[6])) == 7
    assert a[7] == [
        "Extraskeletal myxoid HS",
        "7",
        "2 (28.6)",
        "1 (14.3)",
        "2 (28.6)",
        "5",
        "2",
        "0",
    ]
    tx = table(x, 2)[2:18]
    assert [sum(int(r[i].split()[0]) for r in tx) for i in (1, 4, 5, 6, 7, 8)] == [
        242,
        210,
        7,
        52,
        147,
        40,
    ]
    assert tx[7][4:] == ["5 (71.4)", "0", "2 (28.6)", "6 (85.7)", "0"]
    for s in [norm(x.find("body")), pdf(raw / "PMC13465277.1.pdf")]:
        for z in (
            "48.6 months",
            "48.2 months",
            "44.0 months",
            "23.5, 18.1",
            "20.5 months",
            "166 patients",
            "62 had died",
            "14 had died",
            "31.0%",
        ):
            assert z in s, z
        for row in read("bounds.csv"):
            assert row["minimum"] + "–" + row["maximum"] in s
    t = norm(xml(9830299).find("body"))
    for z in (
        "does not state a time interval",
        "LVEF of 32%",
        "LVEF of 29%",
        "647 ng/L",
        "873 ng/L",
        "mildly impaired",
    ):
        assert z in t, z
    for fn in ["var.pdf", "ema.pdf"]:
        text = pdf(raw / fn)
        for z in (
            "at 2 to 3-month intervals",
            "until trabectedin is discontinued",
            "should be discontinued",
            "absolute decrease",
        ):
            assert z in text, z
        if fn == "var.pdf":
            start = text.index("II/0058")
            excerpt = text[start : start + 3300]
            assert all(
                z in excerpt
                for z in ["12/12/2019", "24/09/2020", "at 2 to 3-month intervals"]
            )
    for pid, ref in [("11476495", "CR4"), ("12813574", "bib82")]:
        x = E.parse(raw / ("cite" + pid))
        assert "36636681" in norm(
            x.find('.//ref[@id="' + ref + '"]')
        ) or "10.1159/000526256" in norm(x.find('.//ref[@id="' + ref + '"]'))
        assert x.findall('.//xref[@rid="' + ref + '"]')
    assert "NR4A3::EWSR1/TAF1" in norm(xml(10377910).find(".//table-wrap"))
    ref = norm(xml(7563993).find("body"))
    assert "EWSR1 and TAF15" in ref and "retrospective study describing six" in ref
    assert "MEAF6-PHF1" in norm(xml(7761870).find(".//table-wrap"))
    assert "MEAF6-PHF1" in norm(E.parse(raw / "phf").getroot())
    assert table(xml(11816224), 2)[4][1:] == [
        "50.7",
        "67.8",
        "35.5",
        "37.2",
        "63.8",
        "56.8",
        "60.5",
    ]
    assert table(xml(11854568), 1)[13][-1] == "26"
    assert sum(int(v[-1]) for v in table(xml(12293976), 2)[1:]) == 108
    survivors = table(xml(11544818), 4)[1:]
    assert Counter(r[1] for r in survivors) == {"STS": 11, "BS": 9}
    assert Counter(r[1] for r in survivors if r[2] == "Metastatic") == {
        "STS": 3,
        "BS": 1,
    }
    t = norm(xml(11544818).find("body"))
    assert all(
        z in t for z in ("9 had BS, 12 had STS", "2 had metastasis at diagnosis")
    )
    assert sum(int(v[-1]) for v in table(xml(11544818), 2)[11:]) == 51
    assert [
        sum(int(v[i]) for v in table(xml(10073839), 1)[2:-1] if v[i]) for i in (1, 2, 3)
    ] == [46, 29, 17]
    assert sum(int(v[-1].split()[0]) for v in table(xml(13153639), 2)[2:17]) == 407
    assert sum(int(v[-1].split()[0]) for v in table(xml(11119024), 1)[1:]) == 13
    for n, target in [
        (12523295, "pazopanib"),
        (10670373, "EWSR1-NR4A3"),
        (12831070, "1.8"),
        (13513196, "EWSR1::KLF15"),
        (11240402, "TAF15-NR4A3"),
    ]:
        assert any(
            target in str(r) for r in matrix(xml(n), "myxoid chondro|EMC|NR4A3")
        ), n
    import xlrd

    z = ZipFile(raw / "cancers-16-02314-s001.zip")
    sh = xlrd.open_workbook(file_contents=z.read(z.namelist()[0])).sheet_by_name(
        "included patients"
    )
    # Only diagnosis and molecular assessment columns. No participant information output.
    vals = Counter(
        (sh.cell_value(i, 12), sh.cell_value(i, 16), sh.cell_value(i, 17))
        for i in range(1, sh.nrows)
    )
    assert (
        sum(
            t
            for (a, c, d), t in vals.items()
            if a == "EMC" and c == "insufficient material"
        )
        == 1
    )
    assert (
        sum(
            t
            for (a, c, d), t in vals.items()
            if c == "TAF15_NR4A3" and d == "EMC" and a != "EMC"
        )
        == 1
    )
print("Verified safety, timing bounds, diagnostic and site checks")
