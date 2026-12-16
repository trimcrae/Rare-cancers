"""Verify selected clinical and diagnostic claims in Song et al. (2023)."""

import csv
import hashlib
import html
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from itertools import product
from math import erfc, sqrt
from pathlib import Path

from scipy.stats import chi2, chi2_contingency, fisher_exact, ttest_ind_from_stats

here = Path(__file__).resolve().parent
# T2 and T3, same 11 diagnoses in display order. People, recurrent lesions, postoperative lesions.
hist = [
    (1, 1, 1),
    (3, 0, 3),
    (1, 0, 2),
    (11, 6, 11),
    (6, 10, 7),
    (5, 12, 3),
    (1, 3, 1),
    (1, 1, 0),
    (3, 2, 2),
    (3, 5, 3),
    (2, 0, 3),
]
# Table and one-based XML row, feature counts, nominal comparison and display.
features = [
    (4, 2, 25, 22, "peripheral", "0.907"),
    (4, 3, 11, 12, "deep", "0.583"),
    (4, 4, 7, 3, "regional", "0.241"),
    (4, 5, 30, 9, "well-defined", "<0.001"),
    (4, 7, 39, 20, "nodular", "<0.001"),
    (5, 2, 12, 2, "T1", "0.007"),
    (5, 5, 34, 15, "T2", "<0.001"),
    (5, 8, 38, 27, "FS-T2", "0.020"),
    (5, 11, 20, 3, "strong", "<0.001"),
    (5, 14, 37, 30, "DWI", "0.294"),
    (5, 18, 22, 5, "impeded", "<0.001"),
]
# Expected values from Table 6 in tenths of percentage point.
reported = [
    [750, 750, 750, 769, 730],
    [975, 444, 724, 661, 941],
    [500, 917, 697, 870, 623],
    [550, 861, 697, 815, 633],
]


def plain(node):
    return " ".join(" ".join(node.itertext()).split())


def content(p):
    return " ".join(
        html.unescape(
            re.sub(
                "<[^>]+>",
                " ",
                re.sub(
                    "<(script|style)\\b.*?</\\1>",
                    "",
                    p.read_text(),
                    flags=re.IGNORECASE | re.DOTALL,
                ),
            )
        ).split()
    )


def raw_checks(folder):
    m = json.loads((here / "sources.json").read_text())
    for key, item in m["files"].items():
        if item["status"] == 200:
            assert (
                hashlib.sha256((folder / key).read_bytes()).hexdigest()
                == item["sha256"]
            ), key
    t = ET.parse(folder / "main.xml")
    assert not t.findall(".//supplementary-material")
    tabs = [
        [[plain(c) for c in row] for row in tb.iter("tr")]
        for tb in t.iter("table-wrap")
    ]
    for i, (r, s) in enumerate(zip(tabs[1][4:], tabs[2][1:12], strict=True)):
        assert r[-2] == s[-3]
        assert (int(r[-1]), int(s[-2]), int(s[-1])) == hist[i]
        assert (r[-2] == "Extraskeletal myxoid chondrosarcoma") == (i == 2)
    for a, b, x, y, _, p in features:
        r = tabs[a - 1][b - 1]
        assert (int(r[-3]), int(r[-2]), r[-1].split()[0]) == (x, y, p)
    for j, sets in [
        (2, [(13, 16), (17, 18), (19, 21), (22, 23), (24, 25)]),
        (3, [(5, 6), (7, 8)]),
        (4, [(2, 4), (5, 7), (8, 10), (11, 13), (14, 16), (18, 19)]),
    ]:
        for start, end in sets:
            pairs = []
            for row in tabs[j][start - 1 : end]:
                tail = row[:-1] if j != 2 and len(pairs) == 0 else row
                pairs.append(list(map(int, tail[-2:])))
            assert [sum(v) for v in zip(*pairs)] == [40, 36]
    assert [[round(10 * float(x)) for x in row[1:]] for row in tabs[5][1:]] == reported
    assert tabs[3][8][-3:] == ["2.6 ± 2.2", "1.7 ± 1.0", "0.020 *"]
    assert tabs[4][16][-3:] == ["1297.0 ± 590.9", "1634.6 ± 462.7", "0.008 *"]
    figs = {f.findtext("label"): plain(f) for f in t.iter("fig")}
    for k, statement in enumerate(
        [
            "confirmed as recurrence",
            "presumed as postoperative changes",
            "presumed as a postoperative change",
            "confirmed as recurrence of myxoid liposarcoma",
        ],
        3,
    ):
        assert statement in figs["Figure " + str(k)]
    journal = content(folder / "journal.html")
    pdf = " ".join(
        subprocess.check_output(["pdftotext", "-layout", folder / "pdf", "-"])
        .decode()
        .split()
    )
    assert (
        "Forty recurrent tumors (Figures 3 and 4) were found in 19 patients, and 36 postoperative changes (Figures 5 and 6)"
        in pdf
    )
    normalized = (
        journal.replace("( Figure", "(Figure").replace("4 )", "4)").replace("6 )", "6)")
    )
    assert (
        "Forty recurrent tumors (Figure 3 and Figure 4) were found in 19 patients, and 36 postoperative changes (Figure 5 and Figure 6)"
        in normalized
    )
    for s in (journal, pdf, plain(t.getroot())):
        for a in (
            "were then presumed as postoperative changes",
            "confirmed as recurrence of myxoid liposarcoma",
            "did not present the diagnostic performance",
            "55.0 86.1 69.7 81.5 63.3",
            "facilitated water diffusion (69%)",
            "Extraskeletal myxoid chondrosarcoma 1",
        ):
            assert a in s, a
    assert "26 August 2026" in content(folder / "history")
    assert not ET.parse(folder / "pm.xml").findall(".//CommentsCorrections")
    assert (
        json.loads((folder / "updates").read_bytes())["message"]["total-results"] == 0
    )
    assert json.loads((folder / "search2").read_bytes())["esearchresult"]["idlist"] == [
        "37445404"
    ]
    assert {
        str(x["id"])
        for x in json.loads((folder / "epmc").read_bytes())["citationList"]["citation"]
    } == {"39767154", "40676177"}
    assert set(
        json.loads((folder / "epncite").read_bytes())["linksets"][0]["linksetdbs"][0][
            "links"
        ]
    ) == {"39767154", "40676177"}
    assert len(json.loads((folder / "ocite").read_bytes())["results"]) == 4
    for paper, token in zip(
        m["citing"], ["needle angle", "surgical-access pathway"], strict=True
    ):
        r = ET.parse(folder / paper["file"])
        assert paper["doi"] in [
            i.text for i in r.findall("front/article-meta/article-id")
        ]
        (rid,) = [i.get("id") for i in r.iter("ref") if m["doi"] in plain(i)]
        hits = [
            plain(p)
            for p in r.iter("p")
            if any(x.get("rid") == rid for x in p.iter("xref"))
        ]
        assert len(hits) == 1 and token in hits[0]


