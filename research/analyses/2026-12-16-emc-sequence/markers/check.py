"""Reconstruct central PFS by histology in IMMUNOSARC I from digitized chart data."""

import csv
import hashlib
import json
import sys
from collections import Counter
from itertools import product
from math import erfc, log, sqrt
from pathlib import Path

here = Path(__file__).resolve().parent
classes = ["UPS", "EMC", "ASPS", "SFT", "ES", "CCS", "SS", "ANG"]
sensitive = {"SFT", "EMC", "CCS", "ASPS", "ANG"}  # EHE absent in plotted cohort


def extract(raw):
    import numpy as np
    import pymupdf

    with pymupdf.open(raw / "trial.pdf") as d:
        pix = pymupdf.Pixmap(d, d[5].get_images()[1][0])
        a = (
            np.frombuffer(pix.samples, dtype=np.uint8)
            .reshape((649, 1033, 3))
            .astype(int)
        )
        key = a[436:570:19, 779].copy()
        assert tuple(key[7]) == (192, 0, 0)
        key[7] = (255, 0, 0)
        rows = []
        for i, y in enumerate(np.linspace(30, 597, 49).round().astype(int), 1):
            candidates = []
            for x in (40, 42, 44, 46):
                v = a[y, x]
                g = np.max(abs(key - v), axis=1)
                assert g.min() < 9
                candidates.append(g.argmin())
            assert len(set(candidates)) == 1
            idx = candidates[0]
            last = int(
                np.where(
                    np.max(abs(a[y, : 730 if y > 425 else 995] - key[idx]), axis=1) < 12
                )[0][-1]
            )
            arrow = int(np.max(a[y, last + 4 : last + 14, 0]) < 110)
            rows.append((i, classes[idx], last, arrow))
        return rows


def analyze(rows, group, omit, dx=(1, 1, 1, 1), mark=6):
    r = [
        ((x + dx[2 * int(g in group) + c] - 36) * 25 / 961, int(g in group), 1 - c)
        for _, g, x, c in rows
        if g not in omit
    ]
    table = Counter(r)
    n = [sum(gg == a for _, gg, _ in r) for a in (0, 1)]
    init = n.copy()
    surv = [1.0, 1.0]
    green = [0.0, 0.0]
    fixed = [1.0, 1.0]
    med = [None, None]
    obs = ex = var = 0.0
    for t in sorted({t for t, _, _ in r}):
        d = [table[t, a, 1] for a in (0, 1)]
        m = sum(n)
        events = sum(d)
        if m > 1:
            obs += d[1]
            ex += n[1] * events / m
            var += n[0] * n[1] * events * (m - events) / (m * m * (m - 1))
        for a in (0, 1):
            if d[a]:
                surv[a] *= 1 - d[a] / n[a]
                if surv[a] <= 0.5 + 1e-10 and med[a] is None:
                    med[a] = t
                if t <= mark:
                    green[a] += d[a] / (n[a] * (n[a] - d[a]))
                    fixed[a] = surv[a]
            n[a] -= d[a] + table[t, a, 0]
    se = sqrt(sum(s * s * v for s, v in zip(fixed, green, strict=True)))
    diff = fixed[1] - fixed[0]
    gap = erfc(abs(diff) / se / sqrt(2))
    lr = erfc(abs(obs - ex) / sqrt(2 * var))
    ll = erfc(
        abs(log(-log(fixed[1])) - log(-log(fixed[0])))
        / sqrt(2 * sum(v / log(s) ** 2 for v, s in zip(green, fixed, strict=True)))
    )
    return [init[1], init[0], med[1], med[0], fixed[1], fixed[0], diff, se, gap, ll, lr]


def scenarios():
    yield "all", sensitive, set()
    yield "exclude_ASPS", sensitive, {"ASPS"}
    yield "ANG_in_other_exclude_ASPS", sensitive - {"ANG"}, {"ASPS"}
    for c in classes:
        if c != "ASPS":
            yield "exclude_ASPS_and_" + c, sensitive, {"ASPS", c}


def audit(rows):
    out = []
    for k, g, omit in scenarios():
        base = analyze(rows, g, omit)
        pert = [analyze(rows, g, omit, v) for v in product((-3, 0, 3), repeat=4)]
        lowhigh = [
            fun(p[col] for p in pert) for col in [6, 8, 10] for fun in (min, max)
        ]
        vals = [*base, *lowhigh]
        out.append([k] + [round(v, 6) if v is not None else "NA" for v in vals])
    return out


def independent(rows):
    from scipy.stats import CensoredData, ecdf, logrank

    for _, g, omit in scenarios():
        xs = []
        base = analyze(rows, g, omit)
        for i in (0, 1):
            pairs = [
                ((x - 35) * 25 / 961, c)
                for _, label, x, c in rows
                if label not in omit and (label in g) == (i == 0)
            ]
            data = CensoredData.right_censored(*zip(*pairs))
            xs.append(data)
            sf = ecdf(data).sf
            assert abs(sf.evaluate(6) - base[4 + i]) < 1e-8
        assert abs(logrank(*xs).pvalue - base[-1]) < 1e-8


