"""Recheck clinical and literature comparisons in the 2025 registry."""

import csv
import hashlib
import json
import subprocess
import sys
import zipfile
from itertools import combinations
from math import log, sqrt
from pathlib import Path
from xml.etree import ElementTree as E

import numpy as np
from scipy.optimize import root
from scipy.special import expit
from scipy.stats import chi2_contingency, fisher_exact, norm

here = Path(__file__).resolve().parent
prior = here.parents[1] / "2026-12-16-emc-systematic" / "registry"


def rows(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def txt(x):
    return " ".join("".join(x.itertext()).split())


q = norm.ppf(0.975)
# Sensitivity example. Upper limb fixed at zero deaths (limiting fit).
# Rows are lower limb without then with spread, trunk without then with.
R = np.array([[1, 0, 0], [1, 0, 1], [1, 1, 0], [1, 1, 1]], dtype=float)


def fit(trunk, deaths, spread):
    n = np.array([58, 21, 27, 14])
    target = np.array([deaths, trunk, spread])

    def score(b):
        return (n * expit(R @ b)) @ R - target

    result = root(score, [-5, 2, 3])
    assert result.success and np.max(abs(score(result.x))) < 1e-7
    b = result.x
    p = expit(R @ b)
    se = np.sqrt(np.diag(np.linalg.inv(R.T @ np.diag(n * p * (1 - p)) @ R)))
    return np.array(
        [np.exp(b), np.exp(b - q * se), np.exp(b + q * se), 2 * norm.sf(abs(b) / se)]
    ).T[1:]


def supp():
    assert 58 + 21 + 27 + 14 + 14 == 134 and 21 + 14 + 4 == 39
    # Two realizations of the same margins with different cells.
    for d in ([0, 2, 1, 6], [1, 1, 0, 7]):
        assert (np.array(d) @ R == [9, 7, 8]).all()
    x = fit(7, 9, 8)
    assert np.array_equal(
        x[:, :3].round(2), [[8.52, 1.50, 48.36], [26.26, 2.99, 231.04]]
    )
    assert np.array_equal(x[:, 3].round(3), [0.016, 0.003])
    # Change a single surviving lower limb case without spread to a death in the hypothetical counts.
    y = fit(7, 10, 8)
    print(
        "S1 limiting model matched, hypothetical additional death gives odds ratios",
        y[:, 0].round(2),
    )
    return x, y


def km(risk):
    s = 1
    g = 0
    for n in risk:
        s *= 1 - 1 / n
        g += 1 / (n * (n - 1))
    l = log(s / (1 - s))
    e = q * sqrt(g) / (1 - s)
    return np.array([s, expit(l - e), expit(l + e)]) * 100


def fitsets(group, n, start, events):
    # strictly descending risk sizes at distinct event times, respecting the later plotted steps
    return [
        v[::-1]
        for v in combinations(range(start, n + 1), events)
        if abs(km(v[::-1]) - group).max() < 0.05
    ]


def curves():
    stage = [75.8, 54.7, 89.1]
    tr = fitsets([72.7, 45.3, 89.5], 16, 4, 4)
    co = fitsets([78.6, 42, 94.9], 13, 4, 2)
    assert tr == [(16, 15, 13, 10)] and co == [(12, 7)]
    # Later event risk 6 for both groups, 3 in each treatment group.
    pooled = fitsets(stage, 29, 7, 6)
    assert pooled == [(29, 28, 26, 25, 20, 14), (29, 28, 27, 23, 21, 14)]
    # Bound at events 3 (treated) and 4 (untreated) by the size of each treatment risk set.
    assert all(r[2] > 13 + 13 or r[3] > 12 + 12 for r in pooled)
    # Illustrate precision sensitivity with a feasible joint path based on the figure.
    u = np.array([16, 15, 13, 12, 10, 7, 3, 0])
    v = np.array([13, 13, 13, 12, 11, 7, 3, 2])
    event = np.array([1, 1, 1, 0, 1, 0, 1, 0])
    assert (np.diff(u) <= -event[:-1]).all() and (np.diff(v) <= event[:-1] - 1).all()
    assert tuple(u[event == 1]) == tr[0] + (3,) and tuple(v[event == 0]) == co[0] + (2,)
    candidate = km((u + v)[:6])
    f = u / (u + v)
    p = 2 * norm.sf(abs(sum(event - f)) / sqrt(sum(f * (1 - f))))
    assert abs(candidate - stage).max() < 0.1 and abs(p - 0.276) < 0.001
    print(
        "Near fit only for common analysis with logit Greenwood limits",
        candidate.round(4),
        round(p, 6),
    )
    # Figure 2 displayed red plateau and logit Greenwood band for a single event time
    s = (759 - 264.5) / (759 - 18)
    assert abs(s - 2 / 3) < 0.002
    for d in (1, 2):
        lim = expit(log(2) + np.array([-1, 1]) * q * sqrt(1 / d + 1 / (2 * d)))
        delta = abs(lim - (759 - np.array([644, 50])) / 741).max()
        assert (delta < 8 / 741) == (d == 1)
    assert 90 < (827 - 119) * 120 / (1054 - 119) < 92


def tables():
    # No distant disease and no surgery, by subtraction. Rows are separate marginal classifications.
    for initial, operated in [
        ([81, 61], [76, 58]),
        ([128, 14], [121, 13]),
        ([81, 15, 46], [79, 14, 41]),
        ([22, 120], [22, 112]),
        ([62, 80], [57, 77]),
        ([104, 22, 8, 8], [104, 22, 8, 0]),
        ([132, 10], [125, 9]),
    ]:
        assert (
            sum(initial) == 142
            and sum(operated) == 134
            and min(np.subtract(initial, operated)) >= 0
        )
    assert 27 + 2 == 29 and 6 + 1 + 1 == 8
    assert 27 + 16 - 29 == 14 and 27 + 13 - 29 == 11
    assert 4 + 88 + 1 + 28 + 1 + 8 + 4 == 134 and sum([1, 9, 5, 1, 9, 4]) == 29
    assert 4 + 5 == 9 and 24 + 110 == 134
    assert 2 * 30 == 60 and 5 * 2 == 10
    assert round(fisher_exact([[9, 13], [18, 33]]).pvalue, 2) == 0.79
    assert round(fisher_exact([[1, 9], [7, 10]]).pvalue, 3) == 0.190
    assert (
        round(chi2_contingency([[1, 9], [7, 10]], correction=False).pvalue, 3) == 0.087
    )
    assert 50 + 10 + 1 + 1 == 62 and 67 - 62 == 5
    assert 172 - 156 == 16 and round(10 / 44 * 100) == 23


def rawcheck(raw):
    for k, d in json.loads((here / "sources.json").read_text())["items"].items():
        if d.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == d["sha256"], k
    import pymupdf

    m = E.parse(raw / "japan")
    assert (
        sum("MOESM" in t.text for t in E.parse(raw / "oaFiles").findall(".//{*}Key"))
        == 1
    )
    assert not E.parse(raw / "pm").findall(".//CommentsCorrections")
    assert json.loads((raw / "crossfwd").read_text())["message"]["total-results"] == 0
    assert "truncal location [13, 21, 29]" in txt(m.find(".//body"))
    for i, key in enumerate((5, 7, 10), 1):
        p = pymupdf.open(raw / "jpdf2")[key - 1]
        im = pymupdf.Pixmap(p.parent, p.get_images()[0][0])
        a = (
            np.frombuffer(im.samples, dtype=np.uint8)
            .reshape(im.height, im.width, -1)
            .astype(int)
        )
        red = (a[:, :, 0] > 152) & (a[:, :, 1] < 135) & (a[:, :, 2] < 161)
        blue = (a[:, :, 2] > 163) & (a[:, :, 0] < 130) & (a[:, :, 1] < 155)
        if i == 2:
            assert abs(np.where(red[:752, :1050].sum(axis=0) > 200)[0].mean() - 827) < 4
            for x, y in [(310, 18), (919, 264.5)]:
                assert abs(np.median(np.where(red[:755, x])[0]) - y) < 2
            z = np.where(a[35:706, 930, 1] < 228)[0] + 35
            assert abs(z[0] - 50) < 3 and abs(z[-1] - 644) < 3
            for x, y in [(300, 89), (500, 104), (590, 123), (770, 146), (950, 207)]:
                assert abs(np.median(np.where(blue[:755, x])[0]) - y) < 2
        if i != 2:
            for mask, pts in (
                [
                    (
                        red,
                        [
                            (35, 155),
                            (56, 161),
                            (88, 177),
                            (116, 185),
                            (149, 245),
                            (190, 367),
                            (250, 653),
                            (462, 867),
                        ],
                    )
                ]
                if i == 1
                else [
                    (blue, [(46, 176), (100, 183), (150, 200), (211, 275), (377, 723)]),
                    (red, [(61, 208), (140, 410), (325, 959)]),
                ]
            ):
                for y, x in pts:
                    assert mask[y, x - 4 : x + 5].any()
    w = E.fromstring(zipfile.ZipFile(raw / "jsupp").read("word/document.xml"))
    assert "26.26 (2.99-231.04)" in txt(w) and "8.52 (1.50-48.36)" in txt(w)
    a = E.parse(raw / "refs")
    refs = {txt(t.find(".//PMID")): t for t in a.findall(".//PubmedArticle")}
    for info, r in zip(rows("references.csv"), m.findall(".//ref"), strict=True):
        if info["ref"] == "7":
            continue
        pid = r.find('.//ext-link[@ext-link-type="pmid"]').get(
            "{http://www.w3.org/1999/xlink}href"
        )
        assert pid == info["pmid"] and pid in refs
        if info["ref"] != "26":
            d = refs[pid].find('.//ArticleId[@IdType="doi"]')
            assert txt(d).lower() == info["doi"].lower()
    assert "41.4%" in txt(refs["35962783"].find(".//Abstract"))
    assert "DMFS (p = 0.09)" in txt(refs["32572850"].find(".//Abstract"))
    assert "P =.79" in txt(E.parse(raw / "ref13").find(".//body"))
    assert "HR 3.9" in txt(E.parse(raw / "ref14").find(".//body"))
    assert "30 mg/m2/day" in txt(E.parse(raw / "ref28").find(".//body"))
    z = pymupdf.open(raw / "ref29")
    assert "Local recurrence was excluded" in " ".join(z[3].get_text().split())
    assert "20, 21, and 7" in " ".join(z[5].get_text().split())
    y = pymupdf.open(raw / "oa30pdf1")
    assert "greatest benefit from RT.25,26" in " ".join(
        y[4].get_text().replace("ﬁ", "fi").split()
    )
    assert "from first-line therapy" in " ".join(
        y[9].get_text().replace("ﬁ", "fi").split()
    )
    assert "myxoid liposarcoma, vascular sarcoma and myxofibrosarcoma" in txt(
        E.parse(raw / "gpm").find(".//Abstract")
    )
    assert "chondrosarcoma" not in txt(E.parse(raw / "g26oa").find(".//body")).lower()
    assert json.loads((raw / "esmonotice").read_text())["message"]["total-results"] == 0
    assert "R156-20260403" in (raw / "fullwf").read_text()
    print(
        "Source evidence, plots, supplemental table and reference identities checked."
    )


if __name__ == "__main__":
    tables()
    supp()
    curves()
    assert [r["ref"] for r in rows("references.csv")] == list(map(str, range(1, 38)))
    assert {r["area"] for r in rows("coverage.csv")} == {
        "text",
        "tables",
        "figures",
        "results",
        "supplements",
        "linked sources",
    }
    for i, r in enumerate(rows("checks.csv"), 1):
        assert (
            r["id"] == f"jseries-{i:02}"
            and r["report"]
            == (
                "10.1186/s13018-025-06245-6"
                if i < 30
                else "10.1016/j.annonc.2021.07.006"
            )
            and all(r.values())
        )
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1]).resolve()
        rawcheck(raw)
    if prior.is_dir():
        subprocess.run(
            [sys.executable, "-B", str(prior / "check.py"), *sys.argv[1:]], check=True
        )
