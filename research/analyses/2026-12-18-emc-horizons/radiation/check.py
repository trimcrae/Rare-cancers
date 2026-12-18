"""Run offline with optional cached response directory as first argument."""

import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
with (here / "checks.csv").open() as f:
    checks = list(csv.DictReader(f))
with (here / "coverage.csv").open() as f:
    coverage = list(csv.DictReader(f))
assert [c["id"] for c in checks] == [f"rt29-{i:02}" for i in range(1, 18)]
assert {c["report"] for c in checks} == {"10.1016/s0167-8140(22)02307-6"}
assert len({(c["record"], c["area"]) for c in coverage}) == len(coverage) == 18
assert [c["id"] for c in checks if c["status"] == "conflict_as_printed"] == ["rt29-16"]
assert 45 + 33 == 78
assert [round(n * 100 / 78) for n in (61, 71, 45, 33)] == [78, 91, 58, 42]
assert 18 / 45 == 0.4 and [n for n in range(18, 46) if round(1800 / n, 1) == 54.5] == [
    33
]
# Approximate grid readings on hi5, offsets from crop x=275, y=1030.
assert [round(100 * (442 - y) / (442 - 47)) for y in (102, 173)] == [86, 68]
assert [round(100 * (1007 - y) / (1007 - 641)) for y in (830, 797)] == [48, 57]
assert [round((x - 108) * 5 / (335 - 108)) for x in (635, 511)] == [12, 9]


# Chi-square tails by incomplete gamma recurrence from shape 1 or 1/2.
def tail(stat, df):
    x = stat / 2
    a = 0.5 if df % 2 else 1
    p = math.erfc(math.sqrt(x)) if a == 0.5 else math.exp(-x)
    while a < df / 2:
        p += math.exp(-x) * x**a / math.gamma(a + 1)
        a += 1
    return p


assert max(tail(46.64, 6), tail(48.39, 7)) < 1e-6


def z(hr, lo, hi):
    return abs(math.log(hr)) * 3.92 / math.log(hi / lo)


lo = 0.0749**2 / 0.369
assert round(lo, 2) == 0.02 and z(0.0749, lo, 0.369) > 2.576
assert round(math.erfc(z(0.37, 0.15, 0.93) / math.sqrt(2)), 3) == 0.033
assert z(0.365, 0.155, 0.925) < 2.22
items = json.loads((here / "sources.json").read_text())["items"]
if len(sys.argv) > 1:
    cache = Path(sys.argv[1])
    for name, item in items.items():
        data = (cache / name).read_bytes()
        assert (
            len(data) == item["bytes"]
            and hashlib.sha256(data).hexdigest() == item["sha256"]
        )
    text = (cache / "p136").read_text()
    for phrase in [
        "18 (54.5%)",
        "86%",
        "68%",
        "lower recurrence free survival",
        "HR 0.37",
        "HR 0.07",
    ]:
        assert phrase in text
    paper = (cache / "bishop").read_text()
    assert "5-year 100% vs. 75%; 10-year 100% vs. 63%" in paper
    names = re.findall(r'<meta name="citation_author" content="([^"]+)"', paper)
    assert [n.split()[-1] for n in names if "Patel" not in n] == [
        n["family"]
        for n in json.loads((cache / "cr1").read_text())["message"]["author"]
    ]
print("Verified 17 ESTRO checks and coverage for three reports.")
