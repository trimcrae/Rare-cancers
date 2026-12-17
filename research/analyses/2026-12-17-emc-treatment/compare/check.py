from itertools import product
from statistics import NormalDist

profiles = {
    "age": [(61, 38), (59, 35)],
    "sex": [(50, 26), (70, 35)],
    "BMI": [(64, 30), (56, 32)],
    "diabetes": [(105, 28), (15, 57)],
    "smoking": [(79, 31), (41, 32)],
    "ECOG": [(113, 31), (7, 31)],
    "location": [(20, 5), (78, 35), (22, 41)],
    "excision": [(69, 31), (51, 32)],
    "size": [(80, 28), (40, 38)],
    "presentation": [(108, 32), (12, 25)],
    "RT": [(57, 30), (55, 31), (5, 20), (3, 67)],
    "interval": [(113, 32), (7, 14)],
    "margin": [(12, 43), (108, 30)],
    "plastics": [(95, 32), (25, 29)],
    "chemo": [(81, 30), (39, 34)],
}


def possibilities(groups):
    opts = [
        [
            (d, c)
            for c in range(4)
            for d in range(n - c + 1)
            if 200 * d >= (2 * p - 1) * (n - c) and 200 * d <= (2 * p + 1) * n
        ]
        for n, p in groups
    ]
    return {tuple(d for d, c in r) for r in product(*opts) if sum(c for d, c in r) == 3}


import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as E
from math import erfc, exp, log, prod, sqrt
from pathlib import Path

base = Path(__file__).resolve().parent


def rows(k):
    with (base / f"{k}.csv").open() as f:
        return list(csv.DictReader(f))


checks = rows("checks")
assert [i["id"] for i in checks] == [f"compare-{n:02}" for n in range(1, 29)]
for k in ("checks", "coverage", "passages"):
    assert all(None not in i and all(i.values()) for i in rows(k))
assert (
    len(rows("japan")) == 59
    and sum(x["decision"] == "Candidate" for x in rows("japan")) == 28
)
sources = json.loads((base / "sources.json").read_text())["items"]
for k, g in profiles.items():
    assert sum(n for n, p in g) == 120
    opts = possibilities(g)
    compatible = [o for o in opts if sum(o) == 37]
    print(k, "bounds allow total 37 with", compatible)
    if k == "age":
        assert {sum(r) for r in opts} == {43}
    else:
        assert compatible
    if k == "location":
        assert compatible == [(1, 27, 9)] and 28 / 78 > 0.355
assert 157 - sum([6, 18, 5, 4, 2, 1, 1]) == 120 == 117 + 3 == 119 + 1
assert 12 + 16 + 2 + 7 == 1 + 28 + 8 == 37 == 120 - 83
assert 37 / 120 < 0.31 < 37 / 117
assert 59 + 51 == 110 and 120 - 51 == 69 and 51 == 5 + 46 and 69 * 100 == 120 * 57.5
assert 95 + 25 == 120 and round(25 / 1.2) == 21 and round(55 / 1.2) == 46
assert sum([26, 17, 15, 15, 9, 7, 6, 4, 3, 2, 2, 2, 2, 2, 8]) == 120
for r in [[34, 77, 9], [69, 49, 2], [73, 34, 13]]:
    assert sum(r) == 120
for r in [[71, 41, 2, 0, 1], [84, 28, 3], [98, 14, 2, 1], [91, 24]]:
    assert sum(r) == 115
assert round(100 * 8 / 88) == 9 and round(100 * 27 / 117, 1) == 23.1
assert (
    round(1.9 / 0.696, 2) == 2.73
    and round(65.6 - 54, 1) == 11.6
    and round(46.2 - 37.7, 1) == 8.5
)
assert 11 + 4 - 13 == 2 and 10 + 4 - 14 == 0
assert 9 + 6 + 4 == 11 + 5 + 3 == 7 + 5 + 1 + 6 == 3 + 2 + 1 + 1 + 12 == 19
n = 9
p = 8 / n
z = NormalDist().inv_cdf(0.975)
assert [
    round(
        100
        * (p + z * z / (2 * n) + i * z * sqrt((p * (1 - p) + z * z / (4 * n)) / n))
        / (1 + z * z / n)
    )
    for i in (-1, 1)
] == [57, 98]
se = log(0.89 / 0.1) / z
assert round(erfc(abs(log(0.1)) / se / sqrt(2)), 3) == 0.039


