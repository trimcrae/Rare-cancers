"""Check printed aggregate EMC results with Python 3. No model refitting."""

import csv
import io
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def table(name, fields, data):
    text = io.StringIO()
    rows = csv.writer(text, lineterminator="\n")
    rows.writerow(fields.split())
    rows.writerows(data)
    path = HERE / (name + ".csv")
    if "--write" in sys.argv:
        path.write_text(text.getvalue())
    assert path.read_text() == text.getvalue(), name
    print(name, "verified")


def fisher(a, b, c, d, tail="two"):
    """Probability-ordered two-sided test with integer weights."""
    n, m, k = a + b, c + d, a + c
    weights = {
        i: math.comb(n, i) * math.comb(m, k - i)
        for i in range(max(0, k - m), min(n, k) + 1)
    }
    if tail == "less":
        return sum(w for i, w in weights.items() if i <= a) / sum(weights.values())
    if tail == "greater":
        return sum(w for i, w in weights.items() if i >= a) / sum(weights.values())
    return sum(w for w in weights.values() if w <= weights[a]) / sum(weights.values())


def tail(z):
    return math.erfc(abs(z) / math.sqrt(2))


def check_baseline():
    data = []
    # Masunaga Table 1. Counts without and with distant metastasis at diagnosis.
    for factor, a, b, c, d, test, p in [
        ("male/female", 81, 61, 21, 8, "Pearson", ".124"),
        ("prior_surgery_no/yes", 128, 14, 25, 4, "Fisher", ".363"),
        ("superficial/deep", 22, 120, 2, 27, "Fisher", ".945"),
        ("low/high_grade", 62, 80, 7, 22, "Pearson", ".051"),
        ("disease_death_no/yes", 132, 10, 20, 9, "Pearson", "<.001"),
    ]:
        assert a + b == 142 and c + d == 29
        z = (a * d - b * c) * math.sqrt(171 / (142 * 29 * (a + c) * (b + d)))
        data.append(
            [
                factor,
                a,
                b,
                c,
                d,
                test,
                p,
                round(tail(z), 6),
                *[
                    round(fisher(a, b, c, d, side), 6)
                    for side in ("two", "less", "greater")
                ],
            ]
        )
    table(
        "baseline",
        "factor M0_first M0_second M1_first M1_second test_assumed printed_p Pearson_p Fisher_two Fisher_less Fisher_greater",
        data,
    )
    # M0 and M1 partition the cohort even if people had more than one treatment.
    for total, m0, m1 in [(7, 5, 0), (30, 15, 16)]:
        assert total != m0 + m1
    for median, survival60 in [(38, 0.886), (41, 0.758)]:
        assert median < 60 and survival60 > 0.5


def coefficients():
    # Masunaga Tables 2–4. Then Chaiboonchoe S1, univariate only.
    rows = [
        ("J2", "local", "size_cm", "none", 1.05, 0.94, 1.15, ".334"),
        ("J2", "local", "grade_high", "none", 1.13, 0.40, 3.17, ".820"),
        ("J3", "distant", "size_cm", "none", 1.12, 1.05, 1.18, "<.001"),
        ("J3", "distant", "grade_high", "none", 1.81, 0.92, 3.58, ".087"),
        ("J3", "distant", "size_cm", "grade+margin", 1.10, 1.04, 1.17, ".002"),
        ("J3", "distant", "grade_high", "size+margin", 2.55, 1.18, 5.52, ".018"),
        ("J4", "DSS", "size_cm", "none", 1.20, 1.06, 1.36, ".003"),
        ("J4", "DSS", "grade_high", "none", 2.60, 0.54, 12.63, ".236"),
        ("J4", "DSS", "size_cm", "site", 1.18, 1.06, 1.33, ".004"),
        ("S1", "OS", "size", "none", 0.99, 0.87, 1.12, ".824"),
        ("S1", "OS", "cellularity", "none", 10.23, 0.88, 119.42, ".064"),
        ("S1", "OS", "FISH", "none", 0.84, 0.14, 5.19, ".85"),
        ("S1", "OS", "metastasis_Firth", "none", 5.28, 1.71, math.inf, ".179"),
        ("S1", "OS", "margin_Firth", "none", 14.13, 4.06, math.inf, ".021"),
    ]
    result = []
    for src, event, factor, adjust, hr, low, high, point in rows:
        assert low <= hr <= high
        significant = point.startswith("<") or float(point) < 0.05
        discordance = (low > 1 or high < 1) != significant
        p = ""
        if math.isfinite(high):
            p = round(tail(math.log(hr) * 3.919928 / math.log(high / low)), 6)
            assert (p < 0.05) == significant
        result.append(
            [src, event, factor, adjust, hr, low, high, point, p, discordance]
        )
    assert [x[2] for x in result if x[-1]] == ["metastasis_Firth"]
    table(
        "models",
        "source endpoint factor adjusted_for HR lower95 upper95 printed_p approximate_Wald_p CI_p_discordance",
        result,
    )
    print(
        "5 cm distant HR under log-linearity",
        [round(x**5, 2) for x in (1.10, 1.04, 1.17)],
    )


def pairwise():
    # Huang S4E. Relax actual ordering and consider all compatible risk fractions.
    # Before 50 months 6 EWSR1 and 3 TAF15 events. One further EWSR1
    # drop near 57 months. The last EWSR1 drop follows the TAF15 risk set.
    # At TAF15 drops, survival levels imply risk sizes 7, 6, 3.
    # At EWSR1 drops before month 50 TAF15 risk size is at least 2.
    lower = [r / (34 + r) for r in (7, 6, 3, 2, 2, 2, 2, 2, 2)]
    # EWSR1 still at risk: 13 by month 50 and 9 at month 100.
    upper = [r / (13 + r) for r in (7, 6, 3)] + [7 / 21] * 6 + [2 / 11]
    assert sum(upper) - 3 < 3 - sum(lower) and max(upper) < 0.5
    min_v = sum(q * (1 - q) for q in lower)
    max_z = (3 - sum(lower)) / math.sqrt(min_v)
    print("S4E two-sided asymptotic p at least", round(tail(max_z), 6))
    assert tail(max_z) > 0.0035
    data = []
    for source, t, nt, e, ne in [
        ("Agaram_T1", 2, 7, 6, 16),
        ("Paioli_2F", 5, 10, 21, 50),
        ("Huang_S4E_reconstructed", 3, 7, 8, 34),
    ]:
        data.append(
            [
                source,
                t,
                nt,
                e,
                ne,
                round(t / nt - e / ne, 5),
                round(fisher(t, nt - t, e, ne - e), 5),
            ]
        )
    table(
        "partners",
        "source TAF_events TAF_n EWS_events EWS_n crude_difference crude_Fisher_p",
        data,
    )


if __name__ == "__main__":
    check_baseline()
    coefficients()
    pairwise()
