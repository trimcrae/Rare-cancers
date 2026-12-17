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
from itertools import pairwise
from math import comb, prod

from docx import Document
from scipy.stats import chi2_contingency


def cells(p):
    t = Document(p).tables[0]
    return [[" ".join(c.text.split()) for c in r.cells] for r in t.rows]


def parse(rows):
    groups = [1, 5, 7, 9, 11, 12, 15, 18, 20, 22, 24, 27, 28, 29, 30, 31]
    for i, (start, stop) in enumerate(pairwise(groups), 1):
        v = rows[start]
        labels = list(dict.fromkeys(s for s in v[:3] if s))
        term = " ".join(labels)
        ns = [int(x) for x in re.search(r"n=(\d+)/(\d+)", term).groups()]
        counts = []
        pct = []
        for col, n in zip((4, 5), ns, strict=True):
            z = []
            q = []
            for r in rows[start:stop]:
                m = re.match(r"(\d+)\s*\(([\d.]+)", r[col]) if "(" in r[col] else None
                z.append(int(m[1]) if m else int(r[col]))
                q.append(float(m[2]) if m else 0.0)
            if stop - start == 1:
                z.append(n - z[0])
                q.append(100 - q[0])
            assert sum(z) == n
            counts.append(z)
            pct.append(q)
        yield term, counts, pct, float(v[6].strip("*")), v[7]


def evalchi(data):
    return chi2_contingency(data, correction=False)[:2]


from lxml import html
from scipy.stats import fisher_exact


def text(e):
    return " ".join("".join(e.itertext()).split())


def maincells(p):
    return [
        [text(c) for c in tr] for tr in html.fromstring(p.read_bytes()).findall(".//tr")
    ]


def mainparse(rows):
    for i in [1, 3, *range(10, 20)]:
        first = rows[i]
        if len(first) == 6:
            section = first[0]
            n, m = map(int, re.search(r"n = (\d+)/(\d+)", section).groups())
        if i in (1, 3):
            name = section
            lines = [first[2:4]] + [r[1:3] for r in rows[i + 1 : 3 if i == 1 else 10]]
        else:
            name = section if i in (18, 19) else first[-5]
            lines = [first[-4:-2]]
        c = []
        p = []
        for j, total in enumerate((n, m)):
            cell = [q[j] for q in lines]
            a = [int(re.match("[0-9]+", f)[0]) for f in cell]
            v = [
                float(re.search(r"\(([\d.]+)", f)[1]) if "(" in f else 0.0 for f in cell
            ]
            if len(cell) == 1:
                a.append(total - a[0])
                v.append(100 - v[0])
            assert sum(a) == total
            c.append(a)
            p.append(v)
        yield name, c, p, float(first[-2][:-1]), first[-1]


def exact(tab):
    # Conditional multivariate hypergeometric, ordered by table probability, ties inclusive.
    x, y = sorted(tab, key=sum)
    margins = [i + j for i, j in zip(x, y, strict=True)]
    obs = prod(comb(n, i) for n, i in zip(margins, x, strict=True))

    def w(margins, n):
        m, *r = margins
        if not r:
            if 0 <= n <= m:
                yield comb(m, n)
            return
        for i in range(max(0, n - sum(r)), 1 + min(n, m)):
            f = comb(m, i)
            for v in w(r, n - i):
                yield f * v

    allw = tail = 0
    for v in w(margins, sum(x)):
        allw += v
        if v <= obs:
            tail += v
    assert allw == comb(sum(margins), sum(x))
    if len(x) == 2:
        assert abs(tail / allw - fisher_exact(tab).pvalue) < 1e-10
    return tail / allw


def evaluate(table, name, c, p, ch, pv):
    def f(v):
        return f"{v:.9g}"

    def rounded(v):
        return [[round(n) for n in r] for r in v]

    def match(t):
        return abs(t - ch) < 0.0005

    def chk(pvalue):
        return pvalue < 0.001 if "<" in pv else abs(float(pv) - pvalue) < 0.0005

    normalized = [[100 * j / sum(row) for j in row] for row in c]
    pa, pap = evalchi(c)
    b, bp = evalchi(rounded(p))
    a = evalchi(p)[0]
    ex = exact(c)
    if table == "S1":
        assert match(b) and chk(bp)
    return {
        "table": table,
        "feature": name,
        "counts": json.dumps(c),
        "percentages": json.dumps(p),
        "printed": f"{ch:.3f}",
        "printed_P": pv,
        "pearson": f(pa),
        "pearson_P": f(pap),
        "exact_P": f(ex),
        "from_printed_pct": f(a),
        "from_whole_pct": f(b),
        "whole_pct_P": f(bp),
        "from_count_derived_whole_pct": f(evalchi(rounded(normalized))[0]),
        "count_match": str(match(pa)),
        "pct_match": str(match(a)),
        "whole_pct_match": str(match(b)),
        "whole_pct_P_match": str(chk(bp)),
        "minimum_expected": f(chi2_contingency(c)[3].min()),
    }


