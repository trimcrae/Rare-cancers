"""Recheck calculations, source links and the optional external archive."""

import json
import sys
from calendar import monthrange
from collections import Counter
from csv import DictReader
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

here = Path(__file__).resolve().parent
meta = json.loads((here / "sources.json").read_text())
ids = meta["identifiers"]
receipts = meta["items"]
main = ids["41321774"]["doi"]
linked = ids["18951519"]["doi"]


def read(name):
    with (here / (name + ".csv")).open(encoding="utf-8") as f:
        out = list(DictReader(f))
    assert all(all(r.values()) and None not in r for r in out)
    return out


checks = read("checks")
cover = read("coverage")
history = read("history")
passages = read("passages")


def interval(a, b):
    def edges(s):
        month = date.fromisoformat(s + "-01")
        return month, month.replace(day=monthrange(month.year, month.month)[1])

    f, l = edges(a)
    g, h = edges(b)
    return 12 * (g.year - f.year) + g.month - f.month, (g - l).days, (h - f).days


def chronology():
    assert interval("2015-03", "2019-10")[0] == 55
    assert interval("2017-11", "2019-10")[0] == 23
    assert interval("2019-08", "2019-10") == (2, 31, 91)
    assert interval("2019-10", "2020-01") == (3, 62, 122)
    assert interval("2019-10", "2020-05") == (7, 183, 243)
    assert interval("2019-10", "2024-11") == (61, 1828, 1887)
    assert interval("2020-01", "2024-11") == (58, 1736, 1795)
    assert interval("2020-05", "2024-11") == (54, 1615, 1674)
    assert (Decimal("4.1") / Decimal("2.5") - 1) * 100 == 64
    assert Decimal("76.5").quantize(Decimal(1), rounding=ROUND_HALF_UP) == 77
    assert round(71 / 176 * 100) == 40
    assert round(4 / 22 * 100) == 18


def validate():
    assert [r["id"] for r in checks] == [f"regress-{n:02d}" for n in range(1, 35)]
    assert Counter(r["report"] for r in checks) == {main: 31, linked: 3}
    assert {r["status"] for r in checks} == {
        "compatible",
        "conditional",
        "conflict_as_printed",
        "unresolved",
    }
    assert all(
        r["root"] == "antecedents-drilon-stability"
        and r["status"] == "conflict_as_printed"
        for r in checks
        if r["report"] == linked
    )
    assert len(cover) == 19 and {r["record"] for r in cover} == {"PMID:41321774"}
    assert {r["area"] for r in cover} == {
        "text",
        "results",
        "figures",
        "tables",
        "supplements",
        "linked sources",
    }
    assert [r["locator"] for r in cover if r["area"] == "figures"] == [
        "p2 Image 1",
        "p3 Image 2A–B",
        "p3 Image 3A–B",
        "p4 Image 4",
    ]
    assert {r["area"] for r in cover if r["outcome"] == "Not applicable"} == {
        "tables",
        "supplements",
    }
    assert len(passages) == 27 and all(
        r["url"] == ids[r["pmid"]]["pubmed_url"] for r in passages + history
    )
    assert all(r["receipt"] in receipts for r in passages)
    assert [r["link"] for r in passages[:21]] == [
        f"Carroll ref {n}" for n in range(1, 22)
    ]
    assert len({r["pmid"] for r in history}) == len(history) == 20
    assert max(int(r["year"]) for r in history) == 2021
    assert sum(int(r["cases"]) for r in history) == 21
    assert sum(int(r["cases"]) for r in history if int(r["year"]) > 1946) == 20
    assert (
        sum(
            int(r["cases"]) for r in history if r["pmid"] not in {"20985258", "9725297"}
        )
        == 19
    )
    assert [r["pmid"] for r in history if r["cases"] != "1"] == ["7954239"]
    assert [
        r["pmid"] for r in history if r["pmid"] in {s["pmid"] for s in passages[:21]}
    ] == ["19081840", "31182952", "33776697", "26434451"]
    assert sum(r["source"] == "additional" for r in history) == 9
    assert 2 + 3 + 2 + 32 == 39
    assert [round(x * 100 / 32) for x in [8, 13, 11]] == [25, 41, 34]
    assert {round(i * 100 / 21) for i in range(22)}.isdisjoint({25, 41, 34})


def text(x):
    return " ".join("".join(x.itertext()).split())


def require(s, *terms):
    for term in terms:
        assert term in s, term


