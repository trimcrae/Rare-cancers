"""Recompute MASTER associations from published aggregate and survival tables."""

import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.stats import chi2

base = Path(__file__).resolve().parent


def read(name):
    with (base / name).open() as f:
        return list(csv.reader(f))[1:]


def table7(s):
    section = (
        s.split("Supplementary Table S7.")[1]
        .split("Supplementary Table S10.")[0]
        .splitlines()
    )
    pattern = (
        r"^(SARC\d+)\s+(Training|Validation)\s+(.+?)\s+"
        + r"\s+".join([r"([\d.]+)"] * 8)
        + r"\s*$"
    )
    for line, a in enumerate(section):
        a = a.replace(",", "")
        if "SARC151" in a and "Leiomyosarcoma" not in a:
            a = "SARC151 Validation " + section[line + 1].strip()
        m = re.match(pattern, a.strip())
        if m:
            vals = list(m.groups())
            if vals[2] in (
                "Desmoplastic small round cell",
                "Malignant peripheral nerve sheath",
            ):
                vals[2] += " tumor"
            yield vals


def patient_summary(wb):
    def pick(i):
        return [
            r
            for r in list(wb.worksheets[i - 1].values)[3:]
            if re.fullmatch("P[0-9]+", str(r[0]))
        ]

    a, b, c = [pick(i) for i in (3, 5, 7)]
    assert (len(a), len(b), len(c)) == (58, 8033, 30)

    def norm(r):
        return int(r[0][1:])

    idx = {norm(r): r for r in b}
    assert len(idx) == len({r[0] for r in b}) == 1310
    for g, count in [(a, 13), (c, 7)]:
        assert len(g) == len({norm(r) for r in g})
        assert all(norm(r) in idx for r in g)
        assert len({r[0] for r in g} & {r[0] for r in b}) == count
    assert all(r[7] == idx[norm(r)][3] for r in c)
    assert [
        (r[0], r[1], r[2], r[3])
        for r in a
        if re.search("NR4A3|myxoid chondrosarcoma", str(r), re.IGNORECASE)
    ] == [
        (
            "P0691",
            "Myxofibrosarcoma",
            "EWSR1-NR4A3",
            "Extraskeletal myxoid chondrosarcoma",
        )
    ]
    keys = {norm(r) for r in b if str(r[5]) == "9231" or r[13] == "NR4A3"}
    for k in sorted(keys):
        v = [r for r in b if norm(r) == k]
        assert len({r[3:6] for r in v}) == 1
        n = v[0]
        yield [
            n[0],
            n[3],
            n[4],
            str(n[5]),
            str(len(v)),
            str(sum(r[13] == "NR4A3" and r[16] == "Fusion" for r in v)),
            str(sum(r[13] == "EWSR1" and r[16] == "Fusion" for r in v)),
            str(sum(r[8] == "TK" and str(r[11]) == "1" for r in v)),
            str(sum(norm(r) == k for r in c)),
        ]


def categories(rows):
    return np.array([[int(x[-1] == "0"), int(x[-1] == "3")] for x in rows])


def survival(rows):
    return np.array([float(x[3]) for x in rows]), np.array([int(x[4]) for x in rows])


def logrank(rows):
    t, e = survival(rows)
    g = categories(rows)
    obs = np.zeros(2)
    var = np.zeros((2, 2))
    for at in np.unique(t[e == 1]):
        risk = t >= at
        event = (t == at) & (e == 1)
        n = risk.sum()
        d = event.sum()
        p = g[risk].mean(0)
        obs += g[event].sum(0) - d * p
        if n > 1:
            var += d * (n - d) / (n - 1) * (np.diag(p) - np.outer(p, p))
    return chi2.sf(obs @ np.linalg.solve(var, obs), 2)


def weights(rows):
    t, event = survival(rows)
    w = event.astype(float)
    for e in t[event == 1]:
        w -= (t >= e) / (t >= e).sum()
    assert abs(w.sum()) < 1e-8
    return w


