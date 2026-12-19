"""Rebuild the dated source comparison join and reproduce three numerical checks."""

import argparse
import csv
import io
import math
import random
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def comparison_table():
    prior = [
        x
        for x in rows(HERE.parent / "2026-12-19-emc-impact/comparisons.csv")
        if x["headline"] == "Yes"
    ]
    decisions = rows(HERE / "decisions.csv")
    by_id = {r["finding"]: r for r in decisions}
    order = sorted({r["finding"] for r in prior})
    random.Random(202612191520).shuffle(order)
    assert len(order) == len(by_id) == len(decisions) == 109
    assert order == [r["finding"] for r in decisions]
    assert len({r["root"] for r in prior}) == 114
    assert len(prior) == len({r["check"] for r in prior}) == 160
    assert Counter((r["previous"], r["grade"]) for r in decisions) == {
        ("Major", "Major"): 49,
        ("Major", "Not major"): 1,
        ("Potentially major", "Major"): 43,
        ("Potentially major", "Not major"): 16,
    }
    assert [
        int(r["number"]) for r in decisions if r["first_grade"] != r["second_grade"]
    ] == [6, 17, 34, 47, 49]
    assert [
        int(r["number"])
        for r in decisions
        if r["first_grade"] == r["second_grade"] != r["grade"]
    ] == [8, 78]
    joined = []
    for i, d in enumerate(decisions, 1):
        assert d["number"] == str(i)
        pair = 1 + (i - 1) % 3
        assert (d["reader"], d["challenger"]) == (
            f"AI reader {pair}",
            f"AI challenge {pair}",
        )
        block = [r for r in prior if r["finding"] == d["finding"]]
        checks = {r["check"] for r in block}
        assert checks == set(d["checks"].split("|"))
        support = set(d["support"].split("|")) if d["support"] else set()
        assert support <= checks and bool(support) == (d["grade"] == "Major")
        for x in block:
            assert x["grade"] == d["previous"]
            joined.append(
                dict(
                    number=i,
                    finding=x["finding"],
                    grade=d["grade"],
                    decisive="Yes" if x["check"] in support else "No",
                    reason=d["reason"],
                    **{
                        k: x[k]
                        for k in (
                            "record",
                            "tier",
                            "stream",
                            "reported",
                            "test",
                            "guidance",
                            "source",
                            "locator",
                            "check",
                            "root",
                            "basis",
                        )
                    },
                )
            )
    records = {r["record"] for r in joined if r["decisive"] == "Yes"}
    assert len(records) == 68
    table = io.StringIO()
    writer = csv.DictWriter(table, fieldnames=joined[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(joined)
    return table.getvalue()


def examples():
    # 58. Six exits before the observed plateau, including at least two withdrawals.
    estimates = []
    for events in product((0, 1), repeat=6):
        if sum(events) > 4:
            continue
        estimates.append(
            math.prod(
                Fraction(n - d, n)
                for n, d in zip(range(11, 5, -1), events, strict=True)
            )
        )
    assert min(estimates) == Fraction(5, 9)
    # 74. A successful final count implies at least 13 successes in the first 20.
    tail = Fraction(sum(math.comb(22, i) for i in range(15, 23)), 2**22)
    assert tail > Fraction(5, 100)
    # 93. Counterexample only. One-degree-of-freedom asymptotic likelihood-ratio test.
    cells = ((4, 2), (6, 22))
    columns = [sum(c) for c in zip(*cells, strict=True)]
    g2 = 2 * sum(
        obs * math.log(obs * sum(columns) / (sum(row) * columns[j]))
        for row in cells
        for j, obs in enumerate(row)
    )
    p = math.erfc(math.sqrt(g2 / 2))
    assert round(p, 3) == 0.035
    print(
        f"58 minimum {min(estimates)}, 74 null tail {float(tail):.6f}, 93 possible P {p:.6f}"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write", action="store_true", help="Regenerate only the comparison join."
    )
    target = HERE / "comparisons.csv"
    content = comparison_table()
    if parser.parse_args().write:
        target.write_text(content, encoding="utf-8")
    assert target.read_text(encoding="utf-8") == content
    print(
        "Verified 109 paired decisions, 114 roots, 160 source checks and 68 affected records."
    )
    examples()
