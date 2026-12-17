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


from statistics import mean, median
from subprocess import check_output


def pdf(raw, name):
    return check_output(["pdftotext", "-layout", str(raw / name), "-"]).decode()


def table(x, n):
    return [
        [norm(k) for k in a] for a in x.findall(".//table-wrap")[n - 1].findall(".//tr")
    ]


def load(raw, key):
    return json.loads((raw / key).read_text())


def primary(raw):
    x = E.parse(raw / "PMC5011171")
    assert (
        len(x.findall(".//fig")) == 5
        and len(x.findall(".//ref-list/ref")) == 20
        and not x.findall(".//supplementary-material")
    )
    assert len(E.parse(raw / "s3list").findall(".//{*}Key")) == 9
    assert load(raw, "balE")["resultList"]["result"][0]["hasSuppl"] == "N"
    for f in ("balup", "cor3896"):
        assert load(raw, f)["message"]["total-results"] == 0
    assert len(pdf(raw, "balpdf").strip().split("\f")) == 6
    ts = [table(x, k)[-n:] for k, n in enumerate([10, 10, 10, 5, 7, 5], 1)]
    counts = {}
    for z in ts[0]:
        n, m, f = map(int, z[2:5])
        assert m + f == n
        lo, hi = map(float, z[6].split("–"))
        assert lo <= float(z[5]) <= hi
        counts[z[0].split()[0]] = n
    assert sum(int(z[3]) < int(z[4]) for z in ts[0]) == 3
    for t in ts[1:5]:
        for z in t:
            assert counts[z[0].split()[0]] == int(z[1])
    for z in ts[1]:
        a = list(map(int, z[4:-1]))
        assert sum(a) == int(z[1]) and a[0] == max(a) and int(z[-1]) <= int(z[1])
        if z[2] != "NA":
            lo, hi = map(float, z[3].split("–"))
            assert lo <= float(z[2]) <= hi
    for z in ts[2]:
        assert int(z[2]) <= int(z[1]) and float(z[3]) > 0
        assert max(int(n) for n in z[4:] if n != "NA") <= int(z[2])
        assert all(n == "NA" or int(n) <= int(z[5]) for n in z[6:9])
    for t in ts[3:5]:
        for z in t:
            assert all(n == "NA" or int(n) <= int(z[1]) for n in z[2:])
    for z in ts[4]:
        for i in (5, 8):
            assert all(n == "NA" or int(n) <= int(z[i]) for n in z[i + 1 : i + 3])
    assert ts[4][3][8:] == ["21"] * 3 and ts[4][0][5:8] == ["10", "2", "9"]
    assert ts[3][3][2] == "4" and ts[2][7][6] == "0"
    assert ts[5][0][2:4] == ["66", "F"] and ts[5][-1][7] == "3"
    assert "66-year-old man" in norm(
        E.parse(raw / "refs").findall("PubmedArticle")[16].find(".//Abstract")
    )
    assert "lobulated left upper lobe mass" in pdf(raw, "srcnon7")
    d = norm(E.parse(raw / "PMC2779719").getroot())
    for s in (
        "total of 39 courses",
        "2 as neoadjuvant",
        "3 as adjuvant",
        "2 for local disease recurrence",
        "32 for metastatic disease",
        "14 were dead of disease",
        "4 were dead of other",
        "median follow-up time of 3.6",
        "median, 6.8 cm",
    ):
        assert s in d, s
    f = E.parse(raw / "PMC3371325")
    assert [z[-1] for z in table(f, 4)[-5:]] == ["−", "+", "×", "×", "−"]
    assert "lung" in table(f, 2)[-1][-1]
    assert "q22;q11" in norm(x.getroot()) and "q22;q12.2" in norm(x.getroot())
    assert "q22;q11" in norm(E.parse(raw / "PMC12863220").getroot())
    vals = re.findall(
        r"^\s*\d+\s+(\d+)\s+[FM].*?\s([.0-9]+)†?\s+(?:High|Low)",
        pdf(raw, "ref3"),
        re.MULTILINE,
    )
    assert [float(b) for a, b in vals] == size and sum(int(a) for a, b in vals) == 1152


