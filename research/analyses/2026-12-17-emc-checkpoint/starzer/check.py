"""Check Starzer audit from printed margins. Supply a raw directory for direct verification."""

import csv
import functools
import gzip
import hashlib
import io
import json
import operator
import re
import subprocess
import sys
from collections import Counter
from itertools import groupby, product
from math import comb, erfc, sqrt
from pathlib import Path
from statistics import median

here = Path(__file__).resolve().parent


def rows(name):
    with (here / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


def exact(s, n):
    a = Counter(s)
    b = Counter(s[:n])

    def ways(l):
        z = 1
        for v, i in zip(l, a):
            z *= comb(a[i], v)
        return z

    v = ways([b[i] for i in a])
    return sum(
        ways(l)
        for l in product(*(range(u + 1) for u in a.values()))
        if sum(l) == n and ways(l) <= v
    ) / comb(len(s), n)


def km(evt, cens):
    n = len(evt) + len(cens)
    s = 1
    for t in sorted(set(evt)):
        risk = n - sum(r < t for r in evt + cens)
        s *= 1 - evt.count(t) / risk
        yield t, s


def logrank(group1, group2):
    q = 0
    w = 0
    for t in sorted(set(group1[0] + group2[0])):
        a, b = [sum(r >= t for r in e + c) for e, c in [group1, group2]]
        x, y = [e.count(t) for e, c in [group1, group2]]
        m = a + b
        if m <= 1:
            continue
        q += x - (x + y) * a / m
        w += a * b * (x + y) * (m - x - y) / m**2 / (m - 1)
    return erfc(abs(q) / sqrt(2 * w))


q = [
    "01001101101011100110100111111001100",
    "00000000100000000000110000100011110",
    "00001000101010000110110110100011111",
    "00000010100010000000010011100000100",
    "00011010101011100012121121011001111",
]
w = [
    "00000001011111111111111111111111111",
    "01011011011111111101111111101100111",
    "01001121232230013231203013201231233",
    "01002032323220021323111012311313320",
    "01002021132133023232013031213231210",
    "01211032333221120232020010310133200",
    "00101230333010121233132212301123202",
    "00102321222100213132013301233210331",
]
P = (
    [
        0.3,
        0.4,
        0.6,
        0.6,
        0.8,
        1,
        1.2,
        1.3,
        1.6,
        1.8,
        1.8,
        1.9,
        1.9,
        1.9,
        2.5,
        2.5,
        2.6,
        3,
        3.9,
        5.9,
        7.3,
        7.5,
        8.2,
        8.8,
        9.3,
        9.4,
        10.7,
        13.5,
        16.5,
        17.9,
        24.3,
        30.1,
    ],
    [11.2, 19.7, 32.6],
)
O = (
    [
        0.3,
        0.6,
        1.2,
        1.6,
        2.2,
        3.5,
        3.8,
        5.5,
        6.9,
        7.8,
        8,
        11.4,
        11.9,
        13.6,
        15.1,
        16.5,
        17.3,
        19.2,
        34.4,
    ],
    [
        1.2,
        2.2,
        2.5,
        3,
        6.7,
        11.2,
        16.1,
        19.7,
        25.9,
        32.6,
        33.6,
        36.2,
        37.5,
        39.1,
        40.3,
        44.2,
    ],
)
BP = ([1, 1.3, 3, 9.3, 13.5, 16.5, 17.9, 24.3, 30.1], [19.7, 32.6])
BO = ([11.9, 13.6, 17.3, 34.4], [1.2, 16.1, 19.7, 25.9, 32.6, 39.1, 40.3])


def med(t):
    return next(a for a, b in km(*t) if b <= 0.5)


def summary():
    for all_, blue, expected in [
        (P, BP, (3, 16.5, 1.9, 0.001)),
        (O, BO, (16.5, 34.4, 8, 0.029)),
    ]:
        red = [list((Counter(a) - Counter(b)).elements()) for a, b in zip(all_, blue)]
        assert (
            len(functools.reduce(operator.iadd, red, [])) == 24
            and len(functools.reduce(operator.iadd, blue, [])) == 11
        )
        p = logrank(blue, red)
        assert (med(all_), med(blue), med(red), round(p, 3)) == expected
        print("Pooled and cluster medians, log-rank", expected[:3], p)
    assert [round(exact(a, 20), 4) for a in q] == [1, 0.0111, 0.0442, 0.2464, 0.1982]
    assert min(exact(a, 11) for a in w[1:]) > 0.2
    assert w[0][:11].count("0") == w[0].count("0") == 8
    for center, exp, bone in [
        ("1", [20, 5, 12, 1, 5], [3, 2, 1]),
        ("0", [15, 3, 4, 2, 8], [1, 0, 1]),
    ]:
        z = [
            (int(r), int(c), int(t), int(h)) for k, r, c, t, h in zip(*q) if k == center
        ]
        assert [
            len(z),
            sum(t[0] for t in z),
            sum(t[1] for t in z),
            sum(t[3] == 2 for t in z),
            sum(t[3] == 0 for t in z),
        ] == exp
        assert [
            sum(t and (r, c) == pair for r, c, t, h in z)
            for pair in [(1, 1), (0, 1), (0, 0)]
        ] == bone
    for a, b in [
        (
            [9, 3, 5, 1, 3, 4, 1, 1, 3, 3, 3, 3, 3, 1, 1, 4, 1, 2, 1, 1]
            + [0, 7, 1, 4, 4, 4, 2, 4, 4, 4, 0, 1, 2, 5, 3],
            (0, 3, 9),
        ),
        (
            [4, 1, 2, 0, 3, 2, 2, 1, 4, 2, 2, 2, 5, 1, 2, 2, 2, 2, 1, 4]
            + [1, 4, 2, 3, 4, 4, 3, 2, 4, 1, 1, 2, 2, 4, 4],
            (0, 2, 5),
        ),
    ]:
        assert len(a) == 35 and (min(a), median(a), max(a)) == b


def geo(raw, D):
    import numpy as np

    d = {v[0]: v[7] for v in D}
    vals = []
    total = 0
    with gzip.open(raw / "matrix.gz", "rb") as fp:
        for s in fp:
            if s.startswith(b"!Sample_characteristics_ch1"):
                grp = np.array(
                    [v == b'"phenotype: Responder"' for v in s.strip().split(b"\t")[1:]]
                )
                assert len(grp) == 35 and grp.sum() == 8
            if s.startswith(b'"ID_REF"'):
                break
        for s in fp:
            if s.startswith(b"!"):
                break
            total += 1
            k = s[1:11].decode()
            if k in d:
                vals.append([d.pop(k), *map(float, s.rstrip().split(b"\t")[1:])])
    assert not d
    assert total == 704003
    y = np.array(vals)
    v = y[:, 0]
    m = y[:, 1:]
    b = m[:, grp].mean(1) - m[:, ~grp].mean(1)
    assert (v * b > 0).sum() == 2453 and round(np.corrcoef(v, b)[0, 1], 4) == 0.9537
    assert (abs(v - b) < 1e-5).sum() == 0 and (abs(b) > 0.1).sum() == 1291
    assert (raw / "files").read_text().count(".idat.gz") == 70
    print(
        "GEO rows, matching signs, |difference| > 0.1", total, len(v), sum(abs(b) > 0.1)
    )


def direct(raw):
    from itertools import islice

    import numpy as np
    from scipy.special import stdtr

    stats = []
    with gzip.open(raw / "matrix.gz", "rb") as fp:
        for s in fp:
            if s.startswith(b"!Sample_characteristics_ch1"):
                grp = np.array(
                    [v == b'"phenotype: Responder"' for v in s.strip().split(b"\t")[1:]]
                )
            if s.startswith(b'"ID_REF"'):
                break
        while lines := list(islice(fp, 5000)):
            data = b"".join(
                v.split(b"\t", 1)[1] for v in lines if not v.startswith(b"!")
            )
            if not data:
                break
            m = np.fromstring(data, dtype=float, sep=" ").reshape(-1, len(grp))
            a, b = m[:, grp], m[:, ~grp]
            x, y = a.shape[1], b.shape[1]
            u, v = a.var(1, ddof=1), b.var(1, ddof=1)
            stats.append(np.stack([np.abs(a.mean(1) - b.mean(1)), u, v]))
    diff, u, v = np.concatenate(stats, axis=1)
    assert len(diff) == 704003 and (diff > 0.1).sum() == 19104
    pool = ((x - 1) * u + (y - 1) * v) / (x + y - 2) * (1 / x + 1 / y)
    welch = u / x + v / y
    df = welch**2 / ((u / x) ** 2 / (x - 1) + (v / y) ** 2 / (y - 1))
    for name, var, d, n in [("pooled", pool, x + y - 2, 1), ("Welch", welch, df, 0)]:
        p = 2 * stdtr(d, -diff / np.sqrt(var))
        rank = p.argsort()
        q = np.minimum.accumulate((p[rank] * len(p) / np.arange(1, len(p) + 1))[::-1])[
            ::-1
        ]
        assert (
            np.isfinite(q).all()
            and (q < 0.1).sum() == n
            and not ((diff[rank] > 0.1) & (q < 0.1)).any()
        )
        print(name, "minimum adjusted p", q.min())


def source(raw):
    import fitz
    import numpy as np
    import openpyxl
    from lxml import etree as E
    from PIL import Image

    for k, a in src["items"].items():
        if "sha256" in a:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == a["sha256"], k
    a = subprocess.check_output(
        ["pdftotext", "-layout", str(raw / "jitc-2020-001458supp001.pdf"), "-"]
    ).decode()
    lines = [t.split() for t in a.splitlines() if t.strip()]
    person = [
        (int(t[2]), t[1])
        for t in lines
        if len(t) > 2 and t[0].isdigit() and t[1] in ["m", "f"]
    ]
    age = [x for x, y in person]
    assert (
        len(age),
        min(age),
        median(age),
        max(age),
        sum(y == "f" for x, y in person),
    ) == (35, 23, 50, 81, 18)
    pat = [
        (float(t[-2]), t[-1], t[-3]) for t in lines if t[-1] in ("PD", "SD", "PR", "CR")
    ]
    assert sorted(t[0] for t in pat) == sorted(functools.reduce(operator.iadd, P, []))
    assert [Counter(t[1] for t in z) for z in [pat[:20], pat[20:]]] == [
        Counter(PD=8, SD=7, PR=2, CR=3),
        Counter(PD=11, SD=1, PR=3),
    ]
    assert sum(d == "Pembrolizumab" for t, r, d in pat) == 30
    assert [r for t, r, d in pat if t == 3] == [
        "PD"
    ] and "25.8 Pembrolizumab 3 PD" in " ".join(a.split())
    assert Counter(
        r for t, r, d in pat if t in functools.reduce(operator.iadd, BP, [])
    ) == Counter(PD=3, CR=3, PR=5)
    assert len(re.findall("osteosarcoma", a, re.IGNORECASE)) == 4
    doc = fitz.open(raw / "paper")
    d = doc[3].get_drawings()
    assert Counter(tuple(round(x, 1) for x in c["fill"]) for c in d[26:46]) == {
        tuple(round(x, 1) for x in d[i]["fill"]): n
        for i, n in enumerate((3, 2, 7, 8), 19)
    }
    assert (
        abs(d[9]["rect"].height / 105 - 27 / 35) < 0.005
        and abs(d[6]["rect"].height / 105 - 19 / 35) < 0.005
    )
    for i, t, u, events in [(66, 2.582, 94.46, P), (87, 2.098, 95.2, O)]:
        A = d[i]["items"]
        B = d[i + 1]["items"]
        x, y = A[0][1]
        points = [
            (round((v[1].x - x) / t, 1), 1 - (v[2].y - y) / u)
            for v in A
            if abs(v[1].x - v[2].x) < 0.01
        ]
        assert sorted(round((v[1].x - x) / t, 1) for v in B[::2]) == events[1]
        for (a, b), (g, h) in zip(points, km(*events), strict=True):
            assert a == g and abs(b - h) < 0.0003
    for page, xs, ys, sz, rows_ in [
        (5, (95.5, 662), (316, 330, 344, 358, 372), (698, 894), q),
        (6, (39, 602), (55, 67, 80, 92, 105, 117, 130, 142), (698, 773), w),
    ]:
        s = np.array(
            Image.open(
                io.BytesIO(doc.extract_image(doc[page].get_images()[0][0])["image"])
            )
        )
        for y, expected in zip(ys, rows_):
            cl = [
                tuple(s[round(y * s.shape[0] / sz[1]), round(x * s.shape[1] / sz[0])])
                for x in np.linspace(*xs, 35)
            ]
            assert (
                "".join(str(list(dict.fromkeys(cl)).index(c)) for c in cl) == expected
            )
    r, g, b = s.astype(float).transpose(2, 0, 1)
    blu = (b - r > 80) & (g - r > 35)
    for left, right, origin, unit, expected in [
        (219, 920, 219.5, 22.43, BP),
        (1453, 2130, 1461, 17.952, BO),
    ]:
        cols = blu[1900:2500, left:right].sum(0)
        groups = [
            list(v)
            for ok, v in groupby(range(len(cols)), key=lambda i: cols[i] >= 17)
            if ok
        ]
        assert [
            round((left + (z[0] + z[-1]) / 2 - origin) / unit, 1) for z in groups
        ] == expected[0]
    D, K, G = [
        list(s.values)[3:]
        for s in openpyxl.load_workbook(
            raw / "jitc-2020-001458supp002.xlsx", read_only=True
        )
    ]
    assert len(D) == len({t[0] for t in D}) == 2453 and all(
        abs(t[7]) > 0.1 and 0 < t[8] < 0.1 for t in D
    )
    assert (
        len({t[4] for t in D} - {"NA"}) == 1360 and sum(t[4] == "NA" for t in D) == 629
    )
    for sign, island, gene in [
        (-1, [147, 294, 140, 1462], [232, 484, 9, 1019, 222, 49, 28]),
        (1, [30, 69, 39, 272], [51, 145, 0, 154, 44, 7, 9]),
    ]:
        rows_ = [t for t in D if sign * t[7] > 0]
        assert Counter(t[6] for t in rows_) == dict(
            zip(("island", "shore", "shelf", "opensea"), island)
        )
        assert Counter(
            "TSS" if t[5].startswith("TSS") else t[5] for t in rows_
        ) == Counter(
            dict(
                zip(
                    ("TSS", "IGR", "ExonBnd", "Body", "5'UTR", "3'UTR", "1stExon"), gene
                )
            )
        )
    assert len(K) == 21 and len(G) == 78 and K[1][0] == "hsa04520"
    assert all(
        0 < t[-1] < 0.05 and abs(t[3] * t[4] - round(t[3] * t[4])) < 0.01 for t in K + G
    )
    matched = [
        v == "Responder"
        for v in re.findall("phenotype: (.*)", (raw / "meta").read_text())
    ]
    bytable = [r in ("CR", "PR") for t, r, d in pat]
    assert [
        sum(a != b for a, b in zip(matched, order, strict=True))
        for order in [bytable, bytable[20:] + bytable[:20]]
    ] == [12, 8]
    assert [
        int(n)
        for n in re.findall(r"!Sample_title = P(\d+)", (raw / "meta").read_text())
    ] == list(range(1, 36))
    geo(raw, D)
    direct(raw)
    assert json.loads((raw / "starcross").read_text())["message"]["total-results"] == 0
    assert len(E.parse(raw / "PMC7993298").findall(".//ref")) == 49
    for v in rows("passages"):
        if v["file"] == "pubciting":
            continue
        z = E.parse(raw / v["file"])
        ref = z.find(f".//ref[@id='{v['reference']}']")
        assert re.search(
            "001458|33762319|Tumor DNA methylation profiles correlate",
            "".join(ref.itertext()),
            re.IGNORECASE,
        )
        for loc in v["locator"].split(" range")[0].split():
            node = z.findall(".//body//p" if loc.startswith("p") else ".//table-wrap")[
                int(re.search(r"\d+", loc).group()) - 1
            ]
            if "range" in v["locator"]:
                assert v["locator"].split()[-1] in "".join(node.itertext())
            else:
                assert any(
                    v["reference"] in x.get("rid", "").split()
                    for x in node.iter("xref")
                )


src = json.loads((here / "sources.json").read_text())
summary()
if len(sys.argv) > 1:
    source(Path(sys.argv[1]))
assert len(rows("passages")) == 38
print(
    "Verified",
    len(rows("checks")),
    "checks and",
    len(rows("coverage")),
    "coverage rows",
)

assert [r["id"] for r in rows("checks")] == [f"starzer-{i:02d}" for i in range(1, 36)]
assert all(
    r["report"] == "10.1136/jitc-2020-001458"
    and r["root"].startswith("starzer-")
    and all(r.values())
    for r in rows("checks")
)
assert {r["area"] for r in rows("coverage")} == {
    "figures",
    "text",
    "tables",
    "supplements",
    "linked sources",
    "results",
}
assert all(r["record"] == "PMID:33762319" and all(r.values()) for r in rows("coverage"))
assert set(src["identifiers"]) == {"33762319"} | {
    r["record"].split(":")[1] for r in rows("passages")
}
