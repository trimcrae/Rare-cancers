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


import subprocess
from collections import Counter
from statistics import median


def audit(raw=None):
    checks = read("checks.csv")
    assert [c["id"] for c in checks] == [f"ews-{i:02}" for i in range(1, 28)]
    assert all(all(c.values()) for c in checks)
    coverage = read("coverage.csv")
    versions = ["10.12688/f1000research.24808." + str(i) for i in (1, 2)]
    for k in ("PMID:21204019", "DOI:" + versions[0], "PMID:33796273"):
        assert {r["area"] for r in coverage if r["record"] == k} == {
            "text",
            "tables",
            "figures",
            "supplements",
            "linked sources",
            "results",
        }
    cases = read("exclusions.csv")
    assert len(cases) == len({x["pmid"] for x in cases}) == 39
    assert sum(int(x["cases"]) for x in cases) == 450
    assert sum("2" in x["criteria"] for x in cases) == 8
    lacking = [x for x in cases if "3" in x["criteria"]]
    assert len(lacking) == 28 and sum(int(x["cases"]) for x in lacking) == 168
    ages = [int(r["age"]) for r in read("ages.csv") for _ in range(int(r["count"]))]
    assert sum(y <= 18 for y in ages) == 1
    for delta, r in enumerate(read("counts.csv")):
        if delta:
            ages.remove(26)
        assert (len(ages), 14 - delta, 6, median(ages)) == tuple(
            float(r[k]) for k in ("rows", "male", "head_neck", "median")
        )
    assert [round(100 * x / 25) for x in (14, 6)] == [56, 24]
    assert [round(100 * x / 24, 1) for x in (13, 6)] == [54.2, 25]
    assert (
        sum([52, 24, 14, 2, 1]) == 93 and round(4 / 24 * 100, 1) == 16.7 and 2 + 3 == 5
    )
    responses = [int(r["count"]) for r in read("response.csv")]
    cr, pr, sd, pd, unknown = responses
    n = sum(responses)
    assert n == 128 and pd == 27
    assert [
        round(100 * x / y, 1)
        for x, y in [(cr + pr, n), (cr + pr, n - unknown), (cr + pr + sd, n)]
    ] == [19.5, 24.5, 58.6]
    assert round(100 * (cr + pr) / n) == 20
    assert [round(weeks * 7 * 12 / 365.25, 2) for weeks in (23.7, 67.3)] == [
        5.45,
        15.48,
    ]
    # Even independent rounding at both ends cannot reconcile a common weeks/month factor.
    assert 23.75 / 5.55 < 67.25 / 14.75
    tx = read("treatments.csv")
    assert len(tx) == 12 and round(100 * 60 / 227) == int(tx[0]["orr_percent"])
    assert round(100 * (5 + 85) / 317, 1) == float(tx[2]["orr_percent"])
    assert tx[8]["orr_percent"] == "58.6"
    passages = read("passages.csv")
    assert len(passages) == 5
    if raw is None:
        return
    book = verify(raw)

    def xml(k):
        return E.parse(raw / k).getroot()

    def j(k):
        return json.loads((raw / k).read_text())

    def pdf(k):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(raw / k), "-"], text=True
        ).split("\f")

    def rowlist(d, i):
        return [
            [norm(c) for c in r.findall("./td")]
            for r in d.findall("./body//table-wrap")[i - 1].findall(".//tbody/tr")
        ]

    def ref(d, n):
        return norm(
            d.findall("./back/ref-list/ref")[n - 1].find(
                './/pub-id[@pub-id-type="pmid"]'
            )
        )

    def segment(k):
        return norm(xml(k).find("body"))

    ew = pdf("sprpdf")
    assert (
        len(ew) == 9
        and "TEC (chondrosarcoma)" in ew[0]
        and "clear cell sarcoma" in ew[0]
    )
    assert all("Figure " + str(i) + "." in ew[p] for i, p in enumerate([1, 2, 4, 5], 1))
    assert "Table 1 Data" in ew[3] and not re.search(
        r"\b(?:EMC|NR4A3)\b|extraskeletal|chondrosarcoma",
        "".join(ew[1:]),
        re.IGNORECASE,
    )
    sig = pdf("sigpdf")
    assert (
        "one of each in two patients" in sig[1]
        and "lioid sarcomas in two patients" in sig[6]
    )
    assert all(
        re.search(r"26\s+M\s+" + site, sig[3]) for site in ("Wrist", "Lymph node")
    )
    assert [j("updates" + str(i))["message"]["total-results"] for i in range(3)] == [
        0,
        1,
        0,
    ]
    assert j("updates1")["message"]["items"][0]["update-to"][0]["type"] == "new_version"
    assert j("upd112b")["message"]["items"][0]["update-to"][0]["type"] == "erratum"
    assert j("upd135b")["message"]["total-results"] == 0
    assert len(xml("a1list").findall(".//{*}Key")) == 8
    x, y = [xml(z) for z in ["PMC7968524", "PMC7968524.2"]]
    assert [
        i
        for i, (r, t) in enumerate(zip(rowlist(x, 1), rowlist(y, 1), strict=True), 1)
        if r != t
    ] == [2, 3]
    assert all(rowlist(x, i) == rowlist(y, i) for i in (2, 3, 4))
    assert ref(x, 139) == ref(x, 127) == ref(y, 127) == "20951942"
    assert all(ref(x, i) == ref(y, i) for i in range(1, 139))
    for i, d in enumerate((x, y)):
        assert (
            d.findtext('./front/article-meta/article-id[@pub-id-type="doi"]')
            == versions[i]
        )
        pages = pdf("apdf" + str(i + 1))
        assert all(
            "Table " + str(n) + "." in pages[p] for n, p in enumerate([1, 3, 4, 5], 1)
        )
        assert len(d.findall("./back/ref-list/ref")) == 141 - i
        assert (
            len(d.findall("./body//table-wrap")) == 4
            and not d.findall("./body//fig")
            and not d.findall("./body//supplementary-material")
        )
        assert (
            "Complete loss" in rowlist(d, 1)[1]
            and d.findall("./body//table-wrap")[0]
            .findall(".//tbody/tr")[1]
            .find("td")
            .get("rowspan")
            == "11"
        )
        assert "80 – 90%" in rowlist(d, 1)[7][-1] and ref(d, 25) == "30534357"
        ex = rowlist(d, 2)
        assert [(v[j - 3], v[j - 2], v[j]) for v in ex for j in (4, 9) if v[j]] == [
            (r["pmid"], r["cases"], r["criteria"]) for r in cases
        ]
        assert [sum(int(v[j]) for v in ex if v[j]) for j in (2, 7)] == [354, 96]
        pop = rowlist(d, 3)
        assert "greater than 18" in norm(
            d.findall("./body//table-wrap")[2].find("caption")
        )
        assert (
            sum(bool(v[0]) for v in pop) == 18
            and len(pop) == 25
            and sum("M" in v[3] for v in pop) == 14
        )
        assert sum(v[4] in {"brain", "eye", "nasal", "scalp", "oral"} for v in pop) == 6
        assert Counter(int(r[3].split()[0]) for r in pop) == Counter(
            {int(r["age"]): int(r["count"]) for r in read("ages.csv")}
        )
        assert pop[17][1] == ref(d, 107) == "16528370" and [
            r[3:5] for r in pop[17:19]
        ] == [["26 M", "wrist"], ["26 M", "lymph"]]
        for v, r in zip(rowlist(d, 4), tx, strict=True):
            assert v[-4:] == [
                r[k] for k in ("orr_percent", "pfs_months", "os_months", "reference")
            ]
            refs = [113, 114, 115] if v[-1].startswith("113") else [int(v[-1])]
            assert ",".join(ref(d, w) for w in refs) == r["pmid"]
    assert "82–90%" in segment("PMC6280406") and "INI1" not in segment("PMC6280406")
    assert "retained in this case as well as four additional cases" in segment(
        "PMC4015728"
    )
    assert "refusal to undergo NR4A3 testing" in segment("PMC12750061")
    assert "90 [28%] of 317" in segment("PMC7771354")
    assert "specifically binds PDGFRα" in segment(
        "PMC5647653"
    ) and "also detecting PDGFRβ" in segment("PMC5647653")
    assert all(
        v in segment("PMC5622179")
        for v in ["23·7 weeks", "67·3 weeks", "25 (20%) of 128"]
    )
    assert [int(r[-1].split()[0]) for r in rowlist(xml("PMC5622179"), 2)] == responses
    assert [len(j(k)["results"]) for k in ("oaf", "oax")] == [40, 3]
    assert [len(xml(k).findall(".//Link/Id")) for k in ("pf", "px")] == [24, 2]
    meta = list(pmdata(raw / "pmcf"))
    assert len(meta) == 34
    files = [z["pmcid"] for z in meta if (raw / z["pmcid"]).is_file()]
    assert len(files) == 24
    found = set()
    for f in files:
        z = xml(f)
        for tag in ["p", "tr"]:
            for v in z.findall("./body//" + tag):
                if re.search(
                    r"chondrosarcoma|NR4A3|EWS/TEC|\bEMC\b|58[.·]6%",
                    norm(v),
                    re.IGNORECASE,
                ):
                    found.add(f)
    assert found == {r["pmcid"] for r in passages}
    assert "15 cases with DNA sequencing data" in segment("PMC9712236")
    assert "can include" in segment("PMC11741094")
    for k, phrases in [
        (
            "clinicalq",
            ["4 EMCS showed no SMARCB1", "24 extraskeletal myxoid", "INI1 (7/7)"],
        ),
        ("annpub", ["no significant difference in overall survival"]),
        ("pmrefs100", ["median time to progression was 4 months"]),
    ]:
        assert all(phrase in norm(xml(k)) for phrase in phrases)
    assert book["identifiers"]["16528370"].endswith("/16528370/")


if __name__ == "__main__":
    audit(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
    print(
        "Verified 27 comparisons, 12 treatment rows and case-unit sensitivity"
        + (" with original source checks." if len(sys.argv) > 1 else " offline.")
    )
