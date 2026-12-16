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


from math import comb


def prob(n, i, p):
    return comb(n, i) * p**i * (1 - p) ** (n - i)


def power(p):
    return sum(
        prob(21, i, p) * prob(20, j, p)
        for i in range(2, 22)
        for j in range(21)
        if i + j >= 5
    )


assert round(power(0.05), 5) == 0.04567 and round(power(0.2), 5) == 0.90166
assert (
    53 - 1 - 1 == 25 + 26 == 37 + 13 + 1 == 51
    and 52 - 4 == 21 + 21 + 6 == 18 + 21 + 9 == 48
)
assert (
    5 + 4 + 3 + 3 + 2 + 1 + 1 + 1 + 1 == 21 and 1 + 21 + 26 == 48 and 21 - 10 + 26 == 37
)
weeks = [58, 24, 68, 67, 28, 16, 70, 51, 18, 17]
assert 2 + 4 + 4 == sum(x >= 16 for x in weeks) == 10
assert 2 + 3 + 2 == sum(x >= 24 for x in weeks) == 7 and sum(x > 24 for x in weeks) == 6
assert 40 + 40 + 6 == 86 and 24 - 3 == 10 + 11 == 21
rows = read("safety.csv")
assert len(rows) == 18 and len(read("checks.csv")) == 16
bad = []
overlap = {}
for row in rows:
    for k in ("low", "g3", "g4", "total"):
        if round(100 * int(row[k]) / 52) != int(row["pct_" + k]):
            bad.append((row["event"], k))
    n = sum(int(row[k]) for k in ("low", "g3", "g4")) - int(row["total"])
    if n:
        overlap[row["event"]] = n
assert bad == [("Anemia", "total")] and overlap == {"Mucositis": 4}
if len(sys.argv) == 2:
    from lxml import html

    raw = Path(sys.argv[1])
    verify(raw)
    article = next(pmdata(raw / "pm"))
    assert article["pmid"] == "19451429" and article["pmcid"] == "PMC2716937"
    assert {r["report"] for r in read("checks.csv")} == {article["doi"]}
    a = html.parse(str(raw / "pmc"))

    def txt(e):
        return " ".join(" ".join(e.itertext()).split())

    t = txt(a.getroot())
    for term in [
        "53 patients with advanced",
        "52 patients received",
        "anemia (8%)",
        "neutropenia (11%)",
        "three",
        "at least five RECIST responses",
        "Extraskeletal myxoid chondrosarcoma",
        "17 to 70+ weeks",
        "86 lesions",
        "10 to 14 days",
        "one cycle",
    ]:
        assert term in t, term
    ts = [
        [[txt(e) for e in r.xpath("./td|./th")] for r in h.xpath(".//tr")]
        for h in a.xpath("//table")
    ]
    assert [r for r in ts[4] if len(r) == 9 and r[1].isdigit()] == [
        list(r.values()) for r in rows
    ]
    assert [int(r[-2]) for r in ts[1][3:]] == [2, 3, 2, 6]
    assert [int(r[3].rstrip("+")) for r in ts[2][2:]] == weeks
    assert ts[2][1][1:4] == ["DSRCT", "PR", "56"]
    assert [r[3] for r in ts[3][2:]] == ["10/21", "11/21", "0/21"]
    j = json.loads((raw / "registry").read_text())["resultsSection"][
        "outcomeMeasuresModule"
    ]["outcomeMeasures"][0]
    assert [
        int(r["categories"][0]["measurements"][0]["value"]) for r in j["classes"]
    ] == [1, 21, 26]
print("Reconciled exposure, landmarks and 18 safety rows")
