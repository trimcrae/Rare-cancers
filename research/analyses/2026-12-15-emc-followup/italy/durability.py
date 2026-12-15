"""Conditional median crossing with 11 participants and unknown event coding."""

from fractions import Fraction
from itertools import combinations
from statistics import median


def first_crossing(positions):
    # Event positions are one-based, all other exits are censored.
    estimate = Fraction(1)
    for i in positions:
        risk = 12 - i
        estimate *= Fraction(risk - 1, risk)
        if estimate <= Fraction(1, 2):
            return risk
    return 0


def check_median():
    # No delayed entry or ties. Counts here are orderings, not probabilities.
    for events, largest in [(3, 4), (4, 5), (5, 6), (6, 6)]:
        paths = list(combinations(range(1, 12), events))
        risks = [first_crossing(p) for p in paths]
        assert max(risks) == largest
        if events == 3:
            assert len(paths) == 165 and risks.count(0) == 65
            assert {
                r for r, p in zip(risks, paths, strict=True) if p[:2] == (1, 2)
            } == {0, 1, 2}

    # Independent grouped-time example, with two early events tied.
    # Each row contains month, number of events and number of censored exits.
    example = [
        (1, 0, 1),
        (2, 2, 0),
        (19, 0, 1),
        (25, 0, 1),
        (32, 0, 2),
        (33, 0, 2),
        (34, 1, 0),
        (54, 0, 1),
    ]
    assert median([t for t, d, c in example for _ in range(d + c)]) == 32
    n = 11
    s = Fraction(1)
    steps = []
    for month, events, censored in example:
        if events:
            s *= Fraction(n - events, n)
            steps.append((month, n, s))
        n -= events + censored
    assert n == 0 and steps == [(2, 10, Fraction(4, 5)), (34, 2, Fraction(2, 5))]
