import csv
import hashlib
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
rows = list(csv.DictReader((here / "checks.csv").open()))
areas = list(csv.DictReader((here / "coverage.csv").open()))
assert len(rows) == len({r["id"] for r in rows}) == 37
assert all(r["root"] for r in rows)
assert len(areas) == 18
for key in {r["report"] for r in rows}:
    assert len({a["area"] for a in areas if a["record"] == key}) == 6
# Oliveira Table 2 cm and case IDs
size = [
    16,
    18,
    4,
    1.5,
    10,
    4.5,
    6,
    9,
    10,
    10,
    13.5,
    5,
    10,
    9,
    5,
    11,
    5,
    9,
    5.5,
    18.5,
    11,
    4,
    6.5,
]
equal = {i for i, x in enumerate(size, 1) if x == 10}
assert equal == {5, 9, 10, 13}
assert equal & {1, 2, 9, 10, 11} == {9, 10}
assert equal & {1, 2, 3, 6, 9, 10, 11, 13, 15, 16, 20} == {9, 10, 13}
assert [sum(x >= 10 for x in size), sum(x > 10 for x in size)] == [10, 6]
assert [round(100 * n / d) for n, d in [(27, 73), (19, 73), (40, 83), (35, 76)]] == [
    37,
    26,
    48,
    46,
]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for k, v in json.loads((here / "sources.json").read_text())["items"].items():
        b = (raw / k).read_bytes()
        assert len(b) == v["bytes"] and hashlib.sha256(b).hexdigest() == v["sha256"], k
    assert all(
        (raw / k).read_bytes().startswith(b"%PDF") for k in ["ec2", "a179", "mayo0"]
    )
    poster = json.loads((raw / "wa177").read_text())["abstract_inverted_index"]
    assert "painfree" in poster and "necrosis" in poster
print(
    len(rows), sorted(r["root"] for r in rows if r["status"] == "conflict_as_printed")
)