if __name__ == "__main__" and len(sys.argv) > 1:
    raw_checks(Path(sys.argv[1]))


def groups():
    # Figure 1 starts with people then switches to lesions.
    assert 41 - 2 - 2 == 37 and 83 - 7 == 76 and 40 + 10 + 26 == 76
    assert [sum(v) for v in zip(*hist)] == [37, 40, 36]
    assert hist[2] == (1, 0, 2)
    both = 19 + 27 - 37
    assert both == 9 and 19 - both == 10 and 27 - both == 18
    # Feasibility check against only the histology and subject totals.
    dp = Counter({(0, 0): 1})
    for n, r, s in hist:
        possible = [
            (i, j)
            for i in range(min(1, r), min(n, r) + 1)
            for j in range(min(1, s), min(n, s) + 1)
            if i + j >= n
        ]
        next_counts = Counter()
        for (x, y), v in dp.items():
            for i, j in possible:
                next_counts[x + i, y + j] += v
        dp = next_counts
    assert dp[19, 27] == 3439
    assert (sum(f[2] for f in features[:3]), sum(f[3] for f in features[:3])) == (
        43,
        37,
    )
    assert 15 + 9 == 24 and 26 + 15 == 41 and 22 + 19 == 41 and 42 + 21 + 13 == 76
    assert 3 + 2 + 2 == 7 and 4 + 2 + 2 + 2 + 1 + 1 == 12 and 2 + 6 + 2 == 10
    assert sum(hist[i][0] for i in (3, 8)) == 14
    assert sum(sum(hist[i][1:]) for i in (3, 8)) == 21


def diagnostic():
    for idx, values in zip([3, 4, 8, 10], reported, strict=True):
        a, b = features[idx][2:4]
        pos, neg = a, 36 - b
        assert [
            round(v * 1000)
            for v in (
                pos / 40,
                neg / 36,
                (pos + neg) / 76,
                pos / (a + b),
                neg / (76 - a - b),
            )
        ] == values
    assert round(100 * (30 - 5) / 36) == 69 and round(1000 * 31 / 36) == 861