def km(r):
    s = prod(1 - 1 / n for n in r)
    d = sqrt(sum(1 / n / (n - 1) for n in r)) / abs(log(s))
    ci = [exp(-exp(log(-log(s)) + i * z * d)) for i in (1, -1)]
    print("KM approximation", s, ci)
    return round(s * 100)


assert [km(r) for r in [[12], [*range(18, 9, -1), 7, 6, 5], [17, 14, 13, 11, 9]]] == [
    92,
    29,
    65,
]
xs = [252, 260, 305, 315, 325, 349, 370, 412, 501, 697]
ys = [114, 148, 182, 215, 249, 283, 317, 350, 392, 433, 491]
risk = [18, 17, 16, 15, 14, 13, 12, 9, 8, 5]
ticks = [
    (234, 114),
    (398, 350),
    (412, 350),
    (557, 433),
    (688, 433),
    (786, 491),
    (894, 491),
    (938, 491),
    (1048, 491),
]
s = 1
for x, y, n in zip(xs, ys[1:], risk, strict=True):
    s *= 1 - 1 / n
    assert abs((722 - y) / 608 - s) < 0.003, (x, y, s)
assert 38 / 604 < 1 / 15 and round((xs[8] - 183) * 48 / 1003) == 15
if len(sys.argv) > 1:
    from PIL import Image

    raw = Path(sys.argv[1])
    for k, v in sources.items():
        if v.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k

    def flat(x):
        return " ".join("".join(x.itertext()).split())

    def xml(k):
        return E.parse(raw / k).getroot()

    text = flat(xml("PMC13158947"))
    assert (
        "7.6 cm" in text
        and "7.3 cm" in text
        and "7.6 cm" in flat(xml("pub").find(".//Abstract"))
    )
    assert "mucinous chondrosarcoma" in flat(xml("7709054"))
    hy = xml("PMC9817485")
    t1, _, t3, _ = hy.findall(".//table-wrap")
    assert "No59 (58)" in flat(t1) and "No25 (31)" in flat(t1)
    data = [[flat(c) for c in r] for r in t3.findall(".//tr")]
    assert [
        (int(a), int(b)) for _, a, b, *rest in data if a.isdigit() and b.isdigit()
    ] == [x for g in profiles.values() for x in g]
    assert "39 days" in flat(hy) and "49 and 76" in flat(hy)
    trial = next(
        i["protocolSection"]
        for i in json.loads((raw / "trial").read_text())["studies"]
        if i["protocolSection"]["identificationModule"]["nctId"] == "NCT03819985"
    )
    assert trial["designModule"]["enrollmentInfo"] == {"count": 122, "type": "ACTUAL"}
    for k in ("updates0", "updates1", "hyupdates"):
        assert json.loads((raw / k).read_text())["message"]["total-results"] == 0

    def ink(im, x, y):
        assert im.crop((x - 3, y - 3, x + 4, y + 4)).getextrema()[0] < 130, (x, y)

    for i, (x0, annual, y) in enumerate(
        [(195, 248, 156), (236, 237.5, 531), (195, 165, 335)], 1
    ):
        ink(Image.open(raw / f"arfig{i}").convert("L"), int(x0 + annual * 2), y)
    im = Image.open(raw / "arfig4").convert("L")
    for i, x in enumerate(xs):
        ink(im, x, (ys[i] + ys[i + 1]) // 2)
    for x, y in ticks:
        ink(im, x, y - 8)
print("compare checks passed")
