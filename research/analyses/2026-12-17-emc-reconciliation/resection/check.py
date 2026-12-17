"""Check report coverage, conditional arithmetic, and optional local source receipts."""

import csv
import hashlib
import json
import sys
from fractions import Fraction as Q
from itertools import combinations
from math import erfc, exp, log, prod, sqrt
from pathlib import Path
from statistics import NormalDist

from lxml import etree
from scipy.optimize import linprog
from scipy.stats import (
    beta,
    chi2_contingency,
    fisher_exact,
    norm,
    ttest_ind,
    ttest_ind_from_stats,
)


def calc(a, b, c, d):
    z = NormalDist().inv_cdf(0.975)
    r = a * d / (b * c)
    se = sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    return (
        round(r, 2),
        round(r * exp(-z * se), 2),
        round(r * exp(z * se), 2),
        round(erfc(abs(log(r) / se) / sqrt(2)), 4),
    )


def solve(target):
    for n in range(2, 46):
        for m in range(2, 20):
            for a in range(1, n):
                for b in range(1, m):
                    k = a, b, n - a, m - b
                    if calc(*k)[:3] == target:
                        yield k, calc(*k), n + m


def ok(seq, permille):
    return abs(prod(Q(i - 1, i) for i in seq) * 1000 - permille) <= Q(1, 2)


def paths(n, p):
    return [
        r for m in range(1, n) for r in combinations(range(n, 1, -1), m) if ok(r, p)
    ]


def merge(a, b, p, q, prev=()):
    if not p and not q:
        if ok([t[1] for t in prev if t[0].isupper()], 550):
            yield prev
        return
    if p or a:
        if p and p[0] == a:
            yield from merge(a - 1, b, p[1:], q, prev + (("P", a + b),))
        else:
            yield from merge(a - 1, b, p, q, prev + (("p", a + b),))
    if q or b:
        if q and q[0] == b:
            yield from merge(a, b - 1, p, q[1:], prev + (("U", a + b),))
        else:
            yield from merge(a, b - 1, p, q, prev + (("u", a + b),))


def wald_compatible(m, l, h, p):
    z = norm.isf(0.025)
    x = 1 if m > 1 else -1
    a, b = (
        [
            [1, 0],
            [1, -z],
            [1, z],
            [-1, 0],
            [-1, z],
            [-1, -z],
            [-x, norm.isf((p + 0.0005) / 2)],
            [x, -norm.isf((p - 0.0005) / 2)],
        ],
        [log(t + 0.005) for t in (m, l, h)]
        + [-log(t - 0.005) for t in (m, l, h)]
        + [0, 0],
    )
    return linprog([0, 0], A_ub=a, b_ub=b, bounds=[(None, None), (1e-8, None)]).success


def cp(k, n):
    return [
        round(q * 100, 1)
        for q in (beta.ppf(0.025, k, n - k + 1), beta.ppf(0.975, k + 1, n - k))
    ]


def aggregate(m, s, a, b):
    t = (35 * m + 17 * a) / 52
    return (
        t,
        sqrt((34 * s * s + 16 * b * b + 35 * (m - t) ** 2 + 17 * (a - t) ** 2) / 51),
        ttest_ind_from_stats(m, s, 35, a, b, 17).pvalue,
    )


