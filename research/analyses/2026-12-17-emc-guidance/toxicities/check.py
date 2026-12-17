import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.optimize import minimize
from scipy.special import expit, logsumexp


def fit(rows, dcr=False, remove=(), replace=None):
    x = np.array([tuple(t) for t in rows if t[0] not in remove])
    n = x[:, 1]
    a = x[:, 3 if dcr else 2]
    if dcr and replace:
        a[x[:, 0] == 48] = replace
    z, w = hermgauss(48)

    def obj(par):
        mu, tau = par
        eta = mu + (2 * tau) ** 0.5 * z
        return -logsumexp(
            np.log(w) + a[:, None] * eta - n[:, None] * np.logaddexp(0, eta), axis=1
        ).sum()

    est = minimize(
        obj,
        (1.3 if dcr else -1.1, 0.31),
        bounds=[(-4, 4), (0.005, 3)],
        method="L-BFGS-B",
        options={"ftol": 1e-14},
    )
    mu, t = est.x
    h = 0.0002
    eye = np.eye(2) * h
    H = np.array(
        [
            [
                (
                    obj(est.x + d + e)
                    - obj(est.x + d - e)
                    - obj(est.x - d + e)
                    + obj(est.x - d - e)
                )
                / (4 * h * h)
                for d in eye
            ]
            for e in eye
        ]
    )
    se = np.linalg.inv(H)[0, 0] ** 0.5
    return np.round(
        [*(100 * expit(mu + j * se) for j in (0, -1.959964, 1.959964)), t], 4
    ).tolist()


import csv
import hashlib
import json
import statistics as st
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile

base = Path(__file__).resolve().parent


def rows(key):
    with (base / (key + ".csv")).open() as f:
        return list(csv.DictReader(f))


checks = rows("checks")
coverage = rows("coverage")
sources = json.loads((base / "sources.json").read_text())
items = sources["items"]
keys = ["36430263", "33816318", "38541003", "29141017"]
assert [i["id"] for i in checks] == [f"toxicities-{j:02}" for j in range(1, 60)]
assert {i["report"] for i in checks} == {"pmid:" + k for k in keys}
assert len(rows("exclusions")) == 2
assert [sum(i["report"] == "PMID:" + k for i in rows("refs")) for k in keys] == [
    133,
    72,
    71,
    35,
]
assert [sum(i["report"] == "PMID:" + k for i in rows("passages")) for k in keys] == [
    25,
    8,
    3,
    0,
]
for k in keys:
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + k} == {
        "text",
        "tables",
        "results",
        "figures",
        "supplements",
        "linked sources",
    }
assert all(
    r["outcome"] in ("Checked", "Unresolved", "Not applicable") for r in coverage
)
assert [i for i in range(34) if 32.5 <= 100 * i / 33 < 33.5] == [11]
assert [n for n in range(12, 41) if 32.5 <= 1200 / n < 33.5] == [36]
assert round(500 / 23, 1) == 21.7 and round(500 / 36, 1) == 13.9
assert 33 + 32 + 25 + 12 + 7 == 109 and 27 + 8 + 9 + 4 == 48
assert 3592 + 338 + 22 - 2897 - 960 - (5 + 21 + 17 + 13 + 10 + 8) == 21
assert round(4 / 22 * 100, 2) == 18.18 and round(20 / 22 * 100, 1) == 90.9
forest = rows("forest")
assert sum(int(r["sample"]) for r in forest) == 827
score = [int(r["score"]) for r in forest]
assert [round(st.mean(score), 2), round(st.stdev(score), 2)] == [10.48, 1.75]
assert [
    sum(int(v["sex"].split("/")[i]) for v in forest if "/" in v["sex"]) for i in [0, 1]
] == [259, 381]
assert (
    len([x for x in combinations(forest, 2) if sum(int(i["sample"]) for i in x) == 71])
    > 1
)
pairs = [
    [int(z[i]) for i in ("ref", "total", "response", "control")]
    for z in forest
    if z["total"]
]
assert len(pairs) == 19 and [sum(v[j] for v in pairs) for j in [1, 2, 3]] == [
    739,
    184,
    576,
]
for d, exp, mins in [
    (False, [23.85, 18.47, 30.21, 0.3431], [22.56, 25.12]),
    (True, [79.16, 73.78, 83.68, 0.2538], [78.08, 80.25]),
]:
    v = fit(pairs, d)
    assert np.allclose(v, exp, atol=0.005)
    loo = [fit(pairs, d, [row[0]])[0] for row in pairs]
    assert np.allclose([min(loo), max(loo)], mins, atol=0.005)
    print("DCR" if d else "ORR", v, "single deletions", min(loo), max(loo))
for sel, exp in [([45], [23.69, 78.65]), ([32, 45], [24.53, 78.49])]:
    assert np.allclose([fit(pairs, d, sel)[0] for d in [False, True]], exp, atol=0.005)
assert abs(fit(pairs, True, replace=26)[0] - 78.59) < 0.005
assert (
    207 + 128 + 105 - 101 - 279 == 60 and 279 - 94 - 2 - 120 - 16 - 5 - 2 == 13 + 7 + 20
)
assert Counter(r["phase"] for r in rows("trials")) == {"II": 9, "I": 7, "I–II": 4}
assert len({r["record"] for r in rows("trials")}) == 20


# Illustration only. Assign treatment duration to event or last-contact time.
def first_half(times, ongoing):
    risk = len(times)
    s = 1
    for t in sorted(set(times)):
        d = sum(v == t and i not in ongoing for i, v in enumerate(times))
        s *= 1 - d / risk
        if s <= 0.5:
            return t
        risk -= times.count(t)


