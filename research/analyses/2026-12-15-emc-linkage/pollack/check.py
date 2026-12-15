"""Test whether Pollack Figure A and Table 1 match by histology."""

import csv
import hashlib
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

keys = ["UPS", "DDLPS", "LMS", "Other"]


def extract(raw):
    import io

    import numpy as np
    import pymupdf
    from lxml import etree as ET
    from PIL import Image

    def t(x):
        return " ".join(" ".join(x.itertext()).split())

    x = ET.parse(raw / "PMC7489365")
    tab = x.find(".//table-wrap")
    rows = [t(tr) for tr in tab.findall(".//tr")]
    assert rows[rows.index("Best response") + 1 : rows.index("Disease")] == [
        "Not evaluable 1 (3)",
        "Partial response 7 (19)",
        "Progressive disease 7 (19)",
        "Stable disease 22 (59)",
    ]
    groups = {
        k.rsplit(" ", 2)[0]: int(k.rsplit(" ", 2)[1])
        for k in rows[rows.index("Disease") + 1 :]
    }
    assert len(groups) == 17 and sum(groups.values()) == 37
    totals = [
        groups[n]
        for n in [
            "Undifferentiated pleomorphic sarcoma",
            "Dedifferentiated liposarcoma",
            "Leiomyosarcoma",
        ]
    ]
    assert (
        totals == [3, 4, 11]
        and sum(n for k, n in groups.items() if "chondrosarcoma" in k) == 5
    )
    assert groups["Extraskeletal myxoid chondrosarcoma"] == 1
    body = t(x.find("body"))
    for s in [
        "prior to follow-up imaging",
        "Three patients with chondrosarcoma had tumor regression",
        "1 conventional chondrosarcoma with a 26% decrease",
        "11 patients had stable disease with tumor regression",
    ]:
        assert s in body, s
    assert not ET.parse(raw / "pub").xpath(
        '//CommentsCorrections[@RefType="ErratumIn"]'
    )
    assert json.loads((raw / "cr").read_bytes())["message"]["total-results"] == 0
    z = np.array(
        Image.open(raw / "7489365-jamaoncol-e203689-g001.jpg").convert("RGB"),
        dtype=float,
    )
    assert z.shape == (1450, 3892, 3)
    legend = np.array([z[j, 949:963].mean(axis=0) for j in [225, 320, 410, 500]])

    def spans(y):
        u = np.flatnonzero(z[y, 240:1815, :].min(axis=1) < 213) + 240
        return [
            (int(a[0]), int(a[-1]))
            for a in np.split(u, np.flatnonzero(np.diff(u) > 1) + 1)
            if len(a) > 6
        ]

    records = []
    for y in [715, 725]:
        for a, b in spans(y):
            mid = (a + b) // 2
            cats = []
            for dx in [-6, 0, 6]:
                color = (
                    z[716:719, mid + dx].mean(axis=0)
                    if y == 715
                    else z[723:726, mid + dx].mean(axis=0)
                )
                dist = np.linalg.norm(color - legend, axis=1)
                cats.append(keys[int(dist.argmin())])
            assert len(set(cats)) == 1, (mid, cats)
            records.append([str(len(records) + 1), str(a), str(b), str(y), cats[0]])
    centers = [(int(r[1]) + int(r[2])) / 2 for r in records]
    assert all(41 < gap < 47 for gap in np.diff(centers)) and len(centers) == 36
    with pymupdf.open(raw / "7489365-jamaoncol-e203689-s002.pdf") as d:
        pg = d[6]
        assert "Brown" in pg.get_text() and "SD" in pg.get_text()
        pix = Image.open(
            io.BytesIO(d.extract_image(pg.get_images()[0][0])["image"])
        ).convert("RGB")
        assert pix.size == (1089, 1132)
        for xx, ys in [
            (884, [958, 962, 977, 981, 985]),
            (908, [958, 963, 968, 987, 996]),
        ]:
            for yy in ys:
                r, g, b = pix.getpixel((xx, yy))
                assert r > g > b and r - b > 17 and r < 210, (xx, yy, r, g, b)
    return records


def mismatch(observed):
    # One unevaluable patient, all other people plotted exactly once. One relabeling can move one bar.
    costs = {}
    for i, absent in enumerate(keys):
        target = [n - int(i == j) for j, n in enumerate([3, 4, 11, 19])]
        for changes in range(3):
            possible = False
            for edits in itertools.product(
                list(itertools.permutations(range(4), 2)), repeat=changes
            ):
                x = target.copy()
                for a, b in edits:
                    x[a] -= 1
                    x[b] += 1
                if x == observed:
                    possible = True
                    break
            if possible:
                costs[absent] = changes
                break
    assert costs == {"UPS": 2, "DDLPS": 2, "LMS": 1, "Other": 2}
    return costs


if __name__ == "__main__":
    records = list(csv.reader(Path("bars.csv").read_text().splitlines()))[1:]
    assert [int(r[0]) for r in records] == list(range(1, 37))
    n = Counter(r[4] for r in records)
    assert [n[k] for k in keys] == [3, 4, 9, 20]
    print("Minimum relabelings by omitted group", mismatch([n[k] for k in keys]))
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        for k, m in json.loads(Path("sources.json").read_text()).items():
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == m["sha256"]
        assert records == extract(raw)
