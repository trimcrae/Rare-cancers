"""Verify public group summaries. Re-read figures, workbook and GEO with an archive."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from itertools import product
from math import comb, erfc, exp, sqrt
from pathlib import Path
from statistics import mean, stdev

here = Path(__file__).resolve().parent
src = json.loads((here / "sources.json").read_text())


# S3C five event times, sizes of risk sets, and counts in the group of interest.
# Count each death only once. At each time d = 1, so the variance is f(1-f).
def logrank(group, events):
    shares = [a / b for a, b in zip(group, [12, 11, 10, 5, 4], strict=True)]
    return erfc(abs(events - sum(shares)) / sqrt(2 * sum(x * (1 - x) for x in shares)))


assert round(logrank([6, 5, 4, 0, 0], 3), 3) == 0.055
assert round(logrank([6, 5, 4, 1, 0], 4), 4) == 0.0099
assert round(logrank([4, 3, 3, 2, 2], 2), 2) == 0.85
assert (
    22 - 7 - 1 - 2
    == 12
    == 7 + 2 + 2 + 1
    == 3 + 1 + 8
    == 9 + 1 + 2
    == 4 + 2 + 6
    == 3 + 4 + 5
)
assert round(5 / 7, 2) == 0.71 and round(100 * 7 / 12, 1) == 58.3
assert round(1 - 0.9013, 2) == 0.10 and 467 + 83 == 550
assert 9909 - 9500 == 409 and 19 + 59 == 78 and 19 + 128 == 147
assert 6 + 17 + 6 + 5 + 6 + 2 == 42 and round(2 / comb(10, 5), 4) == 0.0079
# Figure S4, six rows, including blank cells.
pvals = [
    0.005,
    0.093,
    0.173,
    0.689,
    0.689,
    0.936,
    0.128,
    0.066,
    0.045,
    1,
    0.630,
    0.753,
    0.020,
    0.471,
    0.378,
    1,
    0.521,
    0.753,
    0.575,
    0.575,
    0.575,
    0.575,
    0.066,
    0.936,
    0.128,
    0.689,
    0.471,
    1,
    0.689,
    0.422,
    0.936,
    0.298,
    0.936,
]
assert len(pvals) == 33
# Sensitivity only. Fill two unreported comparisons conservatively with 1.
q = sorted([*pvals, 0.006, 1, 1])
assert all(p > i * 0.05 / 36 for i, p in enumerate(q, 1))
assert all(p > i * 0.05 / len(pvals) for i, p in enumerate(sorted(pvals), 1))
print("Two-sided log-rank p", logrank([6, 5, 4, 0, 0], 3), logrank([6, 5, 4, 1, 0], 4))
if (here / "checks.csv").is_file():
    with (here / "checks.csv").open(encoding="utf-8") as f:
        checks = list(csv.DictReader(f))
    assert all(r["report"] == src["doi"] and r["root"] for r in checks)
    assert len({r["id"] for r in checks}) == len(checks) == 33
    print("Checks", len(checks))


def archive(folder):
    import openpyxl
    from docx import Document
    from PIL import Image
    from scipy.stats import mannwhitneyu

    for k, r in src["receipts"].items():
        if "sha256" in r:
            assert (
                hashlib.sha256((folder / k).read_bytes()).hexdigest() == r["sha256"]
            ), k
    assert json.loads((folder / "updates").read_text())["message"]["total-results"] == 0
    assert json.loads((folder / "epmc").read_text())["hitCount"] == 1
    assert not ET.parse(folder / "pubmed").findall(".//CommentsCorrections")
    article = " ".join(
        "".join(ET.parse(folder / "article").getroot().itertext()).split()
    )
    assert all(
        k in article
        for k in [
            "9,909 genes",
            "COL12A1",
            "0.0099",
            "0.9013",
            "MCP-counter (P = 0.006)",
        ]
    )

    def asset(s):
        return folder / ("peerj-14-21497-s00" + s)

    # Event order and group indicators from survival dots and annotation strips.
    img = Image.open(asset("5.png")).convert("RGB")
    xs = [round(768 + 29.5 * i) for i in range(12)]

    def red(y):
        return [img.getpixel((x, y))[0] > 150 for x in xs]

    high = red(532)
    poor = red(563)
    event = [not a for a in red(547)]
    assert high == [False] * 6 + [True] * 6 and sum(poor) == 6 and sum(event) == 5

    def dot(x):
        rows = [y for y in range(290, 505) if sum(img.getpixel((x, y))) < 680]
        assert rows and max(rows) - min(rows) <= 10
        return mean(rows)

    y = list(map(dot, xs))
    assert min(abs(a - b) for i, a in enumerate(y) for b in y[:i]) > 4
    # Smaller screen y coordinate denotes longer survival.
    times = sorted([a for a, d in zip(y, event) if d], reverse=True)
    assert [sum(a <= b for a in y) for b in times] == [12, 11, 10, 5, 4]
    for group, want, events in [(high, [6, 5, 4, 1, 0], 4), (poor, [6, 5, 4, 0, 0], 3)]:
        assert [sum(a <= b and g for a, g in zip(y, group)) for b in times] == want
        assert sum(g and d for g, d in zip(group, event)) == events

    def check_ranking(score):
        pairs = [
            (i, j) for i, j in product(range(12), repeat=2) if event[i] and y[i] > y[j]
        ]
        assert len(pairs) == 37
        assert sum(score[i] > score[j] for i, j in pairs) == 35

    check_ranking(range(12))
    book = openpyxl.load_workbook(asset("9.xlsx"), read_only=True)
    assert len(book.sheetnames) == 1
    it = book.active.values
    aliases = list(next(it)[1:])
    genes = {g: list(v) for g, *v in it}
    assert len(genes) == 9500 and len(aliases) == 12
    # Match the exact published column labels from S3C without exporting patient records.
    cols = [
        aliases.index(f"Si{n:02d}")
        for n in (22, 1, 10, 20, 5, 15, 14, 9, 19, 2, 16, 17)
    ]
    panel = [genes[k] for k in ("PXN", "H1FX", "TYMS")]
    for scale in [False, True]:
        for w in [
            (1.16, 1.58, 1.0),
            *product([1.155, 1.165], [1.575, 1.585], [0.95, 1.05]),
        ]:
            scores = [
                sum(
                    k * (v[i] - mean(v)) / (stdev(v) if scale else 1)
                    for k, v in zip(w, panel)
                )
                for i in cols
            ]
            assert max(scores[:6]) < min(scores[6:])
            assert sorted(range(12), key=scores.__getitem__) == [
                1,
                0,
                2,
                4,
                3,
                5,
                6,
                7,
                8,
                9,
                10,
                11,
            ]
            check_ranking(scores)
    models = Document(asset("1.docx")).tables[0].rows[1:]
    assert len(models) == 9
    for i, row in enumerate(models):
        var, hr, ci, p, _ = [c.text for c in row.cells]
        lower, upper = map(float, ci.split("-"))
        assert lower < float(hr) < upper
        assert ((lower > 1 or upper < 1) != (float(p) < 0.05)) == (var == "Metastasis")
    values = Document(asset("2.docx")).tables[0].rows[1].cells
    targets = []
    for name, b, ci, p, emp in zip(*(c.text.splitlines() for c in values), strict=True):
        hr, lo, hi = map(float, re.findall(r"[\d.]+", ci))
        assert lo < hr < hi and (lo > 1 or hi < 1) and max(float(p), float(emp)) < 0.05
        assert abs(exp(float(b)) / hr - 1) < 0.002
        targets.append((hr, name))
    assert len(targets) == 14
    assert [g for hr, g in sorted(targets, reverse=True) if hr > 2] == [
        "ZSCAN21",
        "TYMS",
        "PXDN",
        "TRIM11",
        "H1FX",
        "PXN",
    ]
    assert [g for hr, g in targets if hr < 1] == ["COL16A1"]
    assert {g for hr, g in targets if g not in genes} == {
        "IFT2",
        "RPTN",
        "MCM2",
        "NUF2",
    }
    identity = json.loads((folder / "GSE6481-identity.json").read_text())
    assert (
        len(identity["all105_samples"]) == 105
        and identity["histology_counts"]["Myxoid liposarcoma"] == 19
        and not identity["EMC_explicit_matches"]
    )
    x = json.loads((folder / "expression-results.json").read_text())
    for gene, fc, pval in [
        ("PXN", -0.02, 0.793),
        ("TYMS", 0.02, 0.739),
        ("H1FX", -0.26, 0.129),
    ]:
        values = x["array_gene_values"][gene]["values"]
        for drop in [False, True]:
            a, b = [], []
            for r in x["array_all_sample_metadata"]:
                if drop and r["diagnosis"] == "Skeletal muscle pools":
                    continue
                (a if r["diagnosis"].startswith("Extraskeletal") else b).append(
                    values[r["gsm"]]
                )
            assert len(a) == 6 and len(b) == 36 - 2 * drop
            effect = round(mean(a) - mean(b), 3)
            p = round(
                mannwhitneyu(a, b, alternative="two-sided", method="exact").pvalue, 3
            )
            print(gene, len(a), len(b), effect, p)
            if not drop:
                assert round(effect, 2) == fc and p == pval
    print(
        "Archive validated. Both scoring conventions and rounded coefficient ranges yield 35/37 concordant."
    )


if len(sys.argv) > 1:
    archive(Path(sys.argv[1]))
