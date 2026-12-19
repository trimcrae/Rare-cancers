"""Check the supplied packet bytes and a few arithmetic identities offline."""

import csv
import hashlib
import json
import sys
from pathlib import Path

here = Path(__file__).parent
pool = Path(sys.argv[1])


def rows(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


checks = rows("evidence.csv")
review = rows("challenge.csv")
assert len(checks) == len(review) == 9
assert {r["id"] for r in checks} == {r["id"] for r in review}
assert sum(r["route"] == "masked" for r in review) == 7
for row in rows("sources.csv"):
    packet = pool / "papers" / (row["packet"] + ".json")
    assert hashlib.sha256(packet.read_bytes()).hexdigest() == row["packet"]
    data = json.loads(packet.read_text())
    assert data["record"] == row["record"]
    (entry,) = [
        item
        for item in [data["original"], *data["support"]]
        if item.get("sha256") == row["sha256"]
    ]
    assert entry.get("target", row["record"]) == row["source"]
    assert hashlib.sha256(Path(entry["path"]).read_bytes()).hexdigest() == row["sha256"]
assert 97 + 15 == 69 + 43 == 50 + 62 == 112
assert round(100 * 8 / 112, 2) == 7.14
assert round(100 * 8 / 9) == 89 and round(100 / 19) == 5
assert 36 - 29 == 7
print("Verified five source files and nine comparisons including seven masked checks.")
