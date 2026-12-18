"""Sensitivity checks, using printed aggregate data only."""

import csv
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

base = Path(__file__).resolve().parent

# Table II row order. KM at five, ten years. Test feasibility separately
# per row, allowing any censoring order and up to eight deaths.
survival = [
    (23, 86.9, 63.4),
    (12, 100, 85.7),
    (25, 96.0, 71.0),
    (10, 80.0, 80.0),
    (28, 100, 75),
    (7, 89.2, 71.0),
    (15, 100, 85.7),
    (20, 84.7, 61.7),
    (9, 100, 85.7),
    (26, 88.2, 64.3),
    (10, 80, 80),
    (25, 95.8, 61.3),
    (10, 90.0, 64.2),
    (25, 91.8, 80.3),
    (27, 96.1, 73.2),
    (8, 75.0, 75.0),
    (3, 100, 33.0),
    (32, 90.5, 82.9),
    (17, 88.2, 58.8),
    (18, 94.4, 94.4),
    (35, 91.3, 71.2),
]


def feasible(n, five, ten, margin):
    def steps(limit, value, target, deaths):
        if target - margin <= value <= target + margin:
            yield limit, value, deaths
        if deaths == 8:
            return
        for risk in range(limit, 1, -1):
            updated = value * (risk - 1) / risk
            if updated < target - margin:
                break
            yield from steps(risk - 1, updated, target, deaths + 1)

    return sorted(
        {
            (d, e)
            for r, s, d in steps(n, 100, five, 0)
            for _, _, e in steps(r, s, ten, d)
        }
    )


# Table III cells in factor order. Candidate correction 18 vs 8 for high grade.
cells = [
    (7, 16, 3, 9),
    (6, 19, 4, 6),
    (9, 19, 1, 6),
    (2, 13, 8, 12),
    (2, 7, 8, 18),
    (3, 7, 7, 18),
    (8, 19, 2, 6),
    (2, 1, 8, 24),
    (10, 7, 0, 18),
]


def pearson(a, b, c, d):
    x = (a + b + c + d) * (a * d - b * c) ** 2 / ((a + b) * (c + d) * (a + c) * (b + d))
    return math.erfc(math.sqrt(x / 2))


def failures(tolerance):
    return [i for i, row in enumerate(survival, 1) if not feasible(*row, tolerance)]


assert failures(0.0500001) == [1, 6, 8, 13, 15, 17]
assert failures(0.1000001) == [6, 17]
assert feasible(28, 89.2, 71.0, 0.100001) and feasible(7, 100, 75.0, 0.100001)
assert feasible(3, 100, 33.0, 0.5) and 600 / 7 < 89.2
assert [round(100 * n / 35, 1) for n in [3, 32, 18, 17, 27, 8, 15, 20]] == [
    8.6,
    91.4,
    51.4,
    48.6,
    77.1,
    22.9,
    42.9,
    57.1,
]
assert 26 - 8 == 25 - 7 == 18 and 8 + 8 != 26
for (a, b, c, d), j, p in zip(
    cells,
    [0, 2, 4, 6, 8, 10, 14, 16, 18],
    [0.73, 0.34, 0.34, 0.08, 0.62, 0.90, 0.79, 0.12, 0.0001],
):
    assert (a + c, b + d) == (10, 25)
    assert (a + b, c + d) == (survival[j][0], survival[j + 1][0])
    assert abs(pearson(a, b, c, d) - p) < (0.01 if j != 18 else 0.00005)
weights = [math.comb(17, k) * math.comb(18, 10 - k) for k in range(11)]
exact = sum(w for w in weights if w <= weights[-1]) / sum(weights)
assert round(exact, 6) == 0.000106 and round(pearson(*cells[-1]), 6) == 0.000118
assert (
    [7 - k for k in range(7)] == list(range(7, 0, -1)) and 10 - 2 == 8 and 25 - 6 == 19
)

checks = list(csv.DictReader((base / "checks.csv").open()))
coverage = list(csv.DictReader((base / "coverage.csv").open()))
assert [x["id"] for x in checks] == [f"prior35-{i:02}" for i in range(1, 25)]
assert [x["domain"] for x in checks if x["status"] == "conflict_as_printed"] == [
    "Recurrence",
    "Grade",
    "Site survival",
]
assert {x["area"] for x in coverage} == {
    "text",
    "tables",
    "figures",
    "supplements",
    "linked sources",
    "results",
}
sources = json.loads((base / "sources.json").read_text())["items"]
assert sources["pdf116"]["doi"] == "10.21873/anticanres.14039"
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, m in sources.items():
        data = (raw / k).read_bytes() if m["bytes"] else b""
        assert (
            len(data) == m["bytes"] and hashlib.sha256(data).hexdigest() == m["sha256"]
        ), k
    pdf = subprocess.check_output(
        ["pdftotext", "-layout", str(raw / "pdf116"), "-"], text=True
    )
    clean = " ".join(pdf.split())
    for x in [
        "Trunk 7 (20.0%) 89.2% 71.0%",
        "3 (9.3%)",
        "3 (8.5%)",
        "8 (%) 8 (51.4%)",
        "10 (28.6%) 7 (20.0%) 0.0001",
    ]:
        assert x in clean, x
print("Verified Minami tables, risk set sensitivity, checks and coverage.")
