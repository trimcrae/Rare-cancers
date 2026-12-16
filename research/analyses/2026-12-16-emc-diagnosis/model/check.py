"""A conditional reading of Xie Figures 2 and 4. The order is an example."""

import csv
import hashlib
import io
import json
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from itertools import combinations, permutations, product
from math import comb, prod
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.optimize import root
from scipy.stats import chi2, chi2_contingency, norm

HERE = Path(__file__).resolve().parent
# Risk immediately before each event. The two events at about 21.4 months
# are resolved by day order here, then tested as tied or reversed.
risk = [31, 29, 28, 26, 25, 24, 21, 18, 17, 16, 15, 14, 11, 8, 7, 6, 5, 4, 3, 1]
days = np.array(
    [
        31,
        61,
        71,
        73,
        75,
        88,
        89,
        90,
        106,
        118,
        122,
        153,
        161,
        171,
        188,
        194,
        210,
        274,
        294,
        327,
        336,
        339,
        373,
        383,
        389,
        443,
        545,
        595,
        636,
        642,
        643,
        843,
        1176,
    ]
)
ys = [
    209.5,
    304,
    400,
    496,
    594.5,
    694.5,
    794.5,
    903.5,
    1025.5,
    1147.5,
    1268.5,
    1390.5,
    1512.5,
    1655.5,
    1834.5,
    2014.5,
    2195.5,
    2375,
    2734,
    3092,
]
flags = np.isin(range(33, 0, -1), risk)
printed = [3, 1, 1, 0, 1]
sizes = [20, 4, 5, 1, 3]


def read(f):
    with (HERE / f).open() as stream:
        return list(csv.DictReader(stream))


def exact(r):
    # Conditional on the five histology margins and total responses.
    k = sum(r)

    def weight(counts):
        return prod(comb(n, y) for n, y in zip(sizes, counts, strict=True))

    tables = {
        a: weight(a)
        for a in product(*(range(min(n, k) + 1) for n in sizes))
        if sum(a) == k
    }
    assert sum(tables.values()) == comb(sum(sizes), k)
    assert len(tables) == {6: 120, 8: 186}[k]
    return sum(w for w in tables.values() if w <= weight(r)) / sum(tables.values())


def response(rows):
    appendix = [
        sum(x["subtype"] == str(g) and x["best"] == "PR" for x in rows)
        for g in range(5)
    ]
    assert appendix == [4, 1, 1, 0, 2]
    assert [sum(x["subtype"] == str(g) for x in rows) for g in range(5)] == sizes
    assert [round(exact(r), 6) for r in [printed, appendix]] == [0.776903, 0.516343]
    assert (
        round(float(chi2_contingency([printed, np.array(sizes) - printed]).pvalue), 6)
        == 0.916184
    )
    choices = [
        exact(r) for r in product(*(range(i + 1) for i in appendix)) if sum(r) == 6
    ]
    assert (
        len(choices) == 8 and round(min(choices), 6) == 0.146416 and max(choices) == 1
    )
    print(
        "Response by diagnosis, exact",
        exact(printed),
        exact(appendix),
        "six of eight range",
        min(choices),
        max(choices),
    )
    assert round(100 / 3, 1) == 33.3


