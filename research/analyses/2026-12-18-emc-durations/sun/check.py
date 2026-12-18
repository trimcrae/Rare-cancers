"""Offline. Supply the raw directory to verify archived sources."""

import csv
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from itertools import combinations
from pathlib import Path

base = Path(__file__).resolve().parent


def read(name):
    with (base / name).open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    assert all(None not in row and all(row.values()) for row in rows)
    return rows


checks = read("checks.csv")
assert [r["id"] for r in checks] == [f"sun-{i:02}" for i in range(1, 7)]
assert len(read("coverage.csv")) == 7
responders = list(combinations(range(10), 6))
assert {sum(i < 8 for i in r) for r in responders} == {4, 5, 6}
assert all(min(r) < 5 <= max(r) for r in responders)
# After three non-PR progression stops, place six PR among five ongoing
# and three toxicity stops, allowing two remaining stable cases anywhere.
pairs = {
    (sum(i < 5 for i in r), sum(i >= 5 for i in r)) for r in combinations(range(8), 6)
}
assert pairs == {(5, 1), (4, 2), (3, 3)}
rows = json.loads((base / "sources.json").read_text())
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for r in rows:
        if "key" in r:
            assert (
                hashlib.sha256((raw / r["key"]).read_bytes()).hexdigest() == r["sha256"]
            )
    for key in ["notice2", "sunno", "cremnotice"]:
        assert json.loads((raw / key).read_text())["message"]["total-results"] == 0
    idx = json.loads((raw / "addas").read_text())["abstract_inverted_index"]
    tokens = sorted((p, w) for w, places in idx.items() for p in places)
    assert [p for p, w in tokens] == list(range(379))
    text = " ".join(w for p, w in tokens)
    for phrase in [
        "toxicity: 3",
        "5 pts are currently on therapy",
        "6 PR, 3 SD, 2 PD",
        "after an initial SD",
        "prolonged progression-free intervals",
    ]:
        assert phrase in text
    for key, phrase in [
        ("PMC10565213", "durable, partial responses to sunitinib"),
        ("PMC3534218", "11 and 8 months from baseline"),
        ("sunmed", "Eight of 10 patients are still on therapy"),
    ]:
        assert phrase in " ".join(ET.parse(raw / key).getroot().itertext())
    assert "only RET" in (raw / "1139oai_dc").read_text()
print("Six checks, three partial reports. Conditional bounds reproduced.")
