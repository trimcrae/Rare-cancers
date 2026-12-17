import csv
import hashlib
import json
import math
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


def rows(article, i):
    return [
        [norm(z) for z in r]
        for r in article.findall(".//table-wrap")[i - 1].findall(".//tr")
    ]


def count(x):
    return int(x.split()[0]) if x and x != "-" else 0


def sums(table):
    return [sum(map(count, col)) for col in zip(*(r[1:] for r in table), strict=True)]


def ratios(table):
    pairs = [
        list(map(int, re.findall(r"\d+", r[1])))
        for r in table
        if len(r) > 1 and "/" in r[1]
    ]
    return [sum(k) for k in zip(*pairs, strict=True)]


def pearson(other):
    # Counts by exposure status and presence of minimal staining
    n = 13 + 53
    statistic = (
        n * (5 * 53 - other * 13) ** 2 / (13 * 53 * (5 + other) * (n - 5 - other))
    )
    return math.erfc(math.sqrt(statistic / 2))


def replay():
    assert [
        round(100 * a / b, 1)
        for a, b in [(88, 95), (50, 100), (88, 138), (50, 57), (3, 26), (3, 29)]
    ] == [92.6, 50.0, 63.8, 87.7, 11.5, 10.3]
    assert 37 + 13 == 50 == 22 + 28
    assert 28 + 27 + 7 + 10 + 10 + 13 == 95
    assert 310 - 46 + 36 == 300 and 310 - 10 == 300
    assert 46 + 12 + 252 == 310 and 15 + 39 + 17 - 13 - 53 == 5
    assert [round(100 * n / 53, 1) for n in (4, 5)] == [7.5, 9.4]
    assert [round(pearson(n), 4) for n in (4, 5)] == [0.0036, 0.0089]
    assert 5 + 4 == 1 + 6 + 2 and 9 * 13 / 66 < 5
    assert 280 + 448 == 728 and 119 - 3 - 1 - 1 == 114
    assert 657 - 66 == 591 and 250 + 973 + 657 == 1880
    assert sum([136, 54, 12, 20, 20, 20, 10, 24, 22, 7, 5, 10]) == 340
    assert round(400 / 24) == 17
    assert 307 - 5 - 190 - 51 == 61
    assert [
        round(a * 100 / b, 1) for a, b in [(2, 88), (21, 88), (6, 11), (5, 11)]
    ] == [2.3, 23.9, 54.5, 45.5]
    assert 4 + 1 + 6 == 11 and 88 - 11 == 77


