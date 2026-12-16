"""Compare prespecified estimators and reconstruct the forest plot by likelihood."""

import csv
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit, logit, logsumexp, ndtri, roots_hermitenorm

here = Path(__file__).resolve().parent
z = ndtri(0.975)


def dl(y, n, odds):
    p = y / n
    var = 1 / y + 1 / (n - y) if odds else p * (1 - p) / n
    x = logit(p) if odds else p
    w = 1 / var
    q = sum(w * (x - np.average(x, weights=w)) ** 2)
    t2 = max(0, (q - len(x) + 1) / (sum(w) - sum(w * w) / sum(w)))
    v = 1 / (var + t2)
    b = np.average(x, weights=v)
    se = 1 / np.sqrt(sum(v))
    return [*(expit(t) if odds else t for t in (b, b - z * se, b + z * se)), t2, q]


def glmm(y, n, k):
    # Adapt the integration nodes to each study's conditional mode.
    nodes, weights = roots_hermitenorm(k)
    const = np.log(weights / np.sqrt(2 * np.pi)) + nodes**2 / 2

    def cost(a):
        mu, ls = a
        prec = np.exp(-2 * ls)
        eta = logit(y / n)
        for _ in range(15):
            p = expit(eta)
            eta -= (n * p - y + prec * (eta - mu)) / (n * p * (1 - p) + prec)
        p = expit(eta)
        assert max(abs(n * p - y + prec * (eta - mu))) < 1e-7
        sd = (n * p * (1 - p) + prec) ** (-0.5)
        u = eta[:, None] + sd[:, None] * nodes
        ll = y[:, None] * u - n[:, None] * np.logaddexp(0, u) - prec * (u - mu) ** 2 / 2
        return -sum(logsumexp(ll + const, axis=1) + np.log(sd) - ls)

    opt = minimize(
        cost, [-0.8, 0.2], method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-10}
    )
    assert opt.success
    a = opt.x

    def se(h):
        d = np.eye(2) * h
        hess = np.array(
            [
                [
                    (
                        cost(a + i + j)
                        - cost(a + i - j)
                        - cost(a - i + j)
                        + cost(a - i - j)
                    )
                    / (4 * h * h)
                    for j in d
                ]
                for i in d
            ]
        )
        return np.sqrt(np.linalg.inv(hess)[0, 0])

    s = se(0.0005)
    assert abs(s - se(0.001)) < 1e-5
    mu, ls = a
    return [*expit([mu, mu - z * s, mu + z * s]), np.exp(2 * ls), None]


def results():
    r = list(csv.DictReader((here.parent / "response/forest.csv").open()))
    y, n = np.array([[int(i["events"]), int(i["total"])] for i in r], float).T
    assert len(y) == 8 and (sum(y), sum(n)) == (87, 325) and (y[0], n[0]) == (6, 50)
    out = []
    for num in (50, 46, 52):
        n[0] = num
        ref = glmm(y, n, 31)
        assert np.allclose(ref[:-1], glmm(y, n, 51)[:-1], atol=1e-5)
        for model, m in [
            ("DL-proportion", dl(y, n, False)),
            ("DL-logit", dl(y, n, True)),
            ("GLMM-Laplace", glmm(y, n, 1)),
            ("GLMM-AGHQ", ref),
        ]:
            out.append([str(num), model, *["" if v is None else f"{v:.5f}" for v in m]])
    return out


def challenge():
    # Predictions in trial order, followed by raw difference from the printed heterogeneity estimate.
    printed = [
        (0.33, 0.16, 0.57, 1.5525, 89),
        (0.30, 0.13, 0.55, 1.8028, 90.2),
        (0.34, 0.17, 0.57, 1.3684, 88.5),
        (0.25, 0.12, 0.44, 1.2483, 87.4),
        (0.29, 0.12, 0.53, 1.7790, 90),
        (0.23, 0.12, 0.40, 0.9184, 82.6),
        (0.33, 0.16, 0.57, 1.5327, 88.2),
        (0.30, 0.13, 0.55, 1.7801, 90.2),
    ]
    rows = list(csv.DictReader((here.parent / "response/forest.csv").open()))
    y, n = np.array([[int(i["events"]), int(i["total"])] for i in rows], float).T
    out = []
    for i, ref in enumerate(printed):
        a, b = np.delete(y, i), np.delete(n, i)
        vals = glmm(a, b, 31)[:4]
        q = dl(a, b, True)[-1]
        vals.append(100 * (1 - 6 / q))
        assert all(round(x, 2) == r for x, r in zip(vals[:3], ref[:3]))
        assert round(vals[4], 1) == ref[4]
        out.append([rows[i]["study"], *map(str, ref), *(f"{x:.5f}" for x in vals)])
    return out


def compare(name, fields, data):
    p = here / (name + ".csv")
    if "--create" in sys.argv:
        with p.open("w") as file:
            csv.writer(file, lineterminator="\n").writerows([fields, *data])
    head, *obs = list(csv.reader(p.open()))
    assert head == fields
    for a, b in zip(obs, data, strict=True):
        for x, y in zip(a, b, strict=True):
            assert x == y or abs(float(x) - float(y)) < 2e-5, (x, y)


if __name__ == "__main__":
    meta = json.loads((here / "sources.json").read_text())
    if len(sys.argv) == 2 and sys.argv[1] != "--create":
        for k, r in meta["records"].items():
            assert (
                hashlib.sha256((Path(sys.argv[1]) / k).read_bytes()).hexdigest()
                == r["sha256"]
            )
    rows = results()
    compare("fits", ["broto_n", "model", "orr", "lower", "upper", "tau2", "Q"], rows)
    assert [round(float(x) * 100) for x in rows[0][2:5]] == [33, 17, 49]
    assert [round(float(x) * 100) for x in rows[3][2:5]] == [30, 15, 51]
    assert (
        round(float(rows[1][6]), 2) == 61.34 and round(float(rows[3][5]), 4) == 1.5325
    )
    assert round(100 * (1 - 7 / float(rows[1][6])), 1) == 88.6
    assert abs((float(rows[7][2]) - float(rows[3][2])) * 100 - 0.253) < 0.002
    sims = challenge()
    compare(
        "omissions",
        [
            "omitted",
            "printed",
            "lower",
            "upper",
            "tau2",
            "I2_pct",
            "fit",
            "low",
            "high",
            "fitted_tau2",
            "fitted_I2_pct",
        ],
        sims,
    )
    assert sum(round(float(r[9]), 4) == float(r[4]) for r in sims) == 4
    assert max(abs(float(r[9]) - float(r[4])) for r in sims) < 0.00015
    print(
        "Two displayed ORRs and their intervals reproduced with different models. All 8 omission intervals match."
    )