ratios = [
    [0.39, 0.11, 1.4, 0.151],
    [0.59, 0.15, 2.3, 0.444],
    [1.01, 0.97, 1.05, 0.638],
    [0.46, 0.12, 1.79, 0.262],
    [0.46, 0.1, 2.16, 0.322],
    [2.24, 0.23, 21.57, 0.484],
    [1.77, 0.17, 18.62, 0.634],
    [10.95, 1.29, 92.63, 0.028],
    [8.41, 0.9, 78.76, 0.062],
    [1.62, 0.2, 12.93, 0.65],
    [1.07, 0.43, 2.66, 0.882],
    [2.07, 0.75, 5.74, 0.161],
    [1.02, 0.99, 1.04, 0.215],
    [0.65, 0.27, 1.57, 0.34],
    [0.39, 0.14, 1.06, 0.066],
    [0.23, 0.07, 0.7, 0.01],
    [3.38, 0.72, 15.91, 0.124],
    [3.55, 0.71, 17.91, 0.124],
    [9.48, 2.08, 43.24, 0.004],
    [12.53, 2.67, 58.88, 0.001],
    [2.25, 0.66, 7.67, 0.194],
]
here = Path(__file__).resolve().parent
files = {
    "22142486": ("PMC3253054", 1, 2),
    "27993214": ("PMC5180207", 5, 0),
    "38664776": ("PMC11046795", 4, 1),
    "41689087": ("PMC13005408", 2, 6),
}
doi = "10.1200/jco.2014.32.15_suppl.10589"


