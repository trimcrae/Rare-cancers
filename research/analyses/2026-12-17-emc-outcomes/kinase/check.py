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
from math import comb, exp, log, sqrt

trials = ["33203665", "21751200"]
uk = "38734790"
refs = read("references.csv")
edges = read("forward.csv")
tests = read("checks.csv")
assert len(tests) == 69
assert [r["id"] for r in tests] == [f"kinase-{n:02}" for n in range(1, 70)]
assert Counter(r["report"] for r in refs) == dict(zip(trials, [35, 26], strict=True))
assert sum(bool(r["pmid"]) for r in refs) == 59
assert Counter(r["trial"] for r in edges) == dict(zip(trials, [115, 64], strict=True))
assert len({r["pmid"] for r in edges}) == 176
assert len({r["pmcid"] for r in edges if r["xml"] == "yes"}) == 155
assert sum(bool(r["paragraphs"]) for r in edges) == 137
assert len({(r["trial"], r["pmid"]) for r in edges}) == 179
copies = {
    "39245737": 139,
    "40927310": 18,
    "41020828": 26,
    "35800372": 32,
    "36686827": 29,
}
assert {r["report"][5:] for r in tests if r["domain"] == "Precision reuse"} == set(
    copies
)
assert len({r["root"] for r in tests if r["domain"] == "Precision reuse"}) == 1


def stage(p):
    return sum(
        comb(15, i) * comb(10, j) * p ** (i + j) * (1 - p) ** (25 - i - j)
        for i in range(1, 16)
        for j in range(11)
        if i + j >= 4
    )


assert round(stage(0.05), 5) == 0.03361 and round(stage(0.25), 5) == 0.90079
assert 51 - 13 - 1 == 37 == 19 + 10 + 8
best = [[1, 0, 1], [8, 2, 5], [9, 6, 1], [1, 2, 1]]
assert [sum(r) for r in best] == [2, 15, 16, 4]
assert [sum(r) for r in zip(*best, strict=True)] == [19, 10, 8]
assert 1 + 14 + 16 + 4 == 35 and round(17 / 37 * 100) == 46 and 17 / 51 > 0.2
assert 0.094 < 1 - 0.025 ** (1 / 37) < 0.095
assert [round(100 * sum(t) / 37) for t in ((8, 3, 7), (8, 3, 5), (7, 2, 3))] == [
    49,
    43,
    32,
]
assert 19 - 3 + 72 - 20 == 68 and 52 - 3 == 49 and 52 - 45 == 7
assert 40 + 4 + 3 + 5 == 52 and 1 + 5 + 33 + 7 == 46 and 25 + 10 + 5 == 40
assert (round(6 / 46 * 100), round(12 / 58 * 100)) == (13, 21)
# Ordered events and intervening censors from the prior central six-month bar reading.
s = 1
v = 0
for n, fail in [(49, 20), (28, 1), (26, 4)]:
    s *= (n - fail) / n
    v += fail / n / (n - fail)
se = s * sqrt(v)
linear = [round(100 * (s + u * 1.96 * se)) for u in (-1, 1)]
ll = [round(100 * exp(log(s) * exp(u * 1.96 * sqrt(v) / log(s)))) for u in (-1, 1)]
assert (
    0.482 < s < 0.484 and 0.072 < se < 0.073 and linear == [34, 62] and ll == [34, 61]
)
assert [round(100 * (s + u * se)) for u in (-1, 1)] == [41, 56]
print(
    "Central conditional six-month KM",
    s,
    "standard error",
    se,
    "95% linear and log-log, rounded",
    linear,
    ll,
)


def pmid(article):
    return norm(article.find('.//article-id[@pub-id-type="pmid"]'))


def safety(t):
    for y in t.split("\f")[14].splitlines():
        values = re.findall(r"\b(\d+)\s*\(([\d.]+)%\)|(\b0\b)", y)
        if values:
            yield (
                [int(a or b) for a, _, b in values],
                [(int(a), float(p)) for a, p, b in values if a],
            )