def exact(rows):
    """Conditional variance from the permutation distribution of log-rank scores."""
    # Permute scores within diagnosis. Enumerate the low and high sets only.
    U = np.zeros(2)
    V = np.zeros((2, 2))
    u = np.zeros((1, 2))
    n = 0
    count = 0
    for h in sorted({x[2] for x in rows}):
        s = [x for x in rows if x[2] == h]
        y = categories(s)
        if len(np.unique(y, axis=0)) < 2:
            continue
        w = weights(s)
        n += len(s)
        count += 1
        U += w @ y
        V += np.dot(w, w) * np.cov(y.T)
        lo, hi = y.sum(axis=0)
        a = np.array(
            [
                [w[list(l)].sum(), w[list(m)].sum()]
                for l in combinations(range(len(s)), lo)
                for m in combinations(sorted(set(range(len(s))) - set(l)), hi)
            ]
        )
        u = (u[:, None, :] + a[None, :, :]).reshape(-1, 2)
    assert np.allclose(np.cov(u.T, bias=True), V)

    def stat(x):
        return np.sum((x @ np.linalg.inv(V)) * x, axis=-1)

    ge = int((stat(u) >= stat(U) - 1e-9).sum())
    print("Exact", count, n, round(stat(U), 6), ge, len(u), ge / len(u))
    return count, n, ge, len(u)


def global_check(rows):
    # Independent unconditional check with the same statistic class.
    rand = np.random.default_rng(121526)
    w = weights(rows)
    y = categories(rows)
    U = w @ y
    V = np.dot(w, w) * np.cov(y.T)

    def stat(x):
        return np.sum((x @ np.linalg.inv(V)) * x, axis=-1)

    total = 0
    for _ in range(20):
        u = rand.permuted(np.tile(w, (5000, 1)), axis=1) @ y
        total += (stat(u) >= stat(U) - 1e-9).sum()
    print("Unconditional", stat(U), total, (total + 1) / 100001)
    return (total + 1) / 100001


def block(rows, Y):
    # Compute contribution to ordinary logrank covariance for each proposed grouping Y. Y shape (#assignments,n,2).
    t, e = survival(rows)
    v = np.zeros((len(Y), 3))
    for at in np.unique(t[e == 1]):
        risk = t >= at
        n = risk.sum()
        d = (e * (t == at)).sum()
        if n > 1:
            p = Y[:, risk, :].mean(1)
            p0, p1 = p[:, 0], p[:, 1]
            v += (
                d
                * (n - d)
                / (n - 1)
                * np.column_stack((p0 * (1 - p0), p1 * (1 - p1), -p0 * p1))
            )
    return np.column_stack((weights(rows) @ Y, v))


def stat(w):
    a, b, q, r, c = w.T
    de = q * r - c * c
    out = np.zeros(len(w))
    ok = de > 1e-10
    out[ok] = ((a * a * r + b * b * q - 2 * a * b * c)[ok]) / de[ok]
    assert ok.all()
    return out


def exact2(rows):
    """Recompute the ordinary risk-set covariance for every stratified allocation."""
    u = np.zeros((1, 5))
    v = np.zeros((1, 5))
    for h in sorted({x[2] for x in rows}):
        s = [x for x in rows if x[2] == h]
        n = len(s)
        y = categories(s)
        if len(np.unique(y, axis=0)) < 2:
            continue
        v += block(s, y[None, :, :])
        lo, hi = y.sum(axis=0)
        p = [
            (l, m)
            for l in combinations(range(n), lo)
            for m in combinations(sorted(set(range(n)) - set(l)), hi)
        ]
        Y = np.zeros((len(p), n, 2))
        for i, (l, m) in enumerate(p):
            Y[i, list(l), 0] = 1
            Y[i, list(m), 1] = 1
        u = (u[:, None, :] + block(s, Y)[None, :, :]).reshape(-1, 5)
    r0 = stat(v)[0]
    ge = (stat(u) >= r0 - 1e-9).sum()
    print("Ordinary covariance", r0, chi2.sf(r0, 2), ge, len(u), ge / len(u))
    return ge, len(u)


def global2(rows, keep_histology=False):
    rand = np.random.default_rng(121526)
    y = categories(rows)
    obs = stat(block(rows, y[None, :, :]))[0]
    total = 0
    for i in range(20):
        sel = np.tile(np.arange(len(rows)), (5000, 1))
        if keep_histology:
            for h in sorted({x[2] for x in rows}):
                idx = [j for j, x in enumerate(rows) if x[2] == h]
                if len(idx) > 1:
                    sel[:, idx] = rand.permuted(sel[:, idx], axis=1)
        else:
            sel = rand.permuted(sel, axis=1)
        mat = block(rows, y[sel])
        total += (stat(mat) >= obs - 1e-9).sum()
    print("sim", obs, total, (total + 1) / 100001)
    return (total + 1) / 100001