mono = [8, 19, 4, 15, 7, 2, 2, 8]
combo = [15, 2, 7, 9, 1, 0, 2, 5]
benefit = [15, 7, 9, 5]
assert [st.median(z) for z in (mono, combo, benefit)] == [7.5, 3.5, 8]
assert first_half(combo, {0, 3, 7}) == 2 and first_half(benefit, {0, 2, 3}) is None
assert all(st.median(z) != 8 for z in combinations(combo, 5))
if len(sys.argv) > 1:
    from lxml import etree as et

    cache = Path(sys.argv[1])

    def xml(k):
        return et.parse(str(cache / k))

    def txt(e):
        return " ".join("".join(e.itertext()).split())

    def tables(k):
        return [
            [[txt(z) for z in t] for t in v.iter("tr")]
            for v in xml(k).iter("table-wrap")
        ]

    def js(k):
        return json.loads((cache / k).read_bytes())

    for k, v in items.items():
        if "sha256" in v:
            assert (
                hashlib.sha256((cache / k).read_bytes()).hexdigest() == v["sha256"]
            ), k
    for k, n in [
        ("up1", 1),
        ("up3", 0),
        ("upm", 0),
        ("upg", 0),
        ("upb", 0),
        ("not2", 0),
    ]:
        assert js(k)["message"]["total-results"] == n
    assert "names and first names were inverted" in txt(
        et.HTML((cache / "nhtml").read_bytes())
    )
    assert "16 conventional and 8 dedifferentiated" in txt(xml("PMC6961717").getroot())
    with ZipFile(cache / "mmc1.pptx") as z:
        assert "Dedifferentiated CHS" in txt(
            et.fromstring(z.read("ppt/slides/slide2.xml"))
        )
    for k in ("PMC9697271", "PMC8010174", "PMC10971225", "PMC5687737"):
        assert len({x["ref"] for x in rows("refs") if x["source"] == k}) == len(
            list(xml(k).iter("ref"))
        )
    assert "G3-4 adverse events (33%)" in txt(xml("PMC9697271").getroot())
    assert "Chordoma48.3" in txt(xml("PMC8559478").getroot())
    assert "Soft tissue sarcomas42" in txt(xml("PMC6395676").getroot())
    mt = tables("PMC8010174")
    for v, w in zip(forest, mt[0][2:], strict=True):
        assert [v[i] for i in ("study", "sample", "sex", "score")] == [
            w[0],
            w[2],
            w[3],
            w[-1],
        ]

    def within(a, b):
        lo, hi = map(float, b.split("-"))
        return lo <= float(a) <= hi

    tox = [v for v in mt[1][2:] if v[1]]
    assert len(tox) == 38 and all(within(v[1], v[2]) for v in tox)
    assert sum(float(v[-1].lstrip("<")) < 0.05 for v in tox) == 14
    for v in mt[2][3:]:
        if len(v) > 7 and v[2]:
            assert within(v[2], v[3]) and within(v[7], v[8])
    for v in mt[3][3:]:
        if len(v) == 5:
            a, b, c, d = map(float, v[1:])
            assert round(max(abs(a - b), abs(a - c)) * 100 / a, 2) == d
    t = tables("PMC10971225")
    assert (
        sum(q[1] == "1" for q in t[0][2:]) == 2
        and sum("Surgery" in q[4] for q in t[0][2:]) == 6
    )
    assert "19,9/8 mo" in t[0][-1][-2] and "19.9 weeks on regorafenib" in txt(
        xml(next(q["file"] for q in rows("refs") if q["pmid"] == "33895682")).getroot()
    )
    assert "H-EMC-S5" in t[1][-1][-1] and "H-EMC-SS" in txt(
        et.HTML((cache / "hig").read_bytes())
    )
    assert [
        sum(any(i in q[3] for i in needles) for q in t[2][1:])
        for needles in [
            ("IDH1",),
            ("PD-1", "PD-L1"),
            ("CTLA-4",),
            ("HDAC",),
            ("cell therapy", "Cell therapy"),
        ]
    ] == [4, 5, 2, 1, 2]
    assert [
        sum(i in q[4] for q in t[2][1:])
        for i in (
            "INBRX-109",
            "Nivolumab",
            "Ipilimumab",
            "Vismodegib",
            "Autologous dendritic",
        )
    ] == [2, 3, 2, 1, 1]
    for q, r in zip(t[2][1:], rows("trials"), strict=True):
        assert [r["record"], r["year"], r["phase"]] == q[:3]
        phases = js(q[0])["protocolSection"]["designModule"]["phases"]
        assert (
            "+".join(phases)
            == r["registered"]
            == {"I": "PHASE1", "II": "PHASE2", "I–II": "PHASE1+PHASE2"}[q[2]]
        )
    bt = tables("PMC5687737")
    assert list(map(int, [z[3] for z in bt[0][1:]])) == mono
    assert [int(z[3]) for z in bt[2][1:]] == combo
    assert [z[2] for z in bt[2][1:]] == ["PR", "PD", "SD", "SD", "PD", "PD", "PD", "SD"]
    assert [j for j, z in enumerate(bt[2][1:]) if "*" in z[0]] == [0, 3, 7]
    assert all(sum(map(int, r[1:])) <= 8 for r in bt[1][1:])
    assert bt[1][-1][-2:] == ["1", "1"]
    assert "EWSR1-NR4A3" in txt(xml("PMC5687737").getroot())
    print("Source checks passed")
print("Four reports, two exclusions, 59 checks. Human verification pending.")
