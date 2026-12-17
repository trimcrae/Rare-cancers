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


def build(p):
    return E.parse(p)


import re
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

pairs = [[2, 0, 0], [0, 11, 2], [0, 2, 20]]
v = [sum(r) for r in pairs]
w = [sum(r) for r in zip(*pairs)]
assert v == w == [2, 13, 22]
po = sum(pairs[i][i] for i in range(3)) / 37
pe = sum(a * b for a, b in zip(v, w)) / 37**2
assert round((po - pe) / (1 - pe), 3) == 0.792
assert sum([1, 14, 43, 38, 6, 26]) == sum([1, 14, 42, 38, 33]) == 128
assert (
    round(4700 / 52, 1) == 90.4
    and round(5800 / 128, 1) == 45.3
    and round(5700 / 128, 1) == 44.5
)
assert 21 + 10 + 7 + 4 + 3 + 3 + 2 + 14 == 64 and sum([1, 4, 1, 2, 2, 1, 1, 1, 1]) == 14
assert (
    205 + 38 + 89 == 332
    and 151 + 31 + 62 == 244
    and 134 + 117 == 194 + 27 + 19 + 11 == 251
)
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)
    for n in ["11368780", "9653615", "9031293", "12361930", "11821830"]:
        text = pdf(raw / ("pdf" + n)).lower()
        assert not re.search(r"extra.?skeletal myxoid|nr4a3|\bemcs?\b", text)
        assert E.parse(raw / ("xml" + n)).find(".//body") is not None
    x = E.parse(raw / "xml11368780")
    assert [r[-2:] for r in table(x, 3)[1:]] == [
        ["SD", "PD"],
        ["PD", "SD"],
        ["PD", "SD"],
        ["SD", "PD"],
    ]
    assert "1–60" in norm(x.find(".//table-wrap")) and "2–50" in norm(x.find("body"))
    x = E.parse(raw / "xml9653615")
    assert "47 (89.4%)" in str(table(x, 4)) and "43 (33.6%)" in str(table(x, 4))
    s = ZipFile(raw / "cancers-14-05234-s001.zip").read("Table S2.pdf")
    out = check_output(["pdftotext", "-layout", "-", "-"], input=s)
    assert b"1 14 42 38 33" in b" ".join(out.split())
    j = json.loads((raw / "yon").read_bytes())
    assert (
        j["protocolSection"]["designModule"]["enrollmentInfo"]
        == {"count": 130, "type": "ACTUAL"}
        and not j["hasResults"]
    )
    assert (
        "myxoinflammatory"
        in norm(E.parse(raw / "xml9031293").find(".//table-wrap")).lower()
    )
    for f in raw.glob("*.docx"):
        data = norm(E.fromstring(ZipFile(f).read("word/document.xml")))
        assert not re.search(r"extraskeletal myxoid|nr4a3", data, re.IGNORECASE)
    assert (
        json.loads((raw / "precr").read_bytes())["message"]["relation"][
            "is-preprint-of"
        ][0]["id"]
        == "10.1002/ijc.70403"
    )
print("Checked paired response and patient totals")
