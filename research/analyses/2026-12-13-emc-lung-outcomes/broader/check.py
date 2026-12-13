"""Offline checks of coverage and the anonymous apatinib linkage argument."""

import argparse
import csv
import hashlib
import json
from collections import Counter
from itertools import permutations
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRIOR = "2026-12-13-emc-validation"
EXCLUDED = {"JP", "CAB", "IM1", "SOR", "LI", "GOU", "POL"}


def records(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(root):
    previous = root / "analyses" / PRIOR
    sources = json.loads((HERE / "sources.json").read_text())
    entries = records(HERE / "evidence.csv")
    frame = records(previous / "outcomes.csv")
    index = {item["id"]: item for item in frame}
    assert len(index) == len(frame) == 34
    ids = {r["id"] for r in entries}
    assert ids == index.keys() - EXCLUDED and len(entries) == len(ids) == 27
    assert ids <= sources.keys()
    for r in entries:
        prior = index[r["id"]]
        assert r["study"] == prior["trial"] and r["source"] == prior["source"]
        assert all(r.values())
    counts = Counter(r["classification"] for r in entries)
    print("Checked 27 source entries", dict(counts))

    transcription = (
        root / "literature/emc-census-2026-09-12/apatinib-2020-extraction.json"
    )
    plotted = previous / "letters/measurements.csv"
    for path, key in ((transcription, "APArows"), (plotted, "APAbars")):
        assert hashlib.sha256(path.read_bytes()).hexdigest() == sources[key]["sha256"]
    doc = json.loads(transcription.read_text())
    headings = doc["appendix_header"]
    assert "4=myxoid" in headings[1] and "pulmonary only=0" in headings[5]
    assert "both of them=2" in headings[5] and headings[10] == "best overall response"
    table = doc["appendix_rows"]
    bars = records(plotted)
    assert len(table) == len(bars) == 33
    assert Counter(r[5].strip() for r in table) == {"0": 9, "1": 4, "2": 20}
    emc = [r for r in table if r[1].strip() == "4"]
    sites = [r[5].strip() for r in emc]
    assert Counter(sites) == {"0": 1, "2": 2}
    assert Counter(r[10].strip() for r in emc) == {"PR": 2, "SD": 1}
    changes = [float(r["change_percent"]) for r in bars if r["legend"] == "myxoid"]
    assert len(changes) == len(sites) == 3
    # Assign once per distinct row, ignoring disputed response labels.
    possible = [p[sites.index("0")] for p in permutations(changes)]
    assert len(possible) == 6 and all(x < 0 for x in possible)
    assert sum(x <= -30 for x in possible) == 2
    print("Possible lung-only plotted changes (%)", sorted(set(possible)))
    print("Decrease in 6 of 6 assignments. At least 30% decrease in 2 of 6.")
    print("These are logical possibilities, not probabilities.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--research", type=Path, default=HERE.parents[2])
    check(parser.parse_args().research)
