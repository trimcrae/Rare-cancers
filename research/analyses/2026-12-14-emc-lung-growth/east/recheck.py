"""Check transcribed counts and compare with the Japanese publication overview."""

import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from decimal import Decimal
from pathlib import Path

BASE = Path(__file__).resolve().parent
LABELS = ("CDF", "NED", "AWD", "DOD", "DOOC")
SUMMARY = (4, 3, 2, 3, 1)


def counts():
    with (BASE / "clinical.csv").open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert [int(r["case"]) for r in rows] == list(range(1, 12))
    totals = Counter(row["status"] for row in rows)
    got = tuple(totals[k] for k in LABELS)
    assert sum(got) == len(rows) == 11
    assert [r["case"] for r in rows if r["status"] == "NED"] == ["2"]
    assert sum(int(r["local_recurrence"]) for r in rows) == 3
    assert sum(r["metastasis"] != "none" for r in rows) == 5
    assert sum(int(r["followup_months"]) for r in rows) == 555
    pulmonary = [row for row in rows if "lung" in row["metastasis"]]
    assert [r["case"] for r in pulmonary] == ["2", "3", "8", "11"]
    assert Counter(r["status"] for r in pulmonary) == {"NED": 1, "DOD": 1, "AWD": 2}
    assert tuple(a - b for a, b in zip(SUMMARY, got, strict=True)) == (0, 2, 0, 0, 0)
    print(
        "Table 1", LABELS, got, sum(got), "versus web overview", SUMMARY, sum(SUMMARY)
    )
    # Right middle lung field, radiographs. Rounding sensitivity is hypothetical.
    assert 12 * (1992 - 1987) + 7 - 3 == 64
    for early, late in ((35, 40), (35.5, 35), (34.5, 45)):
        print(f"{early} to {late} mm, apparent change {100 * (late / early - 1):.2f}%")
    assert Decimal("1.60") - Decimal("0.76") == Decimal("0.84")
    assert Decimal("1.30") - Decimal("0.60") == Decimal("0.70")


def verify(folder):
    receipts = json.loads((BASE / "sources.json").read_text(encoding="utf-8"))
    for key in ("k2011first", "j11", "j21", "j3", "case20"):
        assert (
            hashlib.sha256((folder / key).read_bytes()).hexdigest()
            == receipts[key]["sha256"]
        )
    # The portal markup is dynamic. Check the figures in its Japanese summary.
    page = (folder / "k2011").read_text(encoding="utf-8")
    block = page.split("腫瘍学的転帰は", 1)[1].split("で、5年", 1)[0]
    fields = re.findall(r"([a-zA-Z ]+)が(\d+)例", block)
    assert [k.strip().lower() for k, v in fields] == [
        "continuous disease free",
        "no evidence of disease",
        "alive with disease",
        "died of disease",
        "died of other cause",
    ]
    assert tuple(int(v) for k, v in fields) == SUMMARY
    assert "骨外性粘液型軟骨肉腫11例" in page
    print(
        "Five source hashes and the summary figures checked. Table transcription requires visual review."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?")
    args = parser.parse_args()
    counts()
    if args.folder:
        verify(args.folder)
