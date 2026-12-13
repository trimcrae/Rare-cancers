"""Recover aggregate counts with two published partitions. Never create patient records."""

import argparse
import csv
import hashlib
import json
import re
import subprocess
import urllib.request
from fractions import Fraction
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = (
    "Partial response",
    "Stable disease",
    "Refractory",
    "Shrinkage",
    "No shrinkage",
)
TIMES = (0, 10, 20, 30, 40)


def inputs():
    with (HERE / "figure-ab.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 5 and tuple(r["stratum"] for r in rows) == NAMES
    assert "".join(r["panel"] for r in rows) == "AAABB"
    return [[(int(r[f"risk{t}"]), int(r[f"c{t}"])) for t in TIMES] for r in rows]


def verify_pdf(source, table):
    src = json.loads((HERE / "sources.json").read_text())["PAZsup"]
    if source:
        pdf = source.read_bytes()
    else:
        with urllib.request.urlopen(src["url"], timeout=60) as r:
            pdf = r.read()
    if hashlib.sha256(pdf).hexdigest() != src["sha256"]:
        raise ValueError("Different supplement. Recheck pages and labels manually.")
    output = subprocess.check_output(
        ["pdftotext", "-f", "6", "-l", "6", "-layout", "-", "-"], input=pdf
    ).decode()
    for name, row in zip(NAMES, table):
        lines = [s for s in output.splitlines() if s.strip().startswith(name + ":")]
        assert len(lines) == 1, name
        assert [
            (int(a), int(b)) for a, b in re.findall(r"(\d+)\s*\((\d+)\)", lines[0])
        ] == row
    print(
        "Published file hash and five numeric rows verified. Axis and legends reviewed visually."
    )


def bins(row, last, censors):
    # A case belongs to exactly one interval/exit type or is still at risk at last.
    assert row[0][1] == 0
    out = {}
    for t in range(1, last + 1):
        exits = row[t - 1][0] - row[t][0]
        count = row[t][1]
        assert exits >= 0
        if censors:
            assert 0 <= count <= exits
            out[t, "event"] = exits - count
            out[t, "censor"] = count
        else:
            out[t, "exit"] = exits
    out[last + 1, "retained"] = row[last][0]
    return out


def options(table, last=4, censors=True):
    records = [bins(r, last, censors) for r in table]
    choices = []
    for key in records[0]:
        a, b, c, y, n = [x[key] for x in records]
        if a + b + c != y + n:
            raise ValueError("Panel totals differ for " + str(key))
        feasible = [
            (pr, sd, ref)
            for pr, sd, ref in product(range(a + 1), range(b + 1), range(c + 1))
            if pr + sd + ref == y
        ]
        assert feasible
        choices.append(feasible)
    # For each bin enumerate the numbers with shrinkage in each RECIST category.
    # Non-shrinkage counts are margins minus these numbers.
    for combination in product(*choices):
        yes = dict(zip(records[0], combination, strict=True))

        def retained(group, cutoff, kind=None, yes=yes):
            return sum(
                v[group]
                for (t, k), v in yes.items()
                if t > cutoff and (kind is None or k == kind)
            )

        def cell(t, yes=yes, retained=retained):
            y = retained(1, t)
            censored = yes.get((t, "censor"), (0, 0, 0))[1]
            total, ct = table[1][t]
            return (
                y,
                total - y,
                censored if censors else None,
                ct - censored if censors else None,
            )

        yield [cell(t) for t in range(last + 1)], retained(0, 0), retained(2, 0)


def sensitivity(table, full):
    result = []
    for last, censors in [(4, True), (2, True), (4, False), (2, False)]:
        cases = list(options(table, last, censors))
        counts = {tuple(row[:2] for row in path[:3]) for path, pr, ref in cases}
        assert full in counts
        assert (
            len(cases)
            == {(4, True): 1, (2, True): 2, (4, False): 4, (2, False): 8}[last, censors]
        )
        for path in sorted(counts):
            (a, b), (c, d), (e, f) = path
            assert a + b == 16 and c + d == 13 and e + f == 7
            assert Fraction(e, a) > Fraction(f, b)
            result.append([TIMES[last], int(censors), len(cases), a, b, c, d, e, f])
    return result


def timing(main):
    # At month 10 compare any prior decrease vs none, among the eventual best-stable set.
    (a, b), (x, y) = main[1:3]
    assert a >= x and b >= y
    possible = []
    for k in range(a + 1):
        for i in range(max(0, k - (a - x)), min(k, x) + 1):
            left = a + b - k
            assert left > 0
            sign = i * left - (x + y - i) * k
            possible.append(
                [
                    k,
                    i,
                    left,
                    x + y - i,
                    "undefined"
                    if k == 0
                    else "higher"
                    if sign > 0
                    else "equal"
                    if sign == 0
                    else "lower",
                ]
            )
    assert {
        k
        for k in range(1, a + 1)
        if all(r[-1] == "higher" for r in possible if r[0] == k)
    } == set(range(5, 9))
    assert all(
        any(r[-1] == "higher" for r in possible if r[0] == k) for k in range(1, a + 1)
    )
    assert {
        k
        for k in range(1, a + 1)
        if any(r[-1] == "lower" for r in possible if r[0] == k)
    } == set(range(1, 5))
    return possible


def deletions(main):
    (a, b), (x, y) = main[0], main[2]
    # Remove any r cases, distributed across the four aggregate cells.
    limits = [x, a - x, y, b - y]
    rows = []
    for r in range(4):
        candidates = []
        for u, v, w, z in product(*(range(1 + min(n, r)) for n in limits)):
            if u + v + w + z != r:
                continue
            gap = Fraction(x - u, a - u - v) - Fraction(y - w, b - w - z)
            candidates.append((gap, x - u, a - u - v, y - w, b - w - z))
        gap, *counts = min(candidates)
        assert gap > 0
        rows.append([r, len(candidates), *counts, str(gap)])
    assert rows[-1][-1] == "19/40"
    return rows


def output(name, header, rows, write):
    path = HERE / name
    if write:
        with path.open("w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows([header] + rows)
    with path.open(newline="", encoding="utf-8") as f:
        assert list(csv.reader(f)) == [[str(z) for z in r] for r in [header] + rows]


def main(args):
    table = inputs()
    if args.pdf or args.fetch:
        verify_pdf(args.pdf, table)
    ((path, pr, ref),) = list(options(table))
    assert (pr, ref) == (4, 0)
    base = tuple(x[:2] for x in path)
    assert base == ((8, 8), (8, 5), (6, 1), (1, 1), (1, 0))
    splits = []
    for j, group in enumerate(["shrinkage", "no_shrinkage"]):
        for i, t in enumerate(TIMES):
            risk = path[i][j]
            cens = path[i][j + 2]
            events = path[i - 1][j] - risk - cens if i else 0
            assert events >= 0 and cens >= 0
            splits.append([group, t, risk, cens, events])
    assert all(r[3] == 0 for r in splits if r[1] <= 20)
    output(
        "stable.csv",
        ["group", "month", "at_risk", "interval_censored", "interval_pfs_events"],
        splits,
        args.write,
    )
    output(
        "alternatives.csv",
        [
            "last_month",
            "use_censors",
            "allocations",
            "yes0",
            "no0",
            "yes10",
            "no10",
            "yes20",
            "no20",
        ],
        sensitivity(table, base[:3]),
        args.write,
    )
    output(
        "timing.csv",
        [
            "early_decrease_at10",
            "early_still_at20",
            "rest_at10",
            "rest_still_at20",
            "early_fraction_direction",
        ],
        timing(base),
        args.write,
    )
    output(
        "deletions.csv",
        [
            "removed",
            "allocations",
            "yes_at20",
            "yes_at0",
            "no_at20",
            "no_at0",
            "min_fraction_difference",
        ],
        deletions(base),
        args.write,
    )
    print(
        "Unique interval allocation, stable risk counts in shrinkage and no shrinkage groups",
        base,
    )
    print(
        "Timing sensitivity: either ordering for 1 to 4 early decreases, higher retention with 5 to 8. Zero undefined."
    )
    test = [row.copy() for row in table]
    test[0][0] = (5, 0)
    try:
        list(options(test))
    except ValueError:
        pass
    else:
        raise AssertionError("Inconsistent totals accepted")


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Run with assertions enabled")
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group()
    g.add_argument("--pdf", type=Path)
    g.add_argument("--fetch", action="store_true")
    p.add_argument("--write", action="store_true")
    main(p.parse_args())