def archive(folder):
    for k, rec in receipts.items():
        assert rec["url"] and rec["checked"]
        if "error" in rec:
            continue
        b = (folder / k).read_bytes()
        assert len(b) == int(rec["bytes"]) and sha256(b).hexdigest() == rec["sha256"], k

    def xml(k):
        return ET.parse(folder / k)

    def data(k):
        return json.loads((folder / k).read_bytes())

    def pubmed(k):
        return {p.findtext(".//PMID"): p for p in xml(k).findall(".//PubmedArticle")}

    r = xml("PMC12660641")
    assert r.findtext('.//article-id[@pub-id-type="doi"]') == main
    assert r.findtext('.//article-id[@pub-id-type="pmcid-ver"]') == "PMC12660641.1"
    sections = r.findall(".//body/sec")
    assert [s.findtext("title") for s in sections] == [
        "Introduction",
        "Case description",
        "Discussion",
        "Conclusion",
    ]
    assert [len(s.findall("p")) for s in sections] == [1, 8, 6, 1]
    assert not r.findall(".//table-wrap") and not r.findall(".//supplementary-material")
    figs = r.findall(".//fig")
    assert [z.findtext("label") for z in figs] == [f"Image {n}." for n in range(1, 5)]
    keys = {z.text.split("/")[-1] for z in xml("list").findall(".//{*}Key")}
    assert len(keys) == 8
    for j, x in enumerate(figs, 1):
        name = x.find("graphic").get("{http://www.w3.org/1999/xlink}href")
        assert name in keys and receipts[f"image{j}"]["url"].endswith("/" + name)
    require(text(figs[1]), "chondromyxoid sarcoma", "4X", "40X")
    require(text(figs[2]), "August 2019", "November 2024")
    assert "2020" not in text(figs[2])
    clinical = [
        [
            "March 2015",
            "5.5 cm",
            "6 cm",
            "R1 resection",
            "NR4A3 gene rearrangement",
            "did not receive adjuvant",
        ],
        ["March 2016", "2.5 cm", "sunitinib", "grade 1", "6 months", "4.1 cm"],
        [
            "August and November 2017",
            "five cycles",
            "atezolizumab",
            "grade 2",
            "11.9 cm",
            "negative for metastatic disease",
        ],
        [
            "February 2018",
            "trabectedin",
            "May 2018",
            "sub-centimetre",
            "August 2018",
            "15.8 cm",
            "stable pulmonary",
        ],
        ["declined", "April 2019", "no actionable"],
        ["August 2019", "18 cm", "enlarging bilateral lung"],
        ["October 2019", "18 cm", "Vascular invasion", "grade 2", "focally positive"],
        [
            "January 2020",
            "decrease",
            "May 2020",
            "full resolution",
            "November 2024",
            "no evidence of disease",
        ],
    ]
    for p, words in zip(sections[1].findall("p"), clinical, strict=True):
        require(text(p), *words)
    require(
        text(sections[2]),
        "77%–89%",
        "less than 20 cases",
        "since 1946",
        "7 months",
        "2 years",
    )
    require(text(r.find(".//abstract")), "more than 5 years post-surgery")
    papers = pubmed("pubmed")
    for ref, p in zip(r.findall(".//ref"), passages[:21], strict=True):
        pid = p["pmid"]
        assert ref.findtext('.//pub-id[@pub-id-type="pmid"]') == pid
        assert ref.findtext('.//pub-id[@pub-id-type="doi"]').lower() == ids[pid]["doi"]
        assert (
            papers[pid].findtext('.//ArticleId[@IdType="doi"]').lower()
            == ids[pid]["doi"]
        )
        if p["receipt"].startswith("r") and p["receipt"] != "r2a1":
            assert (
                xml(p["receipt"]).findtext('.//article-id[@pub-id-type="pmid"]') == pid
            )
    for pid in ["41321774", "18951519"]:
        assert papers[pid].find(".//CommentsCorrections") is None
    for key in ["updates", "r7upd"]:
        assert data(key)["message"]["total-results"] == 0
    assert data("cross")["message"]["is-referenced-by-count"] == 0
    assert (
        data("icite")["data"][0]["citation_count"] == data("oa")["cited_by_count"] == 0
    )
    assert not data("oc") and "linksetdbs" not in data("cited")["linksets"][0]
    assert {"41321774", "26434451"} <= set(pubmed("ecmeta"))
    assert "41321774" in pubmed("overlapmeta")
    assert "13363274" in pubmed("1956meta")
    require(
        text(papers["35144048"].find(".//Abstract")), "270", "76.5%", "2004 and 2015"
    )
    require(
        text(papers["32856598"].find(".//Abstract")),
        "1973-2016",
        "0.27",
        "0.16-0.47",
        "0.36",
        "0.19-0.69",
        "No treatment modality associated",
    )
    require(
        text(papers["31331701"].find(".//Abstract")),
        "26 patients",
        "23 met",
        "22 patients",
        "four (18%",
    )
    assert "31579002" in pubmed("r3note")
    require(text(papers["6166811"].find(".//Abstract")), "176", "71 (40%)")
    require(
        text(papers["26434451"].find(".//Abstract")),
        "25-year-old woman",
        "after biopsy",
        "1 year",
    )
    require(
        text(xml("r4").find(".//body")),
        "30 and 50%",
        "only two patients with episodes of recurrence",
    )
    require(text(xml("r14").find(".//body")), "60,000–100,000", "lymphoma")
    require(
        text(pubmed("chemo")["24345066"].find(".//Abstract")),
        "Ten patients are evaluable",
        "4 (40 %)",
    )
    require(
        text(pubmed("chemo")["24703573"].find(".//Abstract")),
        "Six patients had a Response",
    )
    h = pubmed("srmeta")
    assert set(h) == set(data("sr")["esearchresult"]["idlist"])
    for u in history:
        p = h[u["pmid"]]
        assert p.findtext(".//Language") == "eng"
        assert p.findtext(".//PubDate/Year") == u["year"]
        assert p.findtext(".//Author/LastName") == u["author"]
        assert "spontaneous regression" in text(
            p.find(".//ArticleTitle")
        ).lower().replace(chr(39), "")
        assert (p.find(".//Abstract") is None) == (u["pmid"] in {"20985258", "9725297"})
    require(
        text(h["7954239"].find(".//Abstract")),
        "two patients",
        "19-year-old",
        "11-year-old",
    )
    q = xml("r13")
    rr = [z for z in q.findall(".//table-wrap//tbody/tr") if len(z) == 8]
    assert len(rr) == 12 and sum("Ogihara" in text(z[0]) for z in rr) == 1
    assert "11/male" in text(rr[2][1]) and "Sugihara" in text(rr[9][0])
    assert [
        z.findtext('.//pub-id[@pub-id-type="pmid"]')
        for z in q.findall(".//ref")[1:11]
        if z.findtext("label") != "10"
    ] == [z["pmid"] for z in history[:9]]
    q = xml("r7")
    require(
        text(papers["18951519"].find(".//Abstract")),
        "32 evaluable courses",
        "25% of patients",
        "41% of patients",
        "34% of patients",
    )
    require(
        text(q.find(".//body")),
        "39 courses",
        "32 of these courses in 21 patients",
        "8 of 32 patients",
        "13 of 32 patients",
        "11 of 32 patietns",
    )
    t4, t5 = q.findall(".//table-wrap")[3:5]
    nums = [[int(text(v) or 0) for v in row[-3:]] for row in t4.findall(".//tr")[1:]]
    assert len(nums) == 21

    def totals(a):
        return list(map(sum, zip(*a, strict=True)))

    assert totals(nums[:6]) == nums[6] == [3, 5, 2]
    assert totals(nums[7:19]) == nums[19] == [8, 8, 6]
    assert totals([nums[6], nums[19]]) == nums[20] == [11, 13, 8]
    assert [text(x) for x in t5.findall(".//tr")[-1]] == [
        "Current study (32/21)",
        "0",
        "0",
        "21",
        "11",
    ]
    anchors = [
        "for 6 months occurring in only 25% of patients",
        "for more than six months in 25% of patients",
        "≥ 6 months in only 25% of cases",
        "no radiologic complete or partial responses in 21 patients",
        "25% for ≥ 6 months and in 41% for < 6 months",
        "no significant response to systemic treatment in 21 patients",
    ]
    for u, needle in zip(passages[21:], anchors, strict=True):
        x = xml(u["receipt"])
        assert x.findtext('.//article-id[@pub-id-type="pmid"]') == u["pmid"]
        (ref,) = [z.get("id") for z in x.findall(".//ref") if linked in text(z)]
        assert any(
            needle in text(p) and ref in {v.get("rid") for v in p.findall(".//xref")}
            for p in x.findall(".//body//p")
        )
    trials = data("ireland")
    assert trials["totalCount"] == len(trials["studies"]) == 12
    (study,) = [
        z
        for z in trials["studies"]
        if z["protocolSection"]["identificationModule"]["nctId"] == "NCT02458638"
    ]
    assert (
        study["protocolSection"]["referencesModule"]["references"][0]["pmid"]
        == "35305400"
    )
    assert (
        len(
            [
                z
                for z in study["protocolSection"]["contactsLocationsModule"][
                    "locations"
                ]
                if z["country"] == "Ireland"
            ]
        )
        == 2
    )
    require(json.dumps(study["resultsSection"]), "Known Translocation-Related Sarcomas")
    assert xml("tabxml").findtext('.//article-id[@pub-id-type="pmid"]') == "35305400"
    with ZipFile(folder / "tabsupp") as f:
        s = text(ET.fromstring(f.read("word/document.xml")))
    require(
        s,
        "5eKnown translocation related sarcomaAny sarcoma type",
        "5eKnown translocation-related sarcomas26 (6.0)28 (5.9)",
    )
    for src in [
        s,
        text(xml("tabxml").find(".//body")),
        json.dumps(study["resultsSection"]),
    ]:
        assert all(w not in src.lower() for w in ("myxoid", "nr4a3"))


validate()
chronology()
if len(sys.argv) > 1:
    archive(Path(sys.argv[1]))
print(
    "Carroll 31 checks, Drilon 3 linked percentages, 21 references, 6 reuse passages, 20 historical reports. Archive verified."
    if len(sys.argv) > 1
    else "Offline checks passed. Use the raw folder for original source verification."
)