def cox(rows, x):
    t, e = survival(rows)
    beta = np.zeros(x.shape[1])
    for _ in range(20):
        v = np.exp(x @ beta)
        grad = np.zeros(x.shape[1])
        info = np.zeros((len(beta), len(beta)))
        for f in np.unique(t[e == 1]):
            at = t >= f
            d = (t == f) & (e == 1)
            grad += x[d].sum(0)
            for j in range(d.sum()):
                w = v * (at - j * d / d.sum())
                w /= w.sum()
                m = w @ x
                grad -= m
                info += x.T @ (w[:, None] * x) - np.outer(m, m)
        step = np.linalg.solve(info, grad)
        beta += step
        if np.linalg.norm(step) < 1e-10:
            break
    from scipy.stats import norm

    se = np.sqrt(np.diag(np.linalg.inv(info)))
    return np.column_stack(
        [
            np.exp(beta),
            np.exp(beta - 1.96 * se),
            np.exp(beta + 1.96 * se),
            2 * norm.sf(np.abs(beta / se)),
        ]
    )


def univariate(s):
    a = s.split("Supplementary Table S3.")[1].split("Supplementary Table S4.")[0]
    return re.findall(
        r"^(\S+)\s+([\d.]+)\s+\(([\d.]+)-([\d.]+)\)\s+([\d.]+)", a, re.MULTILINE
    )


def discrepancies(rows):
    def round_range(x):
        d = 0.5 * 10 ** -len(x.split(".")[1])
        return float(x) - d, float(x) + d

    for gene, ratio, lo, hi, _ in rows:
        a, b = round_range(ratio)
        p, q = round_range(lo)
        r, s = round_range(hi)
        if a * a > q * s or b * b < p * r:
            yield gene


def raw(folder, receipts, rows):
    import openpyxl

    for key, rec in receipts.items():
        if "sha256" in rec:
            data = (folder / key).read_bytes()
            assert hashlib.sha256(data).hexdigest() == rec["sha256"], key

    def pdf(k):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(folder / k), "-"]
        ).decode()

    s = pdf("pa1.pdf")
    assert list(table7(s)) == rows
    assert [list(r) for r in univariate(s)] == read("univariate.csv")
    assert set(re.findall(r"(SARC\d+)\s+tumor\s+[^\n]*?\s+CS\s+(?:pre|post)", s)) == {
        "SARC08",
        "SARC30",
        "SARC102",
    }
    xlsx = next(k for k in receipts if k.startswith("f22540588_"))
    info = json.loads((folder / "fg22540588").read_text())
    assert info["files"][0]["download_url"] == receipts[xlsx]["url"]
    wb = openpyxl.load_workbook(
        io.BytesIO((folder / xlsx).read_bytes()), read_only=True, data_only=True
    )
    assert list(patient_summary(wb)) == read("board.csv")
    assert (
        len(
            [
                k
                for k in receipts
                if k.startswith("PMC13691023_") and "sha256" in receipts[k]
            ]
        )
        == 10
    )
    table = next(k for k in receipts if k.startswith("PMC13691023_") and "MOESM7_" in k)
    t = openpyxl.load_workbook(folder / table, read_only=True, data_only=True)
    a = [r for r in t.worksheets[0].values if re.fullmatch("P[0-9]+", str(r[0]))]
    assert len(a) == 29
    aux = next(k for k in receipts if k.startswith("PMC13691023_") and "MOESM8_" in k)
    baseline = openpyxl.load_workbook(folder / aux, read_only=True, data_only=True)
    assert any(
        r[:5] == ("Chondrosarcoma", 7, 2, 5, 1) for r in baseline["Baseline"].values
    )
    excluded = {
        r[0]
        for r in baseline["PFS exclusions"].values
        if re.fullmatch("P[0-9]+", str(r[0]))
    }
    assert len(excluded) == 12 and excluded.isdisjoint(r[0] for r in a)
    assert [(r[0], r[8], r[15]) for r in a if r[0] in ("P88", "P108")] == [
        ("P88", "Pazopanib + Gemcitabine", "PD"),
        ("P108", "Enasidenib", "PD"),
    ]
    assert [r[:1] + r[3:5] for r in a if "chondrosarcoma" in str(r).lower()] == [
        ("P88", "BS", "Chondrosarcoma"),
        ("P108", "BS", "Chondrosarcoma"),
    ]
    assert not any("NR4A3" in str(r) for r in a)
    for k, n in [("ct", "NCT05852522"), ("ctm", "NCT03784014")]:
        studies = json.loads((folder / k).read_text())["studies"]
        assert [
            r["hasResults"]
            for r in studies
            if r["protocolSection"]["identificationModule"]["nctId"] == n
        ] == [False]
    print("Verified original hashes, S3 and S7, and four MASTER entries.")


