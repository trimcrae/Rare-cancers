"""Check a conditional upper bound and two common endpoint definitions."""

import csv
from fractions import Fraction
from pathlib import Path

with Path(__file__).with_name("clinical.csv").open() as f:
    cases = list(csv.DictReader(f))
for deaths in [{"DOD"}, {"DOD", "DOOC"}]:
    n = len(cases)
    s = Fraction(1)
    count = 0
    for time in sorted(
        {int(c["followup_months"]) for c in cases if int(c["followup_months"]) <= 60}
    ):
        group = [c for c in cases if int(c["followup_months"]) == time]
        d = sum(c["status"] in deaths for c in group)
        count += d
        s *= Fraction(n - d, n)
        n -= len(group)
    cap = Fraction(len(cases) - count, len(cases))
    assert count == 1 + len(deaths)
    assert s <= cap < Fraction(8205, 10000)
    print(
        "Death codes",
        sorted(deaths),
        "five-year KM and upper limit on the table clock",
        float(s),
        float(cap),
    )