def envelope():
    # Exhaust all orders of seven events and seven censors to month six.
    # At event risk n, at least n - 13 must still be conventional. The
    # steepest possible conventional curve gives this group every departure.
    candidates = []
    matching = []
    z95 = norm.ppf(0.975)
    for seq in combinations(range(33, 19, -1), 7):
        height = np.cumprod(1 - 1 / np.array(seq))
        err = max(abs(3092 - 2882.5 * height - ys[1:8]))
        bound = prod(1 - 1 / (n - 13) for n in seq)
        candidates.append((err, bound))
        v = sum(1 / (n * (n - 1)) for n in seq)
        scale = z95 * np.sqrt(v) / np.log(height[-1])
        ci = 100 * height[-1] ** np.exp([-scale, scale])
        if np.array_equal(np.round(ci, 2), [55.90, 87.75]):
            matching.append(list(seq))
    assert matching == [risk[:7]]
    assert prod(1 - 1 / n for n in range(13, 7, -1)) > 0.5055
    assert len(candidates) == 3432
    for tol, total, minimum in [
        (2, 2, 0.556223),
        (7, 82, 0.542634),
        (20, 1329, 0.517628),
    ]:
        valid = [z for err, z in candidates if err <= tol]
        assert len(valid) == total and round(min(valid), 6) == minimum
        print(
            "Pixel tolerance",
            tol,
            "compatible early paths",
            len(valid),
            "minimum",
            min(valid),
        )
    assert (
        max(
            abs(
                np.delete(3092 - 2882.5 * np.cumprod(1 - 1 / np.array(risk)), 17)
                - ys[1:]
            )
        )
        < 2
    )


def cox(x, event, tied=False):
    """Profile a Cox model. Optional exact conditional tie at third-to-last exit."""
    x = np.asarray(x, dtype=float)
    if x.ndim == 1:
        x = x[:, None]
    terms = []
    i = 0
    while i < len(x):
        if event[i]:
            if tied and i == len(x) - 3:
                assert event[i + 1]
                pairs = np.array(
                    [x[j] + x[k] for j, k in combinations(range(i, len(x)), 2)]
                )
                terms.append((x[i] + x[i + 1], pairs))
                i += 1
            else:
                terms.append((x[i], x[i:]))
        i += 1

    def evaluate(b):
        loglik = 0
        score = np.zeros_like(b)
        info = np.zeros((len(b), len(b)))
        for observed, riskset in terms:
            w = np.exp(riskset @ b)
            p = w / w.sum()
            mu = riskset.T @ p
            loglik += observed @ b - np.log(w.sum())
            score += observed - mu
            info += (riskset.T * p) @ riskset - np.outer(mu, mu)
        return loglik, score, info

    coef = root(lambda b: evaluate(b)[1], np.zeros(x.shape[1])).x
    loglik, score, info = evaluate(coef)
    assert max(abs(score)) < 1e-6
    se = np.sqrt(np.diag(np.linalg.inv(info)))
    z = norm.ppf(0.975)
    values = np.column_stack(
        [
            np.exp(coef),
            np.exp(coef - z * se),
            np.exp(coef + z * se),
            2 * norm.sf(abs(coef / se)),
        ]
    )
    return values, loglik, evaluate


def fit(x):
    return cox(x, flags)[0]


def subtype(groups):
    # The single clear-cell case leaves at the final event. Its hazard ratio
    # tends to zero. Drop its constant final term and take the limit for the rest.
    assert groups[-1] == 3 and np.count_nonzero(groups == 3) == 1
    e = flags[:-1]
    x = groups[:-1, None] == [1, 2, 4]
    vals, ll, calc = cox(x, e)
    np.testing.assert_array_equal(
        np.round(vals, 2),
        [[0.52, 0.14, 1.91, 0.33], [1.14, 0.24, 5.32, 0.87], [0.31, 0.07, 1.44, 0.14]],
    )
    print("Diagnosis contrasts against conventional disease", vals)
    null, ll0, _ = cox(x[:, :2], e)
    _, score, hess = calc(np.r_[np.log(null[:, 0]), 0.0])
    assert round(chi2.sf(2 * (ll - ll0), 1), 5) == 0.09377
    assert round(chi2.sf(score @ np.linalg.solve(hess, score), 1), 5) == 0.11708
    tied, ll, _ = cox(x, e, True)
    _, ll0, _ = cox(x[:, :2], e, True)
    lr = chi2.sf(2 * (ll - ll0), 1)
    assert round(tied[-1, 0], 2) == 0.28 and round(lr, 5) == 0.08413
    rev = x.copy()
    rev[-3:-1] = x[-3:-1][::-1]
    assert round(cox(rev, e)[0][-1, 3], 4) == 0.0975
    assert round(fit(groups > 0)[0, 3], 5) == 0.08128
    print("Exact tie sensitivity", tied[-1], "LR", lr, "pooled rare", fit(groups > 0))
    # The published two-group conventional median is a separate control.
    track = groups == 0
    km = np.cumprod(1 - flags[track] / np.arange(20, 0, -1))
    assert days[track][np.where(km <= 0.5)[0][0]] == 210
    assert round(km[days[track] <= 180][-1], 6) == 0.641981


