"""Conditional trial illustrations only. No actual treatment lines are imputed."""

import csv
import hashlib
import io
import runpy
from contextlib import redirect_stdout
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLDER = HERE.parent / "2026-12-16-emc-sequence/recheck/check.py"
DESIGN = HERE.parent / "2026-12-13-emc-response/endpoint/design.csv"


def product_limit(times, horizon):
    # Absolute time is the exit, sign marks event (+) or censoring (-).
    return prod(
        (
            1 - F(times.count(t), sum(abs(u) >= t for u in times))
            for t in set(times)
            if 0 < t <= horizon
        ),
        start=F(1),
    )


def synthetic():
    """Use the existing artificial histories, never as an estimate of trial data."""
    assert hashlib.sha256(OLDER.read_bytes()).hexdigest() == (
        "dd4c8cfd268935cd7dc2b66ecdf38ad62b83b2055f0e0ee980575eafcc6cc029"
    )
    src = runpy.run_path(str(OLDER))
    with redirect_stdout(io.StringIO()):
        src["audit"]()
    out = []
    # One-based B positions are arbitrary labels, fixed before enumeration.
    pairs = {4: [(1, 2, 3, 6), (1, 2, 6, 7)], 5: [(1, 2, 3, 6, 7), (1, 2, 6, 7, 8)]}
    for k, pair in pairs.items():
        assert len(set(pair[0]) ^ set(pair[1])) == 2
        for endpoint, t, total in [("PFS", 6, F(17, 22)), ("OS", 12, F(9, 10))]:
            a, b = src[endpoint + "_A"], src[endpoint + "_B"]
            assert product_limit(a + b, t) == total
            assert len(a) == 6 and len(b) == 17
            contrast = {}
            for labels in combinations(range(1, 18), k):
                n = [x for j, x in enumerate(b, 1) if j not in labels]
                p = a + [b[j - 1] for j in labels]
                x, y = product_limit(n, t), product_limit(p, t)
                contrast[labels] = x - y
                if labels in pair:
                    assert all(
                        abs(src["km"](z, t)[0] - v) < 1e-12 for z, v in [(n, x), (p, y)]
                    )
                    if endpoint == "PFS":
                        assert x == product_limit(n, 168 * 12 / 365.25)
                        assert y == product_limit(p, 168 * 12 / 365.25)
                    out.append(
                        dict(
                            illustration="Synthetic "
                            + ("A" if labels == pair[0] else "B"),
                            no_prior=len(n),
                            any_prior=len(p),
                            prior_other_slots=" ".join(map(str, labels)),
                            outcome=endpoint,
                            months=t,
                            no_prior_KM=str(x),
                            any_prior_KM=str(y),
                            difference_pp=f"{float(100 * (x - y)):.2f}",
                        )
                    )
            assert len(contrast) == comb(17, k)
            assert contrast[pair[0]] > 0 > contrast[pair[1]]
    assert [(r["no_prior_KM"], r["any_prior_KM"]) for r in out] == [
        ("11/13", "2/3"),
        ("10/13", "7/9"),
        ("12/13", "6/7"),
        ("11/13", "1"),
        ("5/6", "7/10"),
        ("3/4", "4/5"),
        ("11/12", "7/8"),
        ("5/6", "1"),
    ]
    return out


def trial():
    """Cross both rules with the bounds. No probability model for unknown patient order."""
    with DESIGN.open() as f:
        original = list(csv.DictReader(f))
    with (HERE.parent / "2026-12-20-emc-reliance/bounds.csv").open() as f:
        inputs = list(csv.DictReader(f))
    out = []
    for criterion in (13, 14):
        rates = []
        for p in (F(1, 2), F(4, 5)):
            rate = sum(
                comb(20, i) * comb(2, j) * p ** (i + j) * (1 - p) ** (22 - i - j)
                for i, j in product(range(21), range(3))
                if i >= criterion and i + j >= 15
            )
            rates.append(rate)
        assert rates == [
            F(original[criterion - 13][k]) for k in ("alpha_exact", "power_exact")
        ]
        for r in inputs:
            s, n = int(r["known_successes"]), int(r["pool"])
            options = {
                (a, a + b)
                for a, b in product(range(21), range(3))
                if 0 <= s - a - b <= n - 22
            }
            assert tuple(map(min, zip(*options))) == (int(r["min20"]), int(r["min22"]))
            possible = {x >= criterion and y >= 15 for x, y in options}
            assert True in possible
            if criterion == 13:
                assert (False not in possible) == (r["always_clears"] == "Yes")
            out.append(
                dict(
                    study=r["study"],
                    assumption=r["assumption"],
                    pool=n,
                    successes_assumed=s,
                    rule="Written" if criterion == 13 else "Hypothetical",
                    interim_required=criterion,
                    final_required=15,
                    minimum20=r["min20"],
                    minimum22=r["min22"],
                    always_passes="Yes" if False not in possible else "No",
                    null_pct=f"{100 * float(rates[0]):.4f}",
                    power_pct=f"{100 * float(rates[1]):.4f}",
                )
            )
    assert len(out) == 14
    assert [r["always_passes"] for r in out if r["study"] == "GEIS-52"] == [
        "Yes",
        "No",
        "No",
        "No",
    ]
    assert all(
        r["always_passes"] == "Yes"
        for r in out
        if r["study"] == "GEIS-32" and r["pool"] == 23
    )
    return out


def verify(write=False):
    for name, rows in [("synthetic", synthetic()), ("thresholds", trial())]:
        buf = io.StringIO()
        w = csv.DictWriter(buf, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
        path = HERE / (name + ".csv")
        if write:
            path.write_text(buf.getvalue(), encoding="utf-8")
        assert path.read_text(encoding="utf-8") == buf.getvalue()
        print(name, len(rows), "rows checked")


if __name__ == "__main__":
    import sys

    verify("--write" in sys.argv)