def sources(raw, records):
    b = verify(raw)
    pub = {
        a.findtext(".//PMID"): a
        for k in ["refs", "other", "history"]
        for a in E.parse(raw / k).findall("PubmedArticle")
    }
    assert json.loads((raw / "updates").read_text())["message"]["total-results"] == 0

    def article(d):
        x = E.parse(raw / ("PMC" + str(d)))
        pm = x.findtext('.//article-id[@pub-id-type="pmid"]')
        assert pm in records and not pub[pm].findall(".//CommentsCorrections")
        assert (
            b["identifiers"][pm]["doi"]
            == x.findtext('.//article-id[@pub-id-type="doi"]').lower()
        )
        assert not x.findall(".//supplementary-material") and not x.findall(".//media")
        for g in x.findall(".//graphic"):
            name = g.get("{http://www.w3.org/1999/xlink}href")
            if name.startswith("nihms"):
                name = "cdn" + name
            assert (raw / name).read_bytes()[:2] == b"\xff\xd8"
        return x

    sat = article(9510043)
    t = rows(sat, 5)
    assert sums(t[2:11]) == [22, 5, 4, 11, 6, 11]
    assert sums(t[13:-1]) == [28, 2, 4, 5, 2, 0]
    assert "Extraskeletal" in t[-3][0] and t[-3][1:] == ["1", "-", "-", "-", "-", "-"]
    assert t[15][4] == "1" and "2+ weak" in norm(sat.findall(".//fig")[3])
    assert sums(rows(sat, 6)[10:-1]) == [2, 5, 6]
    assert sums(rows(sat, 2)[1:6]) == [7, 10, 10, 13, 28, 27]
    assert "3 (10.5)" in rows(sat, 3)[2]
    assert "Two of the five cases" in norm(sat.find(".//body"))
    dd = article(7796975)
    r = [
        z
        for z in rows(dd, 1)
        if len(z) == 5
        and z[1].isdigit()
        and not z[0].startswith(("High-grade", "Neoadjuvant"))
    ]
    assert len(r) == 22 and sums(r) == [310, 46, 12, 252]
    assert ["EMC", "15", "0 (0)", "0 (0)", "15 (100)"] in r
    assert "extraskeletal myxoid chondrosarcoma (M, N)" in norm(dd.findall(".//fig")[5])
    assert all(
        term in norm(dd.find(".//body"))
        for term in [
            "15 total, 14 TMA",
            "36 unique tumors",
            "9.4% (4/53)",
            "5/13",
            "0.0036",
        ]
    )
    cl = article(7380689)
    rt = rows(cl, 2)
    split = next(j for j, z in enumerate(rt) if z[0].startswith("Total for epithelial"))
    assert ratios(rt[:split]) == [78, 166] and ratios(rt[split + 1 : -1]) == [8, 282]
    assert ["Extraskeletal myxoid chondrosarcoma", "3/10†"] in rt
    assert "Weak cytoplasmic staining" in norm(cl.findall(".//table-wrap")[1])
    assert ratios(rows(cl, 1)[:16])[1] == 280
    assert "115 of 119" in norm(pub["21959309"]) and [
        "Angiosarcoma",
        "114/119",
    ] in rows(cl, 1)
    assert "727" in norm(cl.find(".//body")) and "All but 5 of 119" in norm(
        cl.find(".//body")
    )
    assert "21317715" in norm(cl.findall(".//ref")[11])
    erg = article(6880747)
    ve = rows(erg, 1)
    assert ratios([ve[0], *ve[8:14], ve[26]])[1] == 250
    assert ratios(rows(erg, 2)[:-1]) == [9, 973]
    assert ratios(rows(erg, 3)[:-1]) == [32, 657]
    assert ["Chondrosarcoma, extraskeletal myxoid", "0/17"] in rows(erg, 2)
    assert "643" in norm(pub["21317715"]) and "30/66" in norm(erg.find(".//body"))
    pedi = article(8997439)
    genes = article(9139698)
    ini = article(6442933)

    def emc(x, i):
        return next(
            r
            for r in rows(x, i)
            if r[0].lower() == "extraskeletal myxoid chondrosarcoma"
        )

    assert "TFG-NR4A3" in emc(pedi, 5)[1] and emc(pedi, 5)[2] == "+"
    assert "TFG-NR4A3" in emc(E.parse(raw / "PMC8009691"), 2)[1] or "TFG-NR4A3" in norm(
        E.parse(raw / "PMC8009691").findall(".//table-wrap")[1]
    )
    assert emc(genes, 1)[2:] == ["EWSR1, NR4A3", "Transcription factor"]
    assert emc(ini, 1)[2] == "SMARCB1 (17%)" and "19033866" in norm(
        ini.findall(".//ref")[26]
    )
    assert "350 tumors" in norm(pub["19033866"]) and "4 EMCS" in norm(pub["18580682"])
    for p, k in [
        ("22581839", "q11-q12"),
        ("15188455", "TFG/NOR1"),
        ("11156374", "TCF12"),
        ("9060841", "22q12"),
        ("10359536", "transcriptional activation"),
        ("10955458", "(28%)"),
        ("11679947", "(50%)"),
    ]:
        assert k in norm(pub[p]), p
    assert "corrected to" in norm(pub["11156374"].find(".//CommentsCorrections"))
    assert (raw / "pdf58").read_bytes().startswith(b"%PDF")
    assert (
        json.loads((raw / "cross58").read_text())["message"]["DOI"].lower()
        == "10.5603/ocp.2018.0045"
    )
    ag = rows(E.parse(raw / "PMC4015728"), 1)[2:]
    assert len(ag) == 26 and sum(z[8] == "+" for z in ag) == 16
    par = article(9563272)
    h = rows(par, 3)[1:]
    assert len(h) == 18 and sum(count(z[1]) for z in h) == 88
    assert emc(par, 3)[1] == "2 (2.3%)"
    assert rows(par, 4)[-1][1] == "6 (55.5% = 6/11)"
    assert len(par.findall(".//ref")) == 21
    for v in [
        "median 3.25",
        "Nineteen different types",
        "80.0%",
        "66.5%",
        "56.7%",
        "33.3%",
        "87.5%, 67.3%, 45.9% and 28.1%",
        "0.0008",
        "TFS as a dependent variable",
        "0.0001",
    ]:
        assert v in norm(par.find(".//body")), v
    assert "0.0008" in norm(pub["36230786"])
    assert "Fifty-seven" in norm(pub["3742455"])


def main():
    c = read("checks.csv")
    v = read("coverage.csv")
    assert list(c[0]) == [
        "id",
        "report",
        "stream",
        "domain",
        "locator",
        "reported",
        "test",
        "status",
        "reader_guidance",
        "root",
    ]
    assert list(v[0]) == ["record", "area", "locator", "assessment", "outcome"]
    assert len(c) == 36 and len(v) == 70
    for j, r in enumerate(c, 1):
        assert (
            all(r.values())
            and r["id"] == f"stainsD-{j:02}"
            and r["root"].startswith("stainsD-")
        )
        assert r["status"] in [
            "compatible",
            "unresolved",
            "conditional",
            "conflict_as_printed",
        ]
        if r["status"] == "conflict_as_printed":
            assert r["stream"] == "mixed_context"
    records = {r["record"].split(":")[1] for r in v}
    b = json.loads((here / "sources.json").read_text())
    assert len(records) == 8 and {b["identifiers"][p]["doi"] for p in records} == {
        r["report"] for r in c
    }
    for p in records:
        assert {r["area"] for r in v if r["record"] == "PMID:" + p} == {
            "text",
            "results",
            "tables",
            "figures",
            "supplements",
            "linked sources",
        }
    assert all(
        all(r.values()) and r["outcome"] in ["Checked", "Unresolved", "Not applicable"]
        for r in v
    )
    replay()
    if len(sys.argv) > 1:
        sources(Path(sys.argv[1]), records)
    print(
        "stains: 8 reports, 36 checks and 70 coverage entries"
        + (", raw receipts and passages checked" if len(sys.argv) > 1 else "")
    )


if __name__ == "__main__":
    main()