def corroborate(rows):
    # Assume the nonconventional intervals align with the steps and censor
    # marks in day order. Temporarily leave four ambiguous common-type slots open.
    order = np.array(
        [
            0,
            19,
            3,
            30,
            32,
            9,
            12,
            26,
            4,
            28,
            0,
            18,
            22,
            21,
            7,
            0,
            23,
            24,
            16,
            33,
            1,
            20,
            15,
            25,
            17,
            0,
            8,
            29,
            6,
            2,
            11,
            14,
            10,
        ]
    )
    free = order == 0
    assert list(days[free]) == [31, 122, 194, 443]
    t = np.array([int(r["interval_day"]) for r in rows])
    assert np.array_equal(t[order[~free] - 1], days[~free])
    unmatched = sorted(set(range(1, 34)) - set(order))
    assert unmatched == [5, 13, 27, 31]
    g = np.array([int(r["subtype"]) for r in rows])
    assert (g[np.array(unmatched) - 1] == 0).all()
    order[free] = unmatched
    subtype(g[order - 1])
    fields = ["male", "ecog", "location", "site", "therapy"]
    coded = np.array([[int(r[k]) for k in fields] for r in rows])
    coded[:, 3] = np.minimum(coded[:, 3], 4)
    target = np.array(
        [
            [0.84, 0.23, 3.06, 0.79],
            [1.44, 0.50, 4.16, 0.5],
            [1.92, 0.4, 9.21, 0.42],
            [1.08, 0.35, 3.38, 0.89],
            [1.31, 0.44, 3.87, 0.63],
            [3.45, 0.37, 31.82, 0.27],
            [1.54, 0.36, 6.53, 0.56],
            [1.62, 0.63, 4.12, 0.31],
            [1.44, 0.17, 11.88, 0.74],
        ]
    )
    supported = []
    for perm in permutations(unmatched):
        order[free] = perm
        m = coded[order - 1]
        inputs = [
            m[:, 0],
            m[:, 1],
            m[:, 2, None] == [1, 2],
            m[:, 3, None] == [2, 3, 4],
            m[:, 4, None] == [1, 2],
        ]
        if np.array_equal(
            np.round(np.concatenate([fit(x) for x in inputs]), 2), target
        ):
            supported.append(order.copy())
    assert len(supported) == 1
    seq = supported[0] - 1
    assert sorted((days - t[seq])[free]) == [-365, -1, 163, 365]
    lag = np.array([int(r["lag_day"]) for r in rows])[seq]
    assert sum(lag > 720) == 11 and (lag > 720).tolist() == (lag > 730).tolist()
    test = fit(lag > 720)[0]
    np.testing.assert_array_equal(np.round(test, 2), [1.35, 0.54, 3.37, 0.52])
    print("One of 24 residual permutations also supports the lag comparison", test)
    assert sum(lag < 0) == 1
    alt = np.where(lag < 0, lag + 730, lag)
    assert np.array_equal(alt > 720, lag > 720) and sum(alt > 360) == 17
    assert round(fit(alt > 360)[0, 0], 2) == 0.93


