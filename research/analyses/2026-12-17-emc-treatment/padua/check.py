"""Recheck numerical consistency and survival-plot sensitivity for PMID 32612944."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from itertools import permutations, product
from math import erfc, exp, log, sqrt
from pathlib import Path


def logrank(histories):
    # Year-grouped logrank, ties counted together, deaths before same-year censors.
    n = [r[0] for r in histories]
    times = sorted({k for _, d in histories for k in d})
    o = [0, 0]
    v = [[0, 0], [0, 0]]
    for t in times:
        d, c = zip(*(events.get(t, (0, 0)) for _, events in histories))
        N, D = sum(n), sum(d)
        if N > 1:
            for i in range(2):
                o[i] += d[i] - D * n[i] / N
                for j in range(2):
                    v[i][j] += (
                        D * (N - D) / (N - 1) * (n[i] / N) * (int(i == j) - n[j] / N)
                    )
        n = [a - b - c for a, b, c in zip(n, d, c)]
    stat = (o[0] ** 2 * v[1][1] + o[1] ** 2 * v[0][0] - 2 * o[0] * o[1] * v[0][1]) / (
        v[0][0] * v[1][1] - v[0][1] ** 2
    )
    return exp(-stat / 2)


def risk_history(target, eps, maxsize):
    # Traverse minimum at-risk counts given exact year drops, may have unmarked censoring anywhere between events.
    def rec(i, n, s, events):
        if i == len(target):
            yield events
            return
        for a in range(1, n + 1):
            for d in range(1, a + 1):
                ns = s * (a - d) / a
                if abs(ns - target[i]) <= eps:
                    yield from rec(i + 1, a - d, ns, events + [(a, d)])

    return list(rec(0, maxsize, 1, []))


def studies(eps, cap):
    L, M, O = [
        risk_history(t, eps, cap - 2)
        for t in ([0.8, 0.7], [0.833, 0.648, 0.370, 0.247, 0], [0.75, 0.5, 0.25, 0])
    ]
    return [
        (a, b, c) for a, b, c in product(L, M, O) if a[0][0] + b[0][0] + c[0][0] <= cap
    ]


def ways(n, c):
    if len(c) == 1 and n > 0:
        yield {c[0]: n}
    if len(c) == 0 and n == 0:
        yield {}
    if len(c) > 1:
        for i in range(1, n - len(c) + 2):
            for vals in ways(n - i, c[1:]):
                yield {c[0]: i, **vals}


def ask():
    for poss in ways(7, [6, 12, 14, 20]):
        l = (10, {1: (2, 0), 2: (1, 0), **{k: (0, v) for k, v in poss.items()}})
        m = (12, {2: (2, 1), 4: (2, 0), 6: (3, 1), 11: (1, 0), 13: (0, 1), 15: (1, 0)})
        o = (4, {1: (1, 0), 3: (1, 0), 7: (1, 0), 8: (1, 0)})
        yield logrank([l, m, o]), poss


def trial():
    # At 1 and 2 and 6 undo grouped time while keeping each stratum's survival after the year intact.
    for vals in ways(7, [6, 12, 14, 20]):
        for a, b, c in product(
            sorted(set(permutations("LLO"))),
            sorted(set(permutations("LMMm"))),
            sorted(set(permutations("MMMm" + "l" * vals[6]))),
        ):
            if "".join(b).rindex("M") > b.index("m") or "".join(c).rindex(
                "M"
            ) > c.index("m"):
                continue
            w = (
                "".join(a + b)
                + "OMM"
                + "".join(c)
                + "OOM"
                + "l" * vals[12]
                + "m"
                + "l" * vals[14]
                + "M"
                + "l" * vals[20]
            )
            assert [w.count(k) for k in "LlMmOo"] == [3, 7, 9, 3, 4, 0]
            assert "".join(k for k in w if k in "Mm") == "MMmMMMMMmMmM"
            s = logrank(
                [
                    (
                        n,
                        {
                            i: (int(v == group), int(v == group.lower()))
                            for i, v in enumerate(w)
                        },
                    )
                    for group, n in zip("LMO", (10, 12, 4))
                ]
            )
            yield s, w, a, b, c


HERE = Path(__file__).resolve().parent


def data(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as f:
        r = list(csv.DictReader(f))
    assert all(all(row.values()) for row in r)
    return r


def test_wald(hr, lo, hi, p):
    # Search latent interval endpoints inside their three-place rounding bins.
    grid = [i / 100000 for i in range(-49, 50)]
    for dl, dh in product(grid, repeat=2):
        a, b = lo + dl, hi + dh
        mid = sqrt(a * b)
        se = log(b / a) / (2 * 1.95996398454)
        if (
            abs(mid - hr) < 0.0005
            and abs(erfc(abs(log(mid)) / se / sqrt(2)) - p) < 0.0005
        ):
            return True
    return False


def numbers(rows):
    table = {(int(r["table"]), int(r["row"])): r["cells"].split(" / ") for r in rows}
    assert len(rows) == len(table) == 73

    def n(t, i):
        return int(table[t, i][1].split()[0])

    assert [n(1, i) for i in (2, 3)] == [37, 22]
    assert [n(1, i) for i in range(6, 11)] == [40, 6, 3, 7, 3]
    assert sum(n(1, i) for i in range(6, 11)) == 59
    assert [n(1, i) for i in range(12, 15)] == [23, 4, 14]
    assert [n(1, i) for i in range(16, 20)] == [42, 10, 3, 4]
    assert [n(1, i) for i in range(21, 25)] == [26, 12, 2, 9]
    assert [n(2, i) for i in range(3, 6)] == [26, 12, 2]
    assert (
        round(400 / 26, 1) == 15.4
        and round(1400 / 49, 1) == 28.6
        and round(2000 / 49, 1) == 40.8
    )
    assert sum(n(1, i) for i in range(34, 38)) == 47
    assert [round(100 * n(1, i) / 47, 1) for i in range(34, 38)] == [
        48.9,
        17,
        29.8,
        4.3,
    ]
    assert [n(1, i) for i in (26, 27, 28, 30, 31, 32)] == [11, 4, 5, 3, 3, 8]
    assert [n(3, i) for i in range(2, 11)] == [20, 11, 4, 5, 14, 3, 3, 7, 1]
    assert [table[3, i][2] for i in range(2, 11)] == [
        "50%",
        "60%",
        "25%",
        "50%",
        "46.1%",
        "0%",
        "66%",
        "28.5%",
        "100%",
    ]
    assert (1 + 5 + 1 + 2) / (10 + 4 + 4) == 0.5
    controls = 0 + 2 + 2 + 1
    assert [round(100 * controls / n, 1) for n in [14, 13]] == [35.7, 38.5]
    pairs = [(k, n) for n in range(1, 15) for k in range(n + 1)]
    assert not [(k, n) for k, n in pairs if round(100 * k / n, 1) == 46.1]
    assert [(k, n) for k, n in pairs if 1000 * k // n == 461] == [(6, 13)]
    assert sum([2, 41, 20, 20, 20, 20, 20, 39]) / 8 == 22.75
    for i in [5, 7, 10, 13, 14, 15, 18, 21]:
        _, ci, p = table[4, i]
        assert test_wald(*map(float, re.findall(r"[0-9]+\.[0-9]+", ci)), float(p)), ci


def survival():
    central = [0.9291, 0.7147, 0.6428, 0.4812]
    assert not risk_history(central, 0.005, 13)
    assert [(14, 1), (13, 3), (10, 1), (8, 2)] in risk_history(central, 0.005, 14)
    assert 12 / 13 < central[0] - 0.005 and 12 / 13 > central[0] - 0.01

    def first(eps):
        return {tuple(x[0][0] for x in q) for q in studies(eps, 26)}

    assert first(0.01) == {(10, 12, 4)}
    assert (10, 11, 4) in first(0.015)
    p = [v for v, _ in ask()]
    assert len(p) == 20 and round(min(p), 3) == 0.042 and round(max(p), 3) == 0.104
    vals = [s for s, *_ in trial()]
    assert len(vals) == 3780 and any(round(s, 3) == 0.137 for s in vals)
    print(
        "Figure 4 timing scenarios",
        len(p),
        len(vals),
        round(min(vals), 4),
        round(max(vals), 4),
    )


def figures(raw):
    import numpy as np
    from PIL import Image

    # Plateau centres outside labels. Positive years blue, negative red.
    for f, targets in enumerate(
        [
            {5: 0.8271, -7: 0.4888},
            {12: 0.4945, -12: 0.6486},
            {1: 0.9291, 2: 0.7147, 3: 0.6428, 6: 0.4812, -15: 0.5028},
            {1: 0.8, 2: 0.7, 10: 0.7, -2: 0.833, -4: 0.648, -6: 0.370, -11: 0.247},
        ],
        1,
    ):
        z = np.array(Image.open(raw / f"fig{f}"), int)
        h, y = (22, 496) if f == 1 else (21.5, 496.5)
        for tick, level in targets.items():
            a = abs(tick)
            color = (z[:, :, 2] - z[:, :, 0]) * (1 if tick > 0 else -1)
            xx = round(100 + a * 26.6) + 4
            end = round(100 + (a + 1) * 26.6) - 4
            s = np.maximum(0, color[:, xx:end] - 10).sum(axis=1)
            i = s.argmax()
            rg = np.arange(i - 2, i + 3)
            m = np.average(rg, weights=s[rg])
            assert abs((y - m) / (y - h) - level) < 0.005, (f, tick, m)


def verify(raw, tables, refs):
    from lxml import etree

    def tx(n):
        return " ".join("".join(n.itertext()).split())

    def xml(k):
        return etree.parse(str(raw / k))

    src = json.loads((HERE / "sources.json").read_text())["items"]
    for k, v in src.items():
        if v.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
    x = xml("article")
    cells = [
        (str(i), str(j), " / ".join(tx(u) for u in row))
        for i, t in enumerate(x.iter("table"), 1)
        for j, row in enumerate(t.iter("tr"), 1)
    ]
    assert [tuple(r.values()) for r in tables] == cells
    assert not x.xpath("//supplementary-material") and len(x.xpath("//fig")) == 4
    assert (
        json.loads((raw / "epmc").read_bytes())["resultList"]["result"][0]["hasSuppl"]
        == "N"
    )
    assert json.loads((raw / "updates").read_bytes())["message"]["total-results"] == 0
    for r, b in zip(refs, x.iter("ref"), strict=True):
        assert b.get("id") == r["ref"] and (
            r["ref"] == "B7" or r["identifier"] in tx(b)
        )
    paper = tx(x.getroot())
    pdf = subprocess.check_output(
        ["pdftotext", "-layout", str(raw / "jpdf"), "-"]
    ).decode()
    for t in [paper, pdf]:
        for token in [
            "NR3A4",
            "54 years",
            "56 years",
            "22 eligible",
            "enrolled 23",
            "22 patients",
            "46.1%",
        ]:
            assert token in t, token
        assert t.count("46.1%") >= 3
    assert all(
        t in paper
        for t in [
            "10 evaluable",
            "in one case and stable disease in five cases",
            "three patients received trabectedin",
            "other regimens",
            "two patients experiencing stable disease",
            "two patients experiencing progression",
        ]
    )
    trial = tx(
        xml("pubmed").xpath(
            '//PubmedArticle[MedlineCitation/PMID="31331701"]//Abstract'
        )[0]
    )
    assert all(
        t in trial
        for t in [
            "26 patients entered",
            "23 met the eligibility",
            "22 patients (one patient died",
        ]
    )
    figures(raw)
    print(
        "Verified source receipts, table cells, article, trial abstract, notices and colored plateaus"
    )


def main():
    checks = data("checks")
    assert [r["id"] for r in checks] == [f"padua-{i:02}" for i in range(1, 48)]
    assert {r["report"] for r in checks} == {"10.3389/fonc.2020.00828"}
    cov = data("coverage")
    assert {r["area"] for r in cov} == {
        "text",
        "results",
        "tables",
        "figures",
        "linked sources",
        "supplements",
    }
    assert {r["record"] for r in cov} == {"PMID:32612944"}
    refs = data("references")
    assert [r["ref"] for r in refs] == [f"B{i}" for i in range(1, 25)]
    tables = data("tables")
    numbers(tables)
    survival()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]), tables, refs)
    print("Padua paper checked", len(checks), "comparisons", len(cov), "coverage rows")


if __name__ == "__main__":
    main()
