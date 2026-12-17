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
import subprocess

rows = read("checks.csv")
assert [r["id"] for r in rows] == [f"routebr-{i:02}" for i in range(1, 56)]
assert Counter(r["report"] for r in rows).most_common(3) == [
    (d, n)
    for d, n in zip(
        (rows[0]["report"], rows[34]["report"], rows[21]["report"]),
        (21, 19, 13),
        strict=True,
    )
]
assert rows[17]["root"] == rows[32]["root"] == "mk-size"
assert rows[15]["status"] == "unresolved"
for k in (0, 21, 34):
    assert {
        r["area"] for r in read("coverage.csv") if r["record"] == rows[k]["report"]
    } == {"tables", "figures", "text", "supplements", "results", "linked sources"}
links = read("passages.csv")
assert len({i["record"] for i in links}) == 26
assert Counter(i["level"] for i in links) == {
    "passage": 12,
    "range": 3,
    "snippet": 2,
    "reference": 1,
    "index": 8,
}
assert 5 + 3 + 3 + 4 + 6 == 21 and round((15 / 9 - 1) * 100, 1) == 66.7
assert [12 * (2023 - y) + 8 - m for y, m in [(2014, 10), (2015, 3)]] == [106, 101]
assert 8 / 32 == 0.25 and 12 * 1.7 > 17.8 and 6 + 2 == 8 and 8 / 10 != 6 / 10
assert (
    round(4 / 26 * 100, 1) == 15.4
    and round(14 / 49 * 100) == 29
    and round(20 / 49 * 100) == 41
)
assert (21 + 19) / 3829 > 0.01
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    book = verify(raw)

    def j(k):
        return json.loads((raw / k).read_text())

    def pdf(k, form="-raw"):
        return subprocess.check_output(["pdftotext", form, str(raw / k), "-"]).decode()

    br = pdf("brazil", "-layout")
    ca = pdf("target18")
    ma = pdf("target21")
    assert [s.count(chr(12)) for s in [br, ca, ma]] == [8, 5, 7]
    assert (raw / "target21").read_bytes() == (raw / "issue21").read_bytes()
    for t, n, word in [(br, 3, "Figure"), (ca, 4, "FIGURA"), (ma, 5, "Figure")]:
        assert all(f"{word} {i}" in t for i in range(1, n + 1))
    for key, i in [("brcr", 0), ("18cross", 21), ("21cross", 34)]:
        assert j(key)["message"]["DOI"].lower() == rows[i]["report"]
    assert all(
        t in br
        for t in (
            "2163-",
            "Synaptophysin",
            "Fatal (6 months post-op)",
            "Limited response to CT [14]",
            "v695-v696",
            "23974",
            "00001.",
            "7.5 cm",
            "20.0 cm",
            "página",
        )
    )
    assert all(
        t in ca
        for t in (
            "18951519",
            "23978",
            "4,0 x 4,0 x 0,8",
            "anaplasia",
            "vimentina",
            "CD34 Negativa",
        )
    )
    simple = " ".join(ma.split())
    assert all(
        t in simple
        for t in (
            "9 nodules to 15",
            "73% increase",
            "1.7 years",
            "almost 10 years",
            "more than 9 years",
            "17.6 months",
            "7.9 months",
            "25% of patients",
            "(1998). Metastatic patterns",
        )
    )
    pub = {r["pmid"]: r for r in pmdata(raw / "brarticles")}
    for i, end, title in [
        ("10366144", "-00001", "ovarian"),
        ("10366145", "-00002", "117 cases"),
        ("18951519", "23978", "extraskeletal"),
        ("18980290", "23974", "hyalinizing"),
    ]:
        assert pub[i]["doi"].endswith(end) and title in pub[i]["title"].lower()
    assert "median tumor size was 7 cm" in norm(build(raw / "brarticles").getroot())
    for x in ("brpage", "folio"):
        results = {
            r["DOI"]: r
            for r in j(x)["message"]["items"]
            if re.search(r"v69[56]", r.get("page", ""))
        }
        assert set(results) == {f"10.1093/annonc/mdz283.0{i}" for i in range(27, 32)}
        assert [
            r["title"][0].split()[0]
            for r in results.values()
            if r["page"] == "v695-v696"
        ] == ["Pexidartinib"]
    assert [a["doi"].lower().split("org/")[-1] for a in j("adru")["results"]] == [
        "10.1186/2045-3329-3-16"
    ]
    assert (
        len(j("adrs")["results"]) == 1
        and "intimal sarcoma" in j("adrs")["results"][0]["title"].lower()
    )
    tab = list(build(raw / "PMC3879193").iter("table"))[1]
    assert "Age at time of chemotherapy" in norm(tab)
    ages = [int(norm(tr.findall("td")[2])) for tr in tab.iter("tr") if tr.findall("td")]
    assert len(ages) == 11 and (min(ages), max(ages)) == (38, 69)
    for k, n in (("trial", "NCT01330966"), ("trialemc", "NCT02066285")):
        x = j(k)["protocolSection"]
        assert x["identificationModule"]["nctId"] == n
        a, b = (
            x["eligibilityModule"]["eligibilityCriteria"]
            .lower()
            .split("exclusion criteria", 1)
        )
        assert "extraskeletal myxoid" in (b if k == "trial" else a)
    dr = norm(build(raw / "PMC2779719").find(".//body"))
    assert all(x in dr for x in ["1.7 years", "17.8 months", "25% (8 of 32 patients)"])
    assert all(
        j(k)["message"]["total-results"] == 0
        for k in ("brupdate", "18update", "21update")
    )
    assert [v["doi"].lower().split("org/")[-1] for v in j("18open")["results"]] == [
        rows[0]["report"]
    ]
    assert all(not j(k)["results"] for k in ("brforward", "21open"))
    assert [
        r["record"]
        for r in read("../additions/discovery.csv")
        if r["file"] == "reuse/oa"
    ] == [r["record"] for r in links]
    assert (
        len(j("oa")["results"]) == 26
        and len(j("sem")["data"]) == 23
        and len(j("oc")) == 19
    )
    for v in links:
        k = v["key"]
        assert book["items"][k]["sha256"]
        if v["level"] not in ("range", "passage"):
            continue
        if k.startswith("PMC"):
            tree = build(raw / k)
            assert any("chiusole" in norm(x).lower() for x in tree.iter("ref"))
            text = norm(tree.find(".//body"))
        elif k == "open3":
            text = (raw / k).read_text()
        else:
            text = pdf(k)
        assert not re.search(r"46[.,]1\s*%", text), k
print("55 comparisons and 26 citation links with 15 located contexts")
