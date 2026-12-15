"""Test inventory compatibility and audit linked public article records."""

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent


def rows(k):
    with (base / k).open() as f:
        return list(csv.reader(f))[1:]


def norm(x):
    return x.lower().replace("-", " ")


inv = Counter({norm(d): int(n) for i, d, n in rows("inventory.csv")})
assert len(inv) == len(rows("inventory.csv")) == 102 and inv.total() == 694
before, after = Counter(), Counter()
for i, j, n in rows("changes.csv"):
    before[norm(i)] += int(n)
    after[norm(j)] += int(n)
assert before.total() == after.total() == 62
assert (
    after <= inv
    and (before - inv).total() == 17
    and (before - inv)["renal cell carcinoma nos"] == 3
)
orig = inv - after + before
assert orig.total() == 694
d = "extraskeletal myxoid chondrosarcoma"
assert [orig[d], before[d], after[d], inv[d]] == [5, 0, 2, 7]
assert [i for i, j, n in rows("changes.csv") if norm(j) == d] == [
    "Myxofibrosarcoma",
    "Sarcoma NOS",
]
assert [
    sum(int(n) for k, l, n in rows("totals.csv") if k == key)
    for key in ["sex", "stage"]
] == [692, 694]
assert [len(rows(f + ".csv")) for f in ["screen", "related", "registries"]] == [
    31,
    25,
    6,
]
assert sum("EuropePMC" in x[1] or "S2" in x[1] for x in rows("screen.csv")) == 17
assert [
    r[0] for r in rows("screen.csv") if r[0] == "41323055" and r[1] == "EuropePMC S2"
] == ["41323055"]
print(
    "Warsaw routes checked. Assuming a final inventory, 5 + 2 = 7. No individual site linkage."
)
if len(sys.argv) > 1:
    from zipfile import ZipFile

    from lxml import etree as et

    def clean(t):
        return " ".join("".join(t.itertext()).split())

    def table(t):
        return [[clean(c) for c in r.xpath("td")] for r in t.xpath(".//tbody/tr")]

    def count(s):
        return int(s.split()[0])

    def extract(raw):
        z = et.fromstring(
            ZipFile(raw / "PMC12529307_mmc5.docx").read("word/document.xml")
        )
        inv = [[clean(c) for c in tr.findall("{*}tc")] for tr in z.findall(".//{*}tr")][
            1:
        ]
        t = et.parse(str(raw / "PMC12529307"))
        a, b, _c = map(table, t.xpath("//table-wrap"))
        return {
            "inventory.csv": [["row", "label", "n"]]
            + [[n, d, str(count(k))] for n, d, k in inv],
            "changes.csv": [["original", "corrected", "n"]]
            + [[i, j, str(count(n))] for i, j, n in b[1:]],
            "totals.csv": [["variable", "label", "n"]]
            + [
                [key, r[0], str(count(r[1]))]
                for key, vals in [("sex", a[2:5]), ("stage", a[6:])]
                for r in vals
            ],
        }

    def screen(raw):
        def j(k):
            return json.loads((raw / k).read_text())

        result = [["PMID", "routes", "PMCID", "shared_surnames", "title"]]
        byid = {}
        for key in ["pub", "pub2"]:
            for a in et.parse(str(raw / key)).xpath("//PubmedArticle"):
                id = a.findtext(".//PMID")
                byid[id] = a
        for id, a in sorted(byid.items()):
            routes = [
                k for k in ["q0", "q1", "q2"] if id in j(k)["esearchresult"]["idlist"]
            ]
            if id in [x["id"] for x in j("cites")["citationList"]["citation"]]:
                routes.append("EuropePMC")
            if id in [
                x["citingPaper"]["externalIds"].get("PubMed")
                for x in j("semantic")["data"]
            ]:
                routes.append("S2")
            names = {
                x.lower().replace("ł", "l")
                for x in a.xpath(".//Author/LastName/text()")
            } & {"spalek", "teterycz", "rutkowski", "borkowska", "poleszczuk"}
            result.append(
                [
                    id,
                    " ".join(routes),
                    a.findtext('.//ArticleId[@IdType="pmc"]') or "",
                    " ".join(sorted(names)),
                    clean(a.find(".//ArticleTitle")),
                ]
            )
        ep = [["id", "queries", "PMCID", "title"]]
        records = {}
        for k in ["ep1", "ep2"]:
            for row in j(k)["resultList"]["result"]:
                records.setdefault(row["id"], [[], row])[0].append(k)
        for id, (q, r) in sorted(records.items()):
            ep.append([id, " ".join(q), r["pmcid"], r["title"]])
        ct = [["id", "search", "title"]]
        for k in ["ct0", "ct1"]:
            for r in j(k)["studies"]:
                x = r["protocolSection"]["identificationModule"]
                ct.append([x["nctId"], k, x["briefTitle"]])
        return {"screen.csv": result, "related.csv": ep, "registries.csv": ct}

    raw = Path(sys.argv[1])
    for k, r in json.loads((base / "sources.json").read_text()).items():
        if "sha256" in r:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == r["sha256"]
    for k, v in (extract(raw) | screen(raw)).items():
        assert v[1:] == rows(k)

    def x(k):
        return et.parse(str(raw / k))

    def j(k):
        return json.loads((raw / k).read_text())

    for key in ["PMC8848098", "PMC12351170"]:
        assert "KB/9/2011" in clean(x(key).getroot())
    assert "melanoma" in clean(x("PMC12351170").find(".//abstract")).lower()
    assert "2010 and 2021" in clean(x("PMC8848098").find("body"))
    assert j("dxref")["message"]["page"] == "S877-S878"
    assert [r["family"] for r in j("dxref")["message"]["author"]] == [
        "Spalek",
        "Borkowska",
        "Madejek",
        "Kiprian",
        "Rutkowski",
    ]
    assert all(
        j(k)["message"]["total-results"] == 0 for k in ["update", "upd1", "upd2"]
    )
    for k in ["ct0", "ct1"]:
        assert len(j(k)["studies"]) == j(k)["totalCount"]
    doc = x("PMC12529307")
    text = clean(doc.find("body"))
    for term in [
        "Ninety distinctive",
        "NR4A3 (4 tumors)",
        "2008 to 2023",
        "Poland (n = 1)",
    ]:
        assert term in text
    assert "Warsaw" in clean(doc.find("front"))
    assert len(table(doc.xpath("//table-wrap")[2])) == 17
    assert d not in clean(doc.xpath("//table-wrap")[2]).lower()
    doc = x("PMC12659415")
    assert "35186124" in clean(doc.xpath('//ref[@id="B13"]')[0])
    text = clean(doc.find("body"))
    for term in [
        "September 2023",
        "two abdominal lesions",
        "May 2024",
        "new 12-mm nodule",
        "December 2024",
        "March 2025",
        "complete response of four nodules",
        "6 mm vs. 16 mm",
        "10-mm nodule of the left abdominal wall",
    ]:
        assert term in text, term
    print("Source hashes, citation, search results and primary tables verified")