def unadjusted():
    for i, (_, _, a, b, _, p) in enumerate(features):
        tab = [[a, b], [40 - a, 36 - b]]
        x = chi2_contingency(tab, correction=False)
        y = chi2_contingency(tab, correction=True)
        f = fisher_exact(tab).pvalue
        q = chi2.sf(x.statistic * 75 / 76, 1)
        if i == 0:
            assert [round(v, 3) for v in [x.pvalue, y.pvalue, f, q]] == [
                0.901,
                1,
                1,
                0.902,
            ]
        elif i < 3:
            assert f"{q:.3f}" == p
        elif p.startswith("<"):
            assert f < 0.001
        else:
            assert f"{f:.3f}" == p

    def sensitivity(diff, sd1, sd2, equal):
        return ttest_ind_from_stats(diff, sd1, 40, 0, sd2, 36, equal_var=equal).pvalue

    # Extremes of the ordinary pooled test at rounding boundaries.
    low = sensitivity(337.7, 590.85, 462.65, True)
    high = sensitivity(337.5, 590.95, 462.75, True)
    assert 0.00743 < low < high < 0.00749
    nominal = sensitivity(337.6, 590.9, 462.7, True)
    assert round(nominal, 3) == 0.007 and round(nominal, 4) == 0.0075
    assert round(sensitivity(337.6, 590.9, 462.7, False), 3) == 0.007
    assert round(sensitivity(0.9, 2.2, 1.0, True), 3) == 0.027
    assert round(sensitivity(0.95, 2.2, 1.0, True), 3) == 0.020


def mh(a, b, x, y, rr, pp):
    # Two strata, A is the number of positives among recurrent lesions.
    score = variance = 0
    for h, j, n, m in [(x, y, rr, pp), (a - x, b - y, 40 - rr, 36 - pp)]:
        t = h + j
        score += h - t * n / (n + m)
        variance += n * m * t * (n + m - t) / ((n + m) ** 2 * (n + m - 1))
    return [
        erfc(v / sqrt(2 * variance)) for v in (abs(score), max(0, abs(score) - 0.5))
    ]


def strata():
    p = [round(v, 3) for y in range(3) for v in mh(12, 2, 2, y, 6, 11)]
    assert p == [0.009, 0.021, 0.006, 0.015, 0.004, 0.010]
    # Illustrative strata defined by myxoid liposarcoma plus EMC.
    for a, b, printed in [(34, 15, 0.001), (38, 27, 0.052)]:
        candidates = [
            mh(a, b, x, y, 12, 5) for x, y in product(range(a - 28, 13), range(6))
        ]
        assert any(round(v, 3) == printed for pair in candidates for v in pair)


if __name__ == "__main__":
    groups()
    diagnostic()
    unadjusted()
    strata()
    print(
        "Verified flow, patient overlap, 20 performance entries and selected test alternatives."
    )


def more_strata():
    # Possible operations by group. Loop over all ways to split each binary
    # location count by the three reported reconstruction types. The marked
    # location variables overlap, so these are separate necessary checks.
    bounds = ((18, 24), (11, 10), (11, 2))

    def sums(v, tot):
        return {
            (a, b, tot - a - b)
            for a in range(v[0] + 1)
            for b in range(v[1] + 1)
            if 0 <= tot - a - b <= v[2]
        }

    def cmh(r, s):
        score = variance = 0
        for i, j, (a, b) in zip(r, s, bounds, strict=True):
            t = i + j
            score += i - a * t / (a + b)
            variance += a * b * t * (a + b - t) / ((a + b) ** 2 * (a + b - 1))
        return [
            erfc(v / sqrt(2 * variance)) for v in (abs(score), max(0, abs(score) - 0.5))
        ]

    for a, b, p, n, best in [
        (25, 22, 0.984, 3828, 0.984011),
        (11, 12, 0.900, 2574, 0.898271),
        (7, 3, 0.416, 324, 0.420672),
    ]:
        rec = sums([i for i, j in bounds], a)
        post = sums([j for i, j in bounds], b)
        assert len(rec) * len(post) == n
        assert (
            round(
                min((abs(k - p), k) for i, j in product(rec, post) for k in cmh(i, j))[
                    1
                ],
                6,
            )
            == best
        )
    # Compatible radiation-adjusted classifications are possible, not determined.
    for idx in (3, 4, 5, 6, 7, 8, 10):
        a, b = features[idx][2:4]
        vals = [
            v
            for x, y in product(
                range(max(0, a - 14), min(26, a) + 1),
                range(max(0, b - 21), min(15, b) + 1),
            )
            for v in mh(a, b, x, y, 26, 15)
        ]
        assert min(vals) < (0.002 if idx < 5 else 0.047)
        if idx == 7:
            assert max(vals) > 0.16


if __name__ == "__main__":
    more_strata()
    rows = list(csv.DictReader((here / "checks.csv").open()))
    assert len(rows) == 22
    assert all(
        row["id"] == f"reconstruction-{i:02d}" and all(row.values())
        for i, row in enumerate(rows, 1)
    )
