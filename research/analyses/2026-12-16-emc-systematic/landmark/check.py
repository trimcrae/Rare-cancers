"""Xie et al. arithmetic. Optional raw files enable full text, appendix and curve tests."""

import csv
import hashlib
import io
import itertools
import json
import sys
import xml.etree.ElementTree as ET
import zipfile
from calendar import monthrange
from collections import Counter
from datetime import date
from fractions import Fraction as F
from pathlib import Path


def intervals():
    with open("intervals.csv") as f:
        lines = list(csv.reader(f))[1:]
    return [
        (int(i), int(kind), best, int(code), int(days), int(c3), int(c6))
        for i, kind, best, code, days, c3, c6 in lines
    ]


def parse_word(d):
    j = json.loads((d / "transcript").read_bytes())
    for k in ("oldest", "waybackraw"):
        with zipfile.ZipFile(d / k) as z:
            tree = ET.fromstring(z.read("word/document.xml"))
        rows = [
            [
                "".join(t.text or "" for t in c.findall(".//{*}t"))
                for c in tr.findall("{*}tc")
            ]
            for tr in tree.findall(".//{*}tr")
        ]
        norm = lambda r: [["".join(x.split()) for x in a] for a in r]
        assert norm(rows) == norm([j["appendix_header"]] + j["appendix_rows"])
    for row in norm(rows)[1:]:
        asdate = lambda s: date(*map(int, s.split("/")))
        start = asdate(row[9])
        assert bool(row[12]) == (int(row[11]) != 0)
        end = asdate(row[12] or "2020/2/2")

        def months(n, start=start):
            y, m = divmod(12 * start.year + start.month - 1 + n, 12)
            return (
                date(y, m + 1, min(start.day, monthrange(y, m + 1)[1])) - start
            ).days

        yield (
            int(row[0]),
            int(row[1]),
            row[10],
            int(row[11]),
            (end - start).days,
            months(3),
            months(6),
        )


def curve(pdf):
    import fitz
    import numpy as np
    from PIL import Image

    with fitz.open(pdf) as p:
        obj = [a[0] for a in p[4].get_images() if a[2:4] == (4499, 3771)]
        assert len(obj) == 1
        pixels = np.asarray(
            Image.open(io.BytesIO(p.extract_image(obj[0])["image"]))
        ).astype("int16")
    for diff in (45, 55, 70):
        blue = pixels[:, :, 2] - pixels[:, :, 0] > diff

        def groups(mask):
            x = np.where(mask)[0]
            return [g for g in np.split(x, np.where(np.diff(x) > 1)[0] + 1) if len(g)]

        xt = [g.mean() for g in groups(blue[3178])]
        yt = [g.mean() for g in groups(blue[:3200, 345])]
        assert len(xt) == 15 and len(yt) == 11
        for i, expected in [(2, 75.93), (4, 54.82), (8, 12.46)]:
            for dx in (-10, 0, 10):
                x = round(xt[i]) + dx
                # Solid step is thicker than the dashed limits.
                hits = groups(blue[:3010, x - 5 : x + 5].sum(axis=1) >= 6)
                g = max(hits, key=len)
                estimate = 100 * (yt[-1] - g.mean()) / (yt[-1] - yt[0])
                assert abs(estimate - expected) < 0.16, (i, x, estimate)
                if dx == 0 and diff == 55:
                    print(
                        "Fig 2",
                        3 * i,
                        "mo",
                        x,
                        int(g.min()),
                        int(g.max()),
                        round(estimate, 2),
                    )


def archive(d, data):
    m = json.loads(Path("sources.json").read_bytes())
    for k, r in m["files"].items():
        assert hashlib.sha256((d / k).read_bytes()).hexdigest() == r["sha256"], k
    assert list(parse_word(d)) == data
    node = ET.parse(d / "xiexml")
    t = lambda n: " ".join("".join(n.itertext()).split())
    t2 = t(node.find('.//table-wrap[@id="T0002"]'))
    for s in (
        "Stable disease ≥ 3 months18",
        "months (more than 2 months)5",
        "Partial response6",
        "Progressive disease4",
        "26/33",
        "18/33",
        "72.90%",
        "4/20",
    ):
        assert s in t2, s
    assert "76.40%" in t(node.find('.//table-wrap[@id="T0003"]'))
    assert "myxoid CS (1/3)" in t(node.getroot())
    reg = json.loads((d / "clinical").read_bytes())
    assert not reg["hasResults"]
    assert (
        reg["protocolSection"]["outcomesModule"]["secondaryOutcomes"][-1]["timeFrame"]
        == "6 months"
    )
    curve(d / "xiepdf")


def main():
    data = intervals()
    assert [x[0] for x in data] == list(range(1, 34))
    assert Counter(r[2] for r in data) == {"PR": 8, "SD": 22, "PD": 3}
    assert Counter(r[1] for r in data if r[2] == "PR") == {0: 4, 1: 1, 2: 1, 4: 2}
    assert [(i, b, c, t) for i, k, b, c, t, _, _ in data if k == 4] == [
        (6, "PR", 4, 636),
        (14, "PR", 0, 843),
        (33, "SD", 4, 327),
    ]
    assert sorted(t / 30 for i, k, b, c, t, _, _ in data if k == 4) == [
        10.9,
        21.2,
        28.1,
    ]
    assert Counter(x[3] for x in data) == {0: 5, 1: 11, 2: 4, 3: 1, 4: 11, 6: 1}
    max_control = 18 + 6
    assert max_control + 5 + 4 == 33 and max_control == 24 and max_control < 26
    assert 4 + 1 + 1 + 0 + 1 == 7 and 3 + 1 + 1 + 0 + 1 == 6

    def n(days, credit=(), filter_pd=False):
        return sum(
            (t >= days or c in credit) and (b != "PD" or not filter_pd)
            for i, k, b, c, t, _, _ in data
        )

    for opts, expected in [
        ({}, (24, 18)),
        ({"credit": (0,)}, (26, 21)),
        ({"credit": (0, 4)}, (28, 24)),
        ({"filter_pd": True}, (21, 18)),
    ]:
        assert tuple(n(t, **opts) for t in (90, 180)) == expected
    assert (n(84), n(168)) == (26, 19)
    assert (n(91), n(181)) == (23, 18)
    assert [v for v in range(1, 201) if n(v) == 26] == list(range(79, 89))
    assert [v for v in range(1, 201) if n(v) == 18] == list(range(172, 189))
    cal = tuple(sum(r[4] >= r[j] for r in data) for j in (5, 6))
    assert cal == (23, 18)
    assert Counter(r[2] for r in data if r[4] >= 180) == {"PR": 3, "SD": 15}
    events = [i for i, k, b, c, t, _, _ in data if c in (1, 2, 3, 6) and t <= 180]
    assert events == [3, 4, 5, 9, 22, 26, 28, 31, 32]

    # Every event/censor order with 33 entering, 19 remaining and 7 cumulative events.
    def paths(n, r, e):
        for p in itertools.combinations(range(n, r, -1), e):
            s = F(1)
            for j in p:
                s *= F(j - 1, j)
            yield s

    a = list(paths(33, 19, 7))
    assert len(a) == 3432 and min(a) == F(19, 26) and max(a) == F(26, 33)
    assert F(24, 33) < F(729, 1000) < min(a)
    print(
        "Three and six calendar months",
        cal,
        "KM conditional range",
        float(min(a)),
        float(max(a)),
    )
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]), data)
    print("Checked 33 rows, all 3 EMC-labelled observations and landmark scenarios.")


if __name__ == "__main__":
    main()