def supplement(t):
    from scipy.stats import t as student

    rows = list(safety(t))
    assert len(rows) == 34 and all(len(v) == 5 and v[0] == sum(v[1:]) for v, _ in rows)
    assert [
        (a, p) for _, x in rows for a, p in x if abs(a / 52 * 100 - p) > 0.0501
    ] == [(25, 48.0)]
    assert [23, 17, 6, 0, 0] in [v for v, _ in rows]
    assert "20.6 (95% CI 19.2-20.1)" in t
    genes = [
        v.strip().replace(",", ".").split()
        for v in t.splitlines()
        if v.strip().endswith(("UP", "DOWN")) and "UP/DOWN" not in v
    ]
    assert len(genes) == len({r[0] for r in genes}) == 84
    assert Counter(r[6] for r in genes) == {"DOWN": 70, "UP": 14}
    assert Counter(r[6] for r in genes if float(r[5]) < 0.05) == {"DOWN": 54, "UP": 5}
    for i, r in enumerate(genes):
        x = abs(float(r[1]))
        y = float(r[3])
        eps = 5 * 10 ** (int(r[3].split("E")[1]) - 3)
        assert (
            student.sf(x + 0.005, 26) * 2 <= y + eps
            and student.sf(x - 0.005, 26) * 2 >= y - eps
        )
        assert (float(r[1]) < 0) == (float(r[2]) < 0) == (r[6] == "DOWN")
        # Conservative relative tolerance for two printed columns of three significant digits.
        assert abs(min(102 * y, 1) / float(r[5]) - 1) < 0.011
        bh = min(102 * float(z[3]) / (j + 1) for j, z in enumerate(genes) if j >= i)
        assert abs(bh / float(r[4]) - 1) < 0.011
    print(
        "Reproduced 34 safety rows and checked rounding across 84 selected gene contrasts."
    )


