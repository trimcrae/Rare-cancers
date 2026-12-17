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


from math import exp
from zipfile import ZipFile


def rounded(num, den):
    return round(num * 100 / den, 1)


assert [n for n in range(104, 257) if rounded(104, n) == 60.8] == [171]
assert rounded(104, 255) == 40.8
assert [[n for n in range(256) if rounded(n, 255) == y] for y in [82.7, 14.1]] == [
    [211],
    [36],
]
assert 255 - 211 - 36 == 254 - 211 - 35 == 8
assert not [(a, b) for b in range(1, 27) for a in range(b + 1) if rounded(a, b) == 34.7]
assert rounded(9, 26) == 34.6
assert [
    rounded(n, d) for n, d in [(103, 146), (55, 82), (21, 26), (76, 108), (179, 254)]
] == [70.5, 67.1, 80.8, 70.4, 70.5]
data = [[103, 43], [55, 27], [21, 5]]
stat = sum(
    (x - total * col / 254) ** 2 / (total * col / 254)
    for row in data
    for total in [sum(row)]
    for x, col in zip(row, [179, 75])
)
assert round(stat, 5) == 1.78048 and round(exp(-stat / 2), 4) == 0.4106
assert (73 + 69) + (19 + 14 + 13 + 12 + 6 + 5) + 40 == 251
assert 252 - 142 - (19 + 14 + 13 + 12 + 6 + 5) == 41
assert len(read("checks.csv")) >= 10


def table(doc, n):
    return [
        [norm(x) for x in row]
        for row in doc.findall(".//table-wrap")[n - 1].findall(".//tr")
    ]


if len(sys.argv) > 1:
    import pymupdf

    raw = Path(sys.argv[1])
    verify(raw)
    a, b = [E.parse(raw / ("PMC" + v)) for v in ["6886464", "9092704"]]
    assert all("NCT03058406" in norm(doc.getroot()) for doc in (a, b))
    j = json.load((raw / "ctg").open())["protocolSection"]["designModule"]
    assert j["studyType"] == "OBSERVATIONAL" and j["enrollmentInfo"] == {
        "count": 256,
        "type": "ACTUAL",
    }
    assert "extra-skeletal myxochondrosarcoma" in norm(a.find(".//body"))
    for file, needle in [("6886464pdf", "60.8%"), ("9092704pdf", "34.7%")]:
        assert needle in "".join(
            "".join(
                p.get_text() for p in pymupdf.open(raw / file, filetype="pdf")
            ).split()
        )
    assert all(
        v in norm(a.find(".//body"))
        for v in ["104 patients (60.8%)", "remaining 14.1%", "82.7%"]
    )
    assert all(
        v in norm(b.find(".//body"))
        for v in ["0.4106", "55/82", "(34.7%)", "fifth-line"]
    )
    assert any(r[:4] == ["4", "12 (8.2)", "10 (9.3)", "22 (8.7)"] for r in table(b, 1))
    assert any(r[1:] == ["10 (6.8)", "25 (23.1)", "35 (13.8)"] for r in table(b, 2))
    assert any(
        r[1:]
        == [
            "120 (82.2)",
            "103 (70.5)",
            "92 (85.2)",
            "76 (70.4)",
            "212 (83.5)",
            "179 (70.5)",
        ]
        for r in table(b, 5)
    )
    with ZipFile(raw / "supp") as z:
        s = E.fromstring(z.read("word/document.xml"))
        rows = [[norm(c) for c in tr.findall("{*}tc")] for tr in s.findall(".//{*}tr")][
            2:
        ]
    assert rows[8] == [
        "Extraskeletal myxoid chondrosarcoma",
        "1",
        "0",
        "0",
        "1",
        "1",
        "0",
        "0",
        "0.0",
        "100.0",
        "1",
        "8.0 (– – –)",
    ]
    assert len(rows) == 28
    sub = [
        sum(int(r[i]) for r in rows if r[i].isdigit())
        for i in [1, 2, 3, 4, 5, 6, 7, 10]
    ]
    resp = table(b, 4)
    surv = table(b, 3)
    for j in range(1, 8):
        assert int(resp[4][j]) - sum(int(v[j]) for v in resp[-6:]) == sub[j - 1]
    assert [int(v[1]) for v in surv[-6:]] == [19, 14, 13, 12, 6, 5]
    assert sub[0] == 35 and sub[-1] == 40 and int(surv[3][1]) == 110
    print("Rare subgroup response and duration residuals", sub)
print("Eribulin surveillance checks passed")