def archive(p, rows):
    import fitz
    from PIL import Image

    manifest = json.loads((HERE / "sources.json").read_text())
    for k, r in manifest["files"].items():
        data = (p / k).read_bytes()
        assert (
            len(data) == r["bytes"] and hashlib.sha256(data).hexdigest() == r["sha256"]
        )
    with ZipFile(p / "oldest") as z:
        table = [
            ["".join(c.itertext()).strip() for c in row.findall("{*}tc")]
            for row in ET.fromstring(z.read("word/document.xml")).findall(".//{*}tr")
        ][1:]

    def diff(x, y):
        return str(
            (datetime.strptime(y, "%Y/%m/%d") - datetime.strptime(x, "%Y/%m/%d")).days
        )

    for r, t in zip(rows, table, strict=True):
        assert list(r.values()) == [
            t[0],
            t[1],
            *t[3:8],
            *t[10:12],
            diff(t[9], t[12] or "2020/2/2"),
            diff(t[8], t[9]),
        ]

    def text(k):
        return " ".join("".join(ET.parse(p / k).getroot().itertext()).split())

    primary = text("PMC7237692")
    for token in [
        "ORR was significantly different",
        "3/20",
        "1/4",
        "1/5",
        "0/1",
        "33.4% for myxoid CS (1/3)",
        "P=0.08 and P=0.04",
        "P=0.14 and P=0.00",
        "6-month PFS rate of 50.5%",
        "clear-cell sarcoma (P=0.04)",
        "P-value <0.05",
    ]:
        assert token in primary, token
    assert "clear-cell chondrosarcoma (P = 0.04)" in text("itpm")
    assert "one partial response and two stable diseases of three EMC patients" in text(
        "PMC7563993"
    )
    assert "objective response in six patients (18.2%)" in text("PMC9697271")
    assert "Among the four MCS cases, ORR was 25% (1/4)" in text("PMC12650801")
    assert json.loads((p / "updates").read_bytes())["message"]["total-results"] == 0
    assert (
        json.loads((p / "clinical").read_bytes())["protocolSection"][
            "identificationModule"
        ]["nctId"]
        == "NCT04260113"
    )
    with fitz.open(stream=(p / "xiepdf").read_bytes(), filetype="pdf") as pdf:
        for page, term in [
            (2, "33.4%"),
            (2, "different according"),
            (5, "P=0.08"),
            (5, "50.5%"),
            (5, "0.14"),
            (5, "6-month PFS"),
        ]:
            assert pdf[page].search_for(term)

        ref = next(r[0] for r in pdf[4].get_images() if r[2:4] == (4499, 3771))
        rgb = np.array(Image.open(io.BytesIO(pdf.extract_image(ref)["image"]))).astype(
            np.int16
        )
    blue = (rgb[:, :, 2] - rgb[:, :, 0]) > 55

    def at(day):
        return round(436.5 + day * 3992.5 / 1260)

    for day, y, z in zip(np.delete(days[flags], 17), ys[:-1], ys[1:], strict=True):
        x = at(day)
        mid = int((y + z) / 2)
        assert blue[mid - 2 : mid + 3, x - 3 : x + 4].mean() > 0.64, (day, x, mid)
    for day, j in zip(
        days[~flags], [0, 0, 1, 3, 6, 6, 7, 7, 12, 12, 13, 13, 18], strict=True
    ):
        x = at(day)
        mid = round(ys[j])
        assert blue[[mid - 24, mid + 24], x - 3 : x + 4].mean() > 0.54, (day, x, mid)
    for label in range(0, 43, 3):
        assert blue[3168, at(label * 30) - 3 : at(label * 30) + 4].any()
    print("Verified sources, classifications, dates, scales and graph marks")


if __name__ == "__main__":
    assert __debug__
    tab = read("appendix.csv")
    assert [int(r["row"]) for r in tab] == list(range(1, 34))
    claims = read("checks.csv")
    assert [c["id"] for c in claims] == [f"model-{n:02d}" for n in range(1, 19)]
    assert all(c["report"] == "10.2147/CMAR.S253201" for c in claims)
    response(tab)
    envelope()
    corroborate(tab)
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]), tab)