def main():
    rows = read("scores.csv")
    board = read("board.csv")
    assert len({x[0] for x in rows}) == len(rows) == 105
    assert len(board) == 4 and sum(int(x[4]) for x in board) == 18
    assert [x[0] for x in board if x[5:7] == ["1", "1"]] == ["P691", "P848"]
    assert all(x[2:4] == ["C49", "9231"] and x[8] == "0" for x in board)
    receipts = json.loads((base / "sources.json").read_text())["retrieval"]
    if len(sys.argv) > 1:
        raw(Path(sys.argv[1]), receipts, rows)
    train = rows[:62]
    valid = rows[62:]
    assert all(x[1] == "Training" for x in train) and all(
        x[1] == "Validation" for x in valid
    )
    x = np.array([v[7:10] for v in rows], float)
    t = np.median(x[:62], axis=0)
    print("Training medians", t)
    assert not (x == t).any()
    assert np.allclose(t, [30.505504, 0.9439745, 11.836481])
    assert np.array_equal(
        ((x - t) * [1, 1, -1] > 0).sum(1), [int(row[-1]) for row in rows]
    )
    s3 = read("univariate.csv")
    assert len(s3) == 40
    assert list(discrepancies(s3)) == ["IGF1R", "LTK", "NTRK1"]
    binary = (x[:62] > t).astype(float)
    a = cox(train, binary)
    print("Cox estimates", a)
    assert np.allclose(
        np.round(a[:, :3], 2),
        [[0.50, 0.30, 0.86], [0.53, 0.30, 0.91], [1.82, 1.07, 3.10]],
    )
    assert np.allclose(np.round(a[:, 3], 3), [0.011, 0.021, 0.027])
    ig = cox(train, binary[:, 2:3])[0]
    print("IGF1R single predictor", ig)
    assert np.allclose(ig, [1.92370519, 1.12887461, 3.27816893, 0.01613975])
    for cohort, counts, events, expected in [
        (train, [9, 43, 10], [9, 43, 10], 0.00005214338),
        (valid, [6, 32, 5], [5, 27, 5], 0.0196003458),
    ]:
        groups = [[r for r in cohort if r[-1] in labels] for labels in ["0", "12", "3"]]
        assert [len(g) for g in groups] == counts
        assert [sum(int(x[4]) for x in g) for g in groups] == events
        p = logrank(cohort)
        assert abs(p - expected) < 1e-8
        print(cohort[0][1], counts, events, p)
    assert [x[0] for x in rows if float(x[3]) > float(x[5])] == ["SARC150", "SARC152"]
    assert [x[0] for x in rows if "chondrosarcoma" in x[2].lower()] == ["SARC102"]
    loo = [logrank(valid[:i] + valid[i + 1 :]) for i in range(len(valid))]
    print("Leave one out", min(loo), max(loo))
    assert max(loo) < 0.05
    assert {x[2] for x in valid if x[-1] == "3"} & {
        x[2] for x in valid if x[-1] == "0"
    } == {"Synovial sarcoma"}
    complete = [x for x in valid if x[0] not in ("SARC150", "SARC152")]
    print("Omitting PFS > OS", logrank(complete))
    assert np.isclose(logrank(complete), 0.02194189675)
    assert 0.15 < global_check(valid) < 0.19
    assert 0.035 < global2(valid) < 0.055
    print("Pooled statistic with shuffling within diagnosis")
    assert 0.06 < global2(valid, True) < 0.08
    for group, res, ordinary in [
        (valid, (6, 33, 748581, 1088640), 631928),
        (
            [x for x in valid if x[2] != "Not otherwise specified"],
            (5, 26, 100858, 155520),
            86218,
        ),
        (complete, (4, 22, 15031, 38880), 14096),
    ]:
        assert exact(group) == res
        assert exact2(group) == (ordinary, res[-1])
    print("European tumor boards and mixed-sarcoma PEP checks passed.")


if __name__ == "__main__":
    main()