def citing(raw):
    pdfx = pdf(raw, "pdf3896")
    assert re.search(r"16\.\s+Agaimy", pdfx) and re.search(
        r"33 \[16\]\s+75.+NR/4.7", pdfx
    )
    assert re.search(r"21\.\s+Balanzá", pdfx)
    aga = pdf(raw, "agapdf")
    assert (
        "48-year-old" in aga
        and ">14 cm" in aga
        and "23 months after initial diagnosis" in aga
    )
    x = E.parse(raw / "PMC11223313")
    assert table(x, 1)[-4][0] == "33 [16]"
    for rid in ("CR16", "CR23"):
        assert "Balanzá" in norm(x.find(".//ref[@id='" + rid + "']"))
    cr = load(raw, "cr3896")["message"]["reference"][15]
    assert (
        cr["unstructured"].startswith("Agaimy")
        and cr["DOI"] == doi
        and cr["key"] == "3085_CR16"
    )
    assert load(raw, "possible")["esearchresult"]["count"] == "0"
    a = {
        "PMID:" + k["citingPaper"]["externalIds"]["PubMed"]
        for k in load(raw, "s2")["data"]
    }
    b = {
        "PMID:" + k["ids"]["pmid"].rsplit("/", 1)[1]
        if "pmid" in k["ids"]
        else "DOI:" + k["doi"].split("doi.org/")[1]
        for k in load(raw, "oa")["results"]
    }
    assert len(a) == len(b) == 14 and a | b == {
        z["record"] for z in read("passages.csv")
    }
    assert (
        len(load(raw, "oc")) == 12
        and len(load(raw, "pc")["linksets"][0]["linksetdbs"][0]["links"]) == 9
    )
    assert {"PMID:" + k["pmid"] for k in pmdata(raw / "cited")} == a


doi = "10.1016/j.ijscr.2016.08.025"
z = read("checks.csv")
assert [i["id"] for i in z] == [f"lungcase-{k:02}" for k in range(1, 36)]
assert [i["report"] for i in z] == [doi] * 33 + ["pmid:38961422"] * 2
assert all(
    all(i.values())
    for f in ("checks.csv", "coverage.csv", "passages.csv")
    for i in read(f)
)
assert {k["area"] for k in read("coverage.csv") if k["record"] == "PMID:27591381"} == {
    "text",
    "figures",
    "tables",
    "results",
    "linked sources",
    "supplements",
}
size = [
    16,
    18,
    4,
    1.5,
    10,
    4.5,
    6,
    9,
    10,
    10,
    13.5,
    5,
    10,
    9,
    5,
    11,
    5,
    9,
    5.5,
    18.5,
    11,
    4,
    6.5,
]
assert (
    sum(size) == 202
    and round(mean(size), 2) == 8.78
    and median(size) == 9
    and round(1152 / 23) == 50
)
lung = {1, 2, 9, 11, 13, 16, 20}
bone = {1, 10}
assert len(lung | bone) == 8 and len(lung - bone) == 6
assert 2 + 9 - 1 == 10 and 17 + 2 + 4 == 23
assert (
    mean([61, 58, 37, 82, 46]) == 56.8
    and mean([8.1, 10, 15, 1]) == 8.525
    and mean([12, 6, 6, 220]) == 61
)
assert [round(100 * n / 86) for n in (53, 15, 18)] == [62, 17, 21]
assert [round(n * 12, 1) for n in (3.6, 7.4, 9.3)] == [43.2, 88.8, 111.6]
assert (
    2 + 3 + 2 + 32 == 39
    and 2 + 3 < 21
    and 14 + 4 == 18
    and 51 + 22 == 73
    and 86 - 76 == 10
)
assert [n for n in range(43) if round(100 * n / 42) == 69] == [29]
assert [n for n in range(10) if round(100 * n / 9, 1) == 66.7] == [6]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)
    primary(raw)
    citing(raw)
    print("Source replay passed")
print("33 pulmonary checks, 2 linked Xu checks, 15 citing leads. Human review pending.")