def read(key):
    with open(here / key, encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def check_csv():
    checks = read("checks.csv")
    coverage = read("coverage.csv")
    edges = read("passages.csv")
    assert [r["id"] for r in checks] == [f"resection-{i:02d}" for i in range(1, 45)]
    assert all(len(r) == 10 and all(r.values()) for r in checks)
    assert {r["report"] for r in checks} == {doi} | {"pmid:" + p for p in files}
    assert len(coverage) == 42
    for key in {doi} | {"PMID:" + p for p in files}:
        assert {r["area"] for r in coverage if r["record"] == key} == {
            "text",
            "tables",
            "figures",
            "supplements",
            "results",
            "linked sources",
        }
    assert all(
        r["outcome"] in ("Not applicable", "Checked", "Unresolved") for r in coverage
    )
    assert len({(r["target"], r["citing"]) for r in edges}) == len(edges) == 42
    assert sum(bool(r["body"]) for r in edges) == 18
    assert all(r["url"].startswith("https://pubmed.ncbi.nlm.nih.gov/") for r in edges)
    return edges


def calculations():
    # 10589. Each earlier censoring can only reduce ordinary product-limit survival.
    assert 22 + 47 == 49 + 20 == 56 + 13 == 69
    assert 9 + 3 + 17 + 6 == 12 + 26 - 3 == 35 and 3 + 17 == 20
    assert 120 - 47 == 73 and 60 - 25 == 35
    assert [69 * (1000 - t) // 1000 for t in [875, 815]] == [8, 12]
    # Mixed MRI. Positive and equivocal vs pathology by subtraction.
    assert [round(100 * v / 74, 1) for v in (58, 15, 1)] == [78.4, 20.3, 1.4]
    assert (39 - 26, 8 - 2) == (13, 6)
    assert [
        cp(k, n)
        for k, n in [(26, 45), (17, 19), (43, 64), (39, 45), (11, 19), (50, 64)]
    ] == [
        [42.2, 72.3],
        [66.9, 98.7],
        [54.3, 78.4],
        [73.2, 94.9],
        [33.5, 79.7],
        [66, 87.5],
    ]
    assert calc(26, 2, 19, 17) == (11.63, 2.4, 56.47, 0.0023)
    assert [calc(*t)[0] for t in [(39, 8, 6, 11), (26, 2, 6, 11)]] == [8.94, 23.83]
    assert list(solve((10.59, 2.14, 52.49))) == [
        ((24, 2, 17, 15), (10.59, 2.14, 52.49, 0.0039), 58)
    ]
    assert list(solve((3.61, 1.09, 11.94))) == [
        ((25, 5, 18, 13), (3.61, 1.09, 11.94, 0.0354), 61)
    ]
    for printed in [(1.19, 0.38, 3.70), (1.52, 0.42, 5.50)]:
        assert {n for _, _, n in solve(printed)} == {61}
    assert not list(solve((1.27, 0.36, 4.42)))
    # Enumerate ordered first-event risks. Tied events telescope before censoring.
    assert paths(9, 635) == [(9, 7, 6)]
    assert paths(5, 400) == [(5, 2), (5, 4, 3)]
    for q, target in [
        ((5, 2), (14, 12, 11, 9, 5)),
        ((5, 4, 3), (14, 13, 12, 10, 9, 8)),
    ]:
        assert {
            tuple(v for g, v in seq if g.isupper()) for seq in merge(9, 5, (9, 7, 6), q)
        } == {target}
        assert (q[-1] - 1 >= 2) == (len(q) == 3)
    assert Q(2, 5) * Q(1, 2) == Q(1, 5)
    assert (
        round(
            ttest_ind([25, 46, 41, 39, 19], [50, 2, 33, 10, 67, 42, 47, 66, 14]).pvalue,
            3,
        )
        == 0.812
    )
    assert [
        round(chi2_contingency(t, correction=False).pvalue, 3)
        for t in [
            [[3, 2], [1, 8]],
            [[0, 3, 2], [2, 5, 2]],
            [[3, 2], [5, 4]],
            [[18, 17], [10, 7]],
            [[13, 11, 11], [2, 10, 5]],
        ]
    ] == [0.052, 0.478, 0.872, 0.616, 0.096]
    assert round(fisher_exact([[5, 0], [0, 9]]).pvalue, 4) == 0.0005
    rr = (2 / 5) / (3 / 9)
    z = NormalDist().inv_cdf(0.975)
    assert [
        round(rr * exp(k * z * sqrt(1 / 2 - 1 / 5 + 1 / 3 - 1 / 9)), 2)
        for k in [-1, 0, 1]
    ] == [0.29, 1.20, 4.95]
    assert Q(2, 5) / Q(2, 9) == Q(9, 5)
    assert [
        round(100 * a / b, 1)
        for a, b in [(18, 170), (18, 175), (80, 377), (12, 18), (2, 17), (3, 18)]
    ] == [10.6, 10.3, 21.2, 66.7, 11.8, 16.7]
    # Chen. Find feasible log estimate and SE simultaneously respecting rounding
    # bins on point estimate, both CI boundaries and two-sided p.
    assert len(ratios) == 21 and all(wald_compatible(*t) for t in ratios)
    assert [round(v, 3) for v in aggregate(51.9, 17.3, 49.2, 21.9)[:2]] == [
        51.017,
        18.752,
    ]
    assert [
        round(v, r)
        for v, r in zip(aggregate(51.855, 17.251, 49.245, 21.851), [1, 1, 3])
    ] == [51.0, 18.7, 0.641]
    assert [round(v, 3) for v in aggregate(62.6, 41.6, 78.8, 50.6)] == [
        67.896,
        44.898,
        0.226,
    ]
    assert [
        round(fisher_exact(t).pvalue, 3)
        for t in [
            [[3, 2], [1, 8]],
            [[18, 17], [10, 7]],
            [[2, 33], [2, 15]],
            [[3, 32], [2, 15]],
            [[2, 33], [5, 12]],
        ]
    ] == [0.095, 0.769, 0.589, 1, 0.031]
    assert 128 + 79 + 28 == 235 and 314 + 68 == 382
    # Hand series. These are feasible score totals only.
    assert [round(t * 100 / 30) for t in [30, 24, 29]] == [100, 80, 97]
    assert [round(25 * (t / 11 - 1), 1) for t in [20, 24]] == [20.5, 29.5]
    assert sum(t >= 60 for t in [64, 74, 53]) == 2


def text(t):
    return " ".join("".join(t.itertext()).split())


def validate(raw, edges):
    source = json.loads((here / "sources.json").read_text())["items"]

    def get(k):
        return json.loads((raw / k).read_text())

    def xml(k):
        return etree.parse(
            str(raw / k), etree.XMLParser(resolve_entities=False, no_network=True)
        )

    for k, m in source.items():
        if "sha256" in m:
            assert m["sha256"] == hashlib.sha256((raw / k).read_bytes()).hexdigest(), k
    for k in [
        "ascoup",
        "updates22142486",
        "updates27993214b",
        "updates38664776",
        "updates41689087",
    ]:
        assert get(k)["message"]["total-results"] == 0
    assert not xml("pubmeta").xpath("//CommentsCorrections")
    for p, (key, nf, ng) in files.items():
        q = xml(key)
        assert q.xpath('//article-id[@pub-id-type="pmid"]/text()') == [p]
        assert len(q.xpath("//table-wrap")) == nf and len(q.xpath("//fig")) == ng
        assert not q.xpath("//supplementary-material")
        names = xml("files" + p).xpath('//*[local-name()="Key"]/text()')
        assert len(names) == ng + 3 + (p != "27993214") and all(
            (raw / v.split("/")[-1]).is_file() for v in names if v.endswith(".jpg")
        )
        assert {
            t["id"] for t in get("cite" + p).get("citationList", {}).get("citation", [])
        } == {t["citing"][5:] for t in edges if t["target"] == "PMID:" + p}
    index = get("ascopaper")["abstract_inverted_index"]
    abstract = " ".join(
        w for n, w in sorted((n, w) for w, i in index.items() for n in i)
    )
    for k in ["ascopeer", "asconorm"]:
        node = etree.HTML((raw / k).read_bytes()).xpath(
            '//div[@class="abstractSection abstractInFull"]'
        )[0]
        assert (
            text(node) == abstract
            and len(abstract.split()) == 331
            and len(abstract) == 2167
        )
        assert "47 months (range 1-284)" in abstract and "88% and 82%" in abstract
    assert "25993236" in get("citemore")[0]["citing"]
    q = xml("PMC5180207")
    body = text(q.getroot())
    assert "10.59" in body and "3.61" in body and "median age was 52.0" in body
    t = [[text(x) for x in r] for r in q.xpath("//table-wrap")[2].xpath(".//tr")]
    for x in [
        ["Positive", "26", "2", "28"],
        ["Negative", "19", "17", "36"],
        ["Positive", "39", "8", "47"],
        ["Negative", "6", "11", "17"],
    ]:
        assert x in t
    cells = [
        [text(x) for x in r]
        for r in xml("PMC3253054").xpath("//table-wrap//tr")
        if len(r) == 16
    ]
    assert sum(r[-2] == "DOC" and r[-1] == "PT" for r in cells) == 1
    assert [
        sum(r[-2] == "DOD" and r[-1] == g for r in cells) for g in ["PT", "UT"]
    ] == [2, 2]
    obs = []
    for tab in xml("PMC11046795").xpath("//table-wrap")[2:]:
        for row in tab.xpath(".//tr"):
            row = [text(t) for t in row]
            for i in [1, 4]:
                if len(row) > i + 2 and "—" in row[i + 1]:
                    obs.append(
                        [float(x) for x in [row[i], *row[i + 1].split("—"), row[i + 2]]]
                    )
    assert obs == ratios
    t = xml("PMC13005408").xpath("//table-wrap")[0]
    assert [text(t[-1]) for t in t.xpath(".//tbody/tr")] == ["64", "74", "53"]
    assert "21.3 per cent of patients were investigated optimally" in text(
        xml("refs45").getroot()
    )
    for t in edges:
        if t["body"]:
            q = xml(t["body"])
            assert t["citing"][5:] in q.xpath(
                '//article-id[@pub-id-type="pmid"]/text()'
            )
            assert any(
                text(x).strip(".") == t["locator"].split()[1]
                for x in q.xpath("//ref/label")
            )


if __name__ == "__main__":
    edges = check_csv()
    calculations()
    if len(sys.argv) > 1:
        validate(Path(sys.argv[1]), edges)
    print(
        "44 checks, 42 coverage assessments, 42 citation edges and quantitative tests pass"
        + (" with source checks" if len(sys.argv) > 1 else "")
    )