def replay(raw):
    from lxml import etree as et

    verify(raw)

    def xml(key):
        return et.parse(str(raw / key))

    def obj(key):
        return json.loads((raw / key).read_text())

    def pdf(key):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(raw / key), "-"]
        ).decode()

    def html(key):
        return et.HTML((raw / key).read_bytes())

    def trs(x, name):
        return [
            [norm(c) for c in row]
            for row in x.find('.//table-wrap[@id="' + name + '"]').iter("tr")
        ]

    a, b = xml("PMC7674086"), xml("PMC3576704")
    assert [pmid(a), pmid(b)] == trials
    for v in ["ukupd", "upd27674086", "upd3576704"]:
        assert obj(v)["message"]["total-results"] == 0
    for name in ["meta", "ukmeta"]:
        for paper in xml(name).iter("PubmedArticle"):
            if paper.findtext(".//PMID") in [uk, *trials]:
                assert not paper.xpath(
                    './/CommentsCorrections[@RefType="ErratumIn" or @RefType="RetractionIn"]'
                )
    u = xml("PMC11724041")
    assert pmid(u) == uk
    gene = "EWSR1-NR3A3"
    for n in ["uk5", "ukn5"]:
        assert gene in norm(html(n).find(".//table"))
    assert gene in norm(u.find('.//table-wrap[@id="Tab2"]')) and gene in pdf("ukpdf")
    assert "EWSR1-NR4A3" in norm(html("ukref")) and "TAF15-NR4A3" in norm(html("ukref"))
    uk_abstracts = {
        article.findtext(".//PMID"): norm(article.find(".//Abstract"))
        for article in xml("ukmeta").iter("PubmedArticle")
    }
    assert "EWSR1-NR4A3" in uk_abstracts["24703573"]
    assert "NR4A3-translocated" in uk_abstracts["31331701"]
    cited = {
        ref.get("id"): norm(ref.find('.//pub-id[@pub-id-type="pmid"]'))
        for ref in u.iter("ref")
    }
    assert cited["CR221"] == "31331701" and cited["CR222"] == "32967265"
    assert not obj("ctg")["hasResults"]
    swog = obj("swogctg")["studies"][0]
    assert swog["protocolSection"]["identificationModule"]["nctId"] == "NCT00217620"
    results = swog["resultsSection"]
    flow = results["participantFlowModule"]["periods"][0]
    assert [int(v["achievements"][0]["numSubjects"]) for v in flow["milestones"]][
        :3
    ] == [51, 38, 37]
    values = results["outcomeMeasuresModule"]["outcomeMeasures"]

    def cells(z):
        return [int(v["value"]) for v in z["categories"][0]["measurements"]]

    assert cells(values[0]["classes"][0]) == [42, 30, 63, 43]
    assert list(map(cells, values[1]["classes"])) == best
    assert [[int(r[i]) for i in (1, 3, 5)] for r in trs(b, "T2")[5:9]] == best
    assert next(cells(z) for z in values[2]["classes"] if z["title"] == "Lipase") == [6]
    assert "Seventeen patients (20%)" in norm(b.find(".//body"))
    assert "Fourteen patients (38%)" in norm(b.find(".//body"))
    maki = [[norm(t) for t in tr] for tr in html("makihtml").iter("tr")]
    assert ["Extraskeletal myxoid chondrosarcoma", "SD", "1"] in maki and [
        "Leiomyosarcoma",
        "SD",
        "11",
    ] in maki
    for label, pfs, os in [
        ("All patients", "3.2", "14.3"),
        ("Angiosarcoma", "3.8", "14.9"),
        ("Leiomyosarcoma", "3.2", "22.4"),
    ]:
        assert any(len(r) > 3 and (r[0], r[1], r[3]) == (label, pfs, os) for r in maki)
    for label, counts in [("Fatigue", ["23", "16"]), ("Diarrhea", ["10", "7"])]:
        assert any(r and r[0] == label and r[-2:] == counts for r in maki)
    t = trs(a, "T1")
    for lo, hi in [
        (4, 6),
        (7, 10),
        (11, 14),
        (15, 17),
        (19, 21),
        (22, 33),
        (34, 36),
        (38, 41),
    ]:
        assert [sum(int(r[j].split()[0]) for r in t[lo:hi]) for j in [1, 2]] == [16, 52]
    assert [int(x.split()[0]) for x in t[28][1:]] == [0, 4]
    rows = [r for r in trs(a, "T2")[2:] if len(r) == 6]
    assert len(rows) == 49
    for r in rows:
        v = [int((q or "0").split()[0]) for q in r[1:]]
        assert v[0] == sum(v[1:])
        assert all(
            abs(int(q.split()[0]) * 100 / 16 - float(q.split("(")[1][:-1])) <= 0.050001
            for q in r[1:]
            if "(" in q
        )
    t = trs(a, "T3")
    for row in t[2:]:
        for q in row[1:]:
            m = re.fullmatch(r"([.0-9]+) \(([.0-9]+) to ([.0-9]+)\)", q)
            if m:
                point, lower, upper = map(float, m.groups())
                assert lower <= point <= upper
    assert "0.04–26.82" in norm(a.find(".//body"))
    text = pdf("jitc-2020-001561supp001.pdf")
    assert not re.search(r"\bGSE\d+", text + norm(a.getroot()))
    for name in ("dbsra", "dbgds", "dbbioproject"):
        assert not xml(name).findall(".//Link/Id")
    supplement(text)
    meta = {p["pmid"]: p for f in raw.glob("cit*") for p in pmdata(f)}
    assert len(meta) == 236
    observed = set()
    for paper, key, seed in [(a, "7674086", trials[0]), (b, "3576704", trials[1])]:
        direct = {v.text for v in xml("elink" + key).findall(".//Link/Id")}
        assert direct == {r["pmid"] for r in edges if r["trial"] == seed}
        for r in [r for r in refs if r["report"] == seed]:
            ref = paper.find('.//ref[@id="' + r["ref"] + '"]')
            assert (
                ref is not None
                and norm(ref.find('.//pub-id[@pub-id-type="pmid"]')) == r["pmid"]
            )
            if r["pmid"]:
                assert meta[r["pmid"]]["title"] == r["linked_title"]
        doi = norm(paper.find('.//article-id[@pub-id-type="doi"]')).lower()
        for r in [r for r in edges if r["trial"] == seed]:
            m = r["pmid"]
            assert meta[m]["pmcid"] == r["pmcid"]
            if r["xml"] == "no":
                continue
            x = xml(r["pmcid"])
            assert pmid(x) == m
            ids = [
                v.get("id", "-")
                for v in x.iter("ref")
                if any(s in norm(v).lower() for s in [doi, seed])
            ]
            assert " ".join(ids) == r["reference"]
            ix = []
            for i, p in enumerate(x.findall(".//body//p"), 1):
                if not any(
                    set(t.get("rid", "").split()).intersection(ids)
                    for t in p.iter("xref")
                ):
                    continue
                ix.append(str(i))
                if (
                    seed == trials[0]
                    and "48" in norm(p)
                    and re.search(r"41\s*%?\s*(?:[–−-]|to)\s*55", norm(p))
                    and re.search(
                        r"immunosarc|nivolumab|sunitinib|PFS|progression",
                        norm(p),
                        re.IGNORECASE,
                    )
                ):
                    observed.add((m, i))
            assert " ".join(ix) == r["paragraphs"]
    assert observed == set(copies.items())
    print("Replayed both trial records, guideline comparison and 179 forward links.")


if len(sys.argv) > 1:
    replay(Path(sys.argv[1]))