cols = [
    "model",
    "n_sensitive",
    "n_other",
    "median_sensitive",
    "median_other",
    "pfs6_sensitive",
    "pfs6_other",
    "difference",
    "se_difference",
    "wald_p",
    "cloglog_p",
    "logrank_p",
    "diff_low",
    "diff_high",
    "wald_low",
    "wald_high",
    "logrank_low",
    "logrank_high",
]
names = ["CCS", "SS", "UPS", "ASPS", "ANG", "ES", "SFT", "EMC", "EHE"]
margins = [
    [11, 11, 10, 7, 7, 7, 7, 4, 1],
    [4, 4, 4, 6, 4, 5, 4, 3, 0],
    [5, 3, 3, 6, 6, 4, 5, 3, 0],
]


def tissue():
    target = sensitive | {"EHE"}

    def total(case, category):
        return sum(n for g, n in zip(names, case, strict=True) if g in category)

    assert [(total(a, target), sum(a)) for a in margins] == [
        (37, 65),
        (21, 34),
        (25, 35),
    ]
    assert [(total(a, target - {"ASPS"}), sum(a) - a[3]) for a in margins] == [
        (30, 58),
        (15, 28),
        (19, 29),
    ]
    assert [(total(a, {"ASPS", "EMC"}), sum(a)) for a in margins] == [
        (11, 65),
        (9, 34),
        (9, 35),
    ]
    possibles = [
        range(max(0, g + b - n), min(g, b) + 1)
        for n, g, b in zip(*margins, strict=True)
    ]
    both = [x for x in product(*possibles) if sum(x) == 23]
    assert {total(a, target) for a in both} == set(range(13, 22))
    assert {total(a, {"ASPS", "EMC"}) for a in both} == {7, 8, 9}
    assert (
        sum(
            max(v)
            for g, v in zip(names, possibles, strict=True)
            if g not in {"ASPS", "EMC"}
        )
        == 22
    )


def sources(raw, rows):
    import re

    import pymupdf
    from lxml import etree

    for k, m in json.loads((here / "sources.json").read_text()).items():
        if "sha256" in m:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == m["sha256"], k

    def j(k):
        return json.loads((raw / k).read_text())

    def tidy(s):
        return " ".join(s.split())

    x = etree.parse(str(raw / "trial.xml"))
    t = tidy(" ".join(x.find("body").itertext()))
    for s in [
        "sensitivity to antiangiogenic compounds (solitary fibrous sarcoma, extraskeletal myxoid chondrosarcoma, clear cell sarcoma, alveolar soft part sarcoma (ASPS), epithelioid hemangioendothelioma and angiosarcoma)",
        "excluding ASPS from the analysis of PFS",
        "we were not able to find statistical differences between potential antiangiogenic sensitive subtypes and others",
        "False discovery rate was applied",
        "Extraskeletal myxoid chondrosarcoma 0 4 (7)",
        "The arrows represent patients non-progressing",
    ]:
        assert s in t, s
    assert extract(raw) == rows
    with pymupdf.open(raw / "main.pdf") as d:
        assert "Histology was not included as a variable" in tidy(d[11].get_text())
        assert (
            "histologies more sensitive to antiangiogenics and patient outcome"
            in tidy(d[12].get_text())
        )
        a = tidy(d[44].get_text()).split("Diagnosis (central):")[1]
        assert "Extraskeletal myxoid chondrosarcoma" in a
        assert list(map(int, re.findall(r"(\d+) \(\d+%\)", a))) == [
            x for series in margins for x in series
        ]
    with pymupdf.open(raw / "v8.pdf") as d:
        t = tidy(d[29].get_text())
        assert (
            "Stage 2" in t
            and "sensitive to antiangiogenic therapy (SFT, ASPS, CCS, EMC or conventional CS/DDCS)"
            in t
        )
    assert not j("ct")["hasResults"]
    assert len(j("oai")["results"]) == 11 and len(j("crossa")["message"]["items"]) == 90
    assert (
        len(j("epmc")["resultList"]["result"]) == 72
        and len(j("e1a")["resultList"]["result"]) == 150
    )
    assert len(j("ss")["citations"]) == 6 and not j("ss21")["abstract"]
    assert "1536P" in j("cr21")["message"]["title"][0]
    assert len(etree.parse(str(raw / "pubr")).xpath("//PubmedArticle")) == 6
    assert "SARC028" in (raw / "checkpub").read_text() and len(j("sig_art")) == 5
    independent(rows)


if __name__ == "__main__":
    with (here / "bars.csv").open() as f:
        rows = [(int(a), b, int(c), int(d)) for a, b, c, d in list(csv.reader(f))[1:]]
    assert len(rows) == 49 and sum(r[3] for r in rows) == 12
    assert Counter(r[1] for r in rows) == dict(
        zip(classes, [6, 4, 4, 7, 7, 7, 9, 5], strict=True)
    )
    assert [i for i, g, _, c in rows if g == "EMC"] == [4, 8, 9, 14]
    with (here / "results.csv").open() as f:
        assert list(csv.reader(f)) == [cols] + [list(map(str, a)) for a in audit(rows)]
    assert (
        round(analyze(rows, sensitive, {"ASPS"}, mark=168 * 12 / 365.25)[4], 4)
        == 0.6467
    )
    tissue()
    if len(sys.argv) > 1:
        sources(Path(sys.argv[1]), rows)
    print("Histology sensitivity analyses verified")