def values(raw):
    for table, gen in [
        ("S1", parse(cells(raw / "supp"))),
        ("1", mainparse(maincells(raw / "table1"))),
    ]:
        for args in gen:
            yield evaluate(table, *args)


tests = read("tests.csv")
assert len(tests) == 27
for row in tests:
    args = [json.loads(row[k]) for k in ("counts", "percentages")]
    assert row == evaluate(
        row["table"], row["feature"], *args, float(row["printed"]), row["printed_P"]
    )
s = tests[:15]
assert sum(r["pct_match"] == "True" for r in s) == 1
assert sum(r["count_match"] == "True" for r in s) == 0
assert sum(r["whole_pct_match"] == "True" for r in tests[17:25]) == 7
assert sum(float(r["minimum_expected"]) < 5 for r in s) == 14
assert sum("<" in r["printed_P"] for r in s) == 10
assert [
    sum(float(t[field]) < cut for t in s)
    for field in ["pearson_P", "exact_P"]
    for cut in [0.05, 0.001, 0.05 / 15]
] == [5, 2, 2, 4, 1, 2]
assert round(100 * 14 / 46, 2) == 30.43 and round(100 * 4 / 19, 2) == 21.05
assert round(chi2_contingency(json.loads(tests[-1]["counts"]))[0], 3) == 0.382
assert round(59.4 / 33, 2) == 1.8 and 66 / 33 == 2 and 13 + 11 - 15 == 9
assert len(read("checks.csv")) == 38
overlap = read("overlap.csv")
assert len({t["record"] for t in overlap}) == 20
assert len([t for t in overlap if t["S1_reference"]]) == 18
assert sorted(
    int(t["teen_Table_I_prior_row"]) for t in overlap if t["teen_Table_I_prior_row"]
) == list(range(1, 17))
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)
    assert list(values(raw)) == tests
    tbl = maincells(raw / "table1")

    def refs(s):
        return [int(n) for k in re.findall(r"\[([\d, ]+)\]", s) for n in k.split(",")]

    assert len(set(refs(tbl[15][-4]))) == 14
    assert all(39 in refs(z) for z in tbl[7][1:3])
    assert sorted(
        k for line in tbl[1:3] for k in refs(line[-3] if len(line) > 3 else line[2])
    ) == sorted(int(t["Shi_reference"]) for t in overlap)
    assert "Pearson chi-square" in Document(raw / "supp").paragraphs[2].text
    journal = [
        norm(q)
        for q in html.fromstring((raw / "spring").read_bytes()).iter("li")
        if "reference" in q.get("class", "")
    ]
    sup = [v.text for v in Document(raw / "supp").paragraphs if v.text.startswith("[")]
    papers = [E.parse(raw / key) for key in ("PMC12750061", "PMC4274445", "PMC3505352")]
    assert [
        (
            len(a.findall(".//fig")),
            len(a.findall(".//table-wrap")),
            len(a.findall(".//supplementary-material")),
        )
        for a in papers
    ] == [(6, 3, 0), (3, 0, 0), (4, 0, 0)]
    first, second, third = [
        [[norm(td) for td in row] for row in table.findall(".//tbody/tr")]
        for table in papers[0].findall(".//table-wrap")
    ]
    assert [len(a) for a in (first, second, third)] == [17, 13, 17]
    assert (
        sum("+" in t[4] for t in second[:-1]) == 7
        and sum(bool(t[4]) for t in second[:-1]) == 10
    )
    assert sum(bool(x) for x in second[0][1:-1]) == 1
    assert [sum(t[i] != "NA" for t in third[:-1]) for i in (1, 2, 3)] == [8, 8, 10]
    assert [sum(t[i] == "Y" for t in first[:-1]) for i in (7, 8)] == [5, 1]
    for t in overlap:
        a = t["first_author"].replace("’", "'")
        assert journal[int(t["Shi_reference"]) - 1].replace("’", "'").startswith(a)
        if t["S1_reference"]:
            assert a in sup[int(t["S1_reference"]) - 1].replace("’", "'")
        if t["teen_Table_I_prior_row"]:
            assert a in first[int(t["teen_Table_I_prior_row"]) - 1][0].replace("’", "'")
    assert "10192057" in norm(papers[1].findall(".//ref")[7]) and "18587326" in norm(
        papers[1].findall(".//ref")[13]
    )
    abs0 = {
        a.findtext(".//PMID"): norm(a.find(".//Abstract"))
        for k in ["ref0", "ref38"]
        for a in E.parse(raw / k).iter("PubmedArticle")
    }
    for m, phrase in [
        ("18587326", "14 (93%)"),
        ("18951519", "32 evaluable courses"),
        ("12181708", "right fronto-parietal"),
        ("34725988", "36-year-old"),
        ("19775727", "15/18"),
        ("9781944", "7 of 9"),
        ("1249620", "fourth ventricle"),
    ]:
        assert phrase in abs0[m], m
    for m in ("40668466", "23189013", "25568751", "41476450"):
        assert (
            json.loads((raw / ("upd" + m)).read_bytes())["message"]["total-results"]
            == 0
        )
print("27 source comparisons and fixed-margin checks, 20 reference links, four reports")
