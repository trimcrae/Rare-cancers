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


import subprocess
from collections import defaultdict
from zipfile import ZipFile

rows = read("checks.csv")
assert [x["id"] for x in rows] == [f"panrev-{i:02}" for i in range(1, 42)]
assert Counter(x["report"] for x in rows) == {
    "10.5227/skincancer.17.279": 11,
    "pmid:41055792": 28,
    "pmid:36376703": 2,
}
assert rows[6]["root"] == rows[7]["root"] and rows[1]["root"] == rows[11]["root"]
assert rows[26]["root"] == rows[29]["root"] == "wang-kitnegative"
refs = read("references.csv")
links = read("forward.csv")
trials = read("trials.csv")
assert [r["ref"] for r in refs] == [f"CR{i}" for i in range(1, 143)]
assert refs[138]["locations"] == "S8.2" and refs[138]["record"] == rows[0]["report"]
assert len(links) == 9 and [
    sum(x[k] == "yes" for x in links) for k in ("epmc", "semantic")
] == [4, 6]
assert (
    len(trials) == 5
    and trials[-1]["count"] == "0"
    and trials[-1]["status"] == "WITHDRAWN"
)


def pc(a, b):
    return round(100 * a / b, 1)


assert 1988 + 13 == 2001 == 1988 + 3 + 10 and 1988 + 12 < 2001 and 19 * 2 == 38
assert (pc(10, 15), pc(11, 15), pc(12, 16)) == (66.7, 73.3, 75)
assert (pc(12, 13), pc(12, 41), pc(26, 44), pc(11, 15), pc(34, 44)) == (
    92.3,
    29.3,
    59.1,
    73.3,
    77.3,
)
assert (pc(20, 49), pc(4, 26), pc(373, 439), pc(40, 83), pc(35, 76)) == (
    40.8,
    15.4,
    85,
    48.2,
    46.1,
)
assert [pc(a, 31) for a in (28, 26, 12, 7)] == [90.3, 83.9, 38.7, 22.6]
assert (
    4 + 16 + 2 == 22 == 23 - 1
    and pc(4, 22) == 18.2
    and [pc(a, 26) for a in (9, 6, 5)] == [34.6, 23.1, 19.2]
)
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)

    def j(k):
        return json.loads((raw / k).read_bytes())

    case = subprocess.check_output(
        ["pdftotext", "-raw", str(raw / "yoshipdf"), "-"]
    ).decode()
    t = "".join(case.split())
    for w in (
        "Oneyearlater,thesubcutaneoustumorhaddisappeared",
        "初診の13年前",
        "平成12年",
        "合計38Gray",
        "5×2×5cm",
        "1年後には表面への突出はほぼなくなり4×2×3cmの皮下腫瘤",
        "残存している腫瘍の摘出",
        "肺転移に対する化学療法",
    ):
        assert w in t, w
    assert all(
        j(k)["message"]["total-results"] == 0 for k in ("updates", "youp", "upd40")
    )
    assert len(j("ysem")["data"]) == 1
    a = E.parse(raw / "PMC12504171")
    b = norm(a.find(".//body"))
    assert (
        "13 years after initial diagnosis" in b
        and "consistently negative for KIT" in b
        and "RB1" not in b
    )
    from lxml import etree

    z = etree.parse(str(raw / "PMC12504171"))
    spots = defaultdict(list)
    for i, s in enumerate(z.xpath("//article-meta/abstract|//body//sec|//back//sec")):
        for h, p in enumerate(
            s.xpath(
                ".//p[not(ancestor::table-wrap or ancestor::fig or ancestor::list-item or ancestor::boxed-text)]"
            ),
            1,
        ):
            if p.xpath("ancestor::sec|ancestor::abstract")[-1] != s:
                continue
            for x in p.xpath('.//xref[@ref-type="bibr" and not(ancestor::table-wrap)]'):
                spots[x.get("rid")].append(f"S{i}.{h}")
    for f in z.iter("table-wrap"):
        for i, tr in enumerate(f.iter("tr")):
            for x in tr.xpath('.//xref[@ref-type="bibr"]'):
                spots[x.get("rid")].append(f"{f.get('id')}.{i}")
    for r, x in zip(refs, a.iter("ref"), strict=True):
        assert r["ref"] == x.get("id") and set(r["locations"].split()) == set(
            spots[r["ref"]]
        ), r["ref"]
        assert any(
            norm(i).lower() in r["indexed_source"].lower() for i in x.iter("pub-id")
        ) or (
            r["ref"] in ("CR6", "CR128") and r["indexed_source"][16:] in norm(x).lower()
        ), r["ref"]
    s = norm(E.parse(raw / "PMC7771031").find(".//body"))
    assert all(
        t in s
        for t in [
            "completion date of local therapy",
            "28 months (range 3–154 months)",
            "73% and 69%",
            "n=12, 92%",
        ]
    )
    pm = {
        v.findtext(".//PMID"): norm(v.find(".//Abstract"))
        for k in ("refs0", "refs50", "refs100")
        for v in E.parse(raw / k).iter("PubmedArticle")
    }
    for key, needles in [
        ("36825763", ["(77%)", "(59%)", "11 were metastatic", "improved prognosis"]),
        ("36376703", ["CD117 (84%)", "22.6% and 38.7%"]),
        ("29327709", ["Twenty-eight of the 31", "at least 5%"]),
    ]:
        assert all(t in pm[key] for t in needles), key
    with ZipFile(raw / "g40slides") as f:
        assert "CD117" in "".join(
            norm(E.fromstring(f.read(f"ppt/slides/slide{i}.xml"))) for i in (1, 2)
        )
    for r in trials:
        v = j(r["id"])
        m = v["protocolSection"]
        s = m["statusModule"]
        e = m["designModule"]["enrollmentInfo"]
        assert (
            s["overallStatus"] == r["status"]
            and r["updated"] == s["lastUpdatePostDateStruct"]["date"]
        )
        assert (
            str(e["count"]) == r["count"]
            and e["type"] == r["kind"]
            and r["posted"] == str(v["hasResults"])
        )
        assert r["measure"] == m["outcomesModule"]["primaryOutcomes"][0]["measure"]
    assert s["whyStopped"] == "Lack of funding"
    assert {v["id"] for v in j("cites")["results"]} == {v["openalex"] for v in links}
print("41 comparisons, 142 reference locations, 9 forward leads and 5 trial rows")
