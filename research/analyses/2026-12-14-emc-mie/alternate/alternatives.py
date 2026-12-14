"""Feasibility of alternative survival estimates. Python 3.9+. No network."""

import hashlib
import json
import sys
from fractions import Fraction
from functools import lru_cache
from math import exp, isclose
from pathlib import Path


# Integer people, no late entry. All nonempty combinations of deaths and
# withdrawals in a completed interval. One withdrawal-only interval at a time
# suffices because all such intervals have survival factor one.
@lru_cache(None)
def actuarial(n):
    if not n:
        return {Fraction(1)}
    values = actuarial(n - 1).copy()
    for deaths in range(1, n + 1):
        for withdrawn in range(n - deaths + 1):
            f = 1 - Fraction(2 * deaths, 2 * n - withdrawn)
            values.update(f * s for s in actuarial(n - deaths - withdrawn))
    return values


# All event sequences for a cumulative hazard, including ties. Withdrawals
# between events are represented by transitions to the next smaller risk set.
@lru_cache(None)
def hazards(n):
    if not n:
        return {Fraction(0)}
    values = hazards(n - 1).copy()
    for deaths in range(1, n + 1):
        values.update(Fraction(deaths, n) + h for h in hazards(n - deaths))
    return values


def gap(values):
    target = Fraction("0.821")
    assert all(abs(x - target) > Fraction("0.0005") for x in values)
    lo = max(x for x in values if x < target)
    hi = min(x for x in values if x > target)
    print(
        len(values),
        "distinct values, adjacent percentages",
        float(lo * 100),
        float(hi * 100),
    )
    return lo, hi


life = actuarial(11)
assert len(life) == 7480
assert gap(life) == (Fraction(9, 11), Fraction(5, 6))
h = hazards(11)
assert len(h) == 7188
lo, hi = gap({exp(-float(a)) for a in h})
assert isclose(lo, exp(-2 / 10))
assert isclose(hi, exp(-1 / 11 - 1 / 10))

# Deliberately artificial counterexample. At a midpoint, *linear*
# interpolation no longer has to equal a tabulated survival estimate.
r, s = 11, Fraction(1)
curve = []
for d, w in [(0, 2), (1, 0), (1, 3)]:
    s *= 1 - Fraction(2 * d, 2 * r - w)
    curve.append(s)
    r -= d + w
assert curve == [1, Fraction(8, 9), Fraction(8, 9) * Fraction(11, 13)]
midpoint = (curve[1] + curve[2]) / 2
assert midpoint == Fraction(32, 39)
assert Fraction("0.8205") < midpoint < Fraction("0.8215")

sources = json.loads(Path(__file__).with_name("sources.json").read_text())
assert len({s["id"] for s in sources}) == len(sources) == 7
if sys.argv[1:]:
    for rec in sources:
        candidates = [Path(folder) / rec["id"] for folder in sys.argv[1:]]
        data = next(p for p in candidates if p.is_file()).read_bytes()
        assert hashlib.sha256(data).hexdigest() == rec["sha256"]
        if rec["id"] == "k2011":
            for fragment in [
                "骨外性粘液型軟骨肉腫11例",
                "5年累積生存率は82.1%",
                "初診時に肺転移を生じていた1例を除く5年無病生存率",
            ]:
                assert fragment.encode() in data
        elif rec["id"] == "life_code":
            assert b"Yj <- Ypj - nlost/2" in data and b"cumprod(1 - nevent/Yj)" in data
        elif rec["id"] == "ja":
            article = json.loads(data)["data"]
            assert (article["first_page"], article["last_page"]) == ("513", "516")
print("Checks passed. Cached source verification:", bool(sys.argv[1:]))
