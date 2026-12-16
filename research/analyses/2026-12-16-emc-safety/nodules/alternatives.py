"""Test alternate readings of Figure 2 and Table 2, without assigning identities."""

import csv
from pathlib import Path
from statistics import mean


def verify_alternatives():
    with Path(__file__).with_name("icons.csv").open() as f:
        icons = list(csv.DictReader(f))
    m, b = [[int(t[s]) for t in icons] for s in ("red", "blue")]
    assert (len(m), sum(m), sum(b)) == (71, 139, 21)
    # Repeating a person's counts per lesion would weight patients with many nodules.
    weights = [m, b, [x + y for x, y in zip(m, b)]]
    values = [
        [mean(x for x, n in zip(label, w) for _ in range(n)) for w in weights]
        for label in [m, b]
    ]
    assert [[round(x, 2) for x in row] for row in values] == [
        [3.60, 2, 3.39],
        [0.30, 2.90, 0.64],
    ]
    # Discussion could conceivably refer to the non-growing subset.
    stable_or_smaller = 9 + 36
    assert stable_or_smaller + 66 + 28 == 139
    assert not [
        i
        for i in range(stable_or_smaller + 1)
        if round(100 * i / stable_or_smaller, 1) == 52.4
    ]
    assert [i for i in range(140) if round(100 * i / 139, 1) == 52.4] == []
    assert round(100 * 11 / 21, 1) == 52.4
    # Conditional on the chemotherapy cells being a subset of the same lesions.
    assert 95 + 33 + 11 == 139
    overlap = [
        i
        for i in range(140)
        if i <= 95 and i <= stable_or_smaller and 95 + stable_or_smaller - i <= 139
    ]
    assert (min(overlap), max(overlap)) == (1, 45)
    print(
        "Checked weighting, alternate margin denominator and conditional non-growth overlap"
    )


if __name__ == "__main__":
    verify_alternatives()
