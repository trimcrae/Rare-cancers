"""Test how many Choi responses could be accounted for by the printed size changes."""

import csv
import hashlib
import json
import sys
from collections import Counter
from itertools import product
from pathlib import Path

here = Path(__file__).resolve().parent
header = ("position", "x", "category", "top_y", "bottom_y")


def digitize(raw, off, threshold):
    import numpy as np
    import pymupdf

    with pymupdf.open(raw / "trial.pdf") as doc:
        pix = pymupdf.Pixmap(doc, doc[5].get_images()[0][0])
        a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(583, 1033, 3).astype(int)
    # Work at equally spaced centers, including two asterisks for no change.
    key = a[70:157:26, 861, :]
    assert key.tolist() == [[192, 0, 0], [255, 217, 102], [146, 208, 80], [0, 176, 80]]
    out = []
    for i, x0 in enumerate(np.linspace(84, 994, 60).round().astype(int), 1):
        x = x0 + off
        y = np.where(np.ptp(a[:, x], axis=-1) > threshold)[0]
        if x > 840:
            y = y[y > 200]  # remove legend
        if len(y) == 0:
            assert i in (29, 30) and a[346:355, x0 - 4 : x0 + 4].min() < 35
            out.append((i, int(x0), "zero", 355, 355))
        else:
            # Read away from dashed reference lines.
            c = a[354 if y[0] < 355 else 355, x]
            g = ("PD", "SD", "PR", "CR")[np.abs(key - c).sum(axis=1).argmin()]
            out.append((i, int(x0), g, int(y[0]), int(y[-1])))
    return out


def check(rows):
    assert len(rows) == 60 and Counter(r[2] for r in rows) == {
        "SD": 34,
        "zero": 2,
        "PD": 11,
        "PR": 12,
        "CR": 1,
    }
    assert [r[0] for r in rows if r[2] == "zero"] == [29, 30]
    # Treat borderline bars generously. Vary each bar end and both axis ticks.
    counts = set()
    for e, z, h in product((-2, 2), repeat=3):
        cutoff = (355 + z) * 0.9 + (531 + h) * 0.1
        cnt = sum(r[4] + 0.5 + e >= cutoff for r in rows)
        counts.add(cnt)
    assert max(counts) == 25 and min(counts) in (19, 20), counts
    assert all(r[4] + 0.5 - 2 > 374.6 for r in rows if r[2] == "PR")
    # Disjoint RECIST groups covered by 25 Choi PRs.
    feasible = []
    for n in (46, 49, 52):
        table = [
            (resp, sd, pd, miss)
            for resp, sd, pd, miss in product(
                range(7), range(26), range(8), range(n - 46 + 1)
            )
            if resp + sd + pd + miss == 25
        ]
        a = min(sd + pd for _, sd, pd, _ in table)
        b = min(sd for _, sd, _, _ in table)
        c = 25 - (max(counts) - 7) - (n - 46)
        feasible.append((a, b, c))
    assert feasible == [(19, 12, 7), (16, 9, 4), (13, 6, 1)]
    if __name__ == "__main__" and len(sys.argv) == 1:
        print(
            "16+ classified stable or progressive by RECIST among 25 Choi PRs if both groups within 49."
        )
    assert (
        13 - 7 == 6
        and 1 + 3 + 26 + 13 == 43
        and 1 + 5 + 33 + 7 == 46
        and 25 + 10 + 5 == 40
    )


def evidence(raw, rows):
    import pymupdf
    from lxml import etree

    for k, m in json.loads((here / "sources.json").read_text()).items():
        assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == m["sha256"]

    def t(k):
        return " ".join(" ".join(etree.parse(raw / k).find("body").itertext()).split())

    main = t("trial.xml")
    for s in [
        "seven partial responses among 14",
        "three had stable disease and four had progressive disease",
        "1 complete response in 46",
        "5 partial responses",
        "33 stabilizations",
        "7 progressions",
        "25 patients with partial response (63%), 10 with stable disease (25%) and 5 with progressive disease",
        "extraskeletal myxoid chondrosarcoma (n=1)",
        "All evaluable patients (N=60)",
        "No size variation",
        "at least one radiological assessment",
    ]:
        assert s in main, s
    assert (
        "one RECIST and two Choi partial responses out of four patients with EMC"
        in t("review.xml")
    )
    ab = " ".join(json.loads((raw / "interim.json").read_text())["abstract"].split())
    for s in [
        "1 CR (2.3%), 3 PR (7%), 26 SD",
        "13 PD (30%)",
        "19 PR (61.3%), 8 SD (25.8%) and 4 PD",
    ]:
        assert s in ab
    with pymupdf.open(raw / "v8.pdf") as d:
        s = " ".join(d[49].get_text().split())
        for piece in ["10% of SLD or decrease", "15% UH", "Sum of longest diameter"]:
            assert piece in s, piece
    for off, threshold in product((-2, 0, 2), (40, 60, 80)):
        q = digitize(raw, off, threshold)
        check(q)
        for r, u in zip(rows, q):
            assert r[:3] == u[:3] and abs(r[3] - u[3]) <= 1 and abs(r[4] - u[4]) <= 1, (
                r,
                u,
            )
    assert digitize(raw, 0, 60) == rows


if __name__ == "__main__":
    with (here / "size.csv").open() as f:
        reader = csv.reader(f)
        assert next(reader) == list(header)
        rows = [(int(i), int(x), label, int(t), int(b)) for i, x, label, t, b in reader]
    check(rows)
    if len(sys.argv) > 1:
        evidence(Path(sys.argv[1]), rows)
