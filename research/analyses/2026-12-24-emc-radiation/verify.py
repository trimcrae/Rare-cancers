"""Replay packet 82 arithmetic and optionally verify the exact published inputs."""

import argparse
import csv
import hashlib
import math
import zipfile
from fractions import Fraction
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
DIGESTS = {
    "paper": "5d5dc942d0779554aa141dac409095ec8485b08f7700519fcb5cd407ebc13374",
    "methods": "c6747c52cc16cd184f72b8dfcbee80ac280dfd63f9d5f1085625f19b6aca7f0f",
    "tables": "9f57cdaa22eb21dbdb45724814a981b96ba6b2088cb8d5353ad78b818077c95f",
    "guideline": "e779700ef4ff51c43737b44622f429212d9443c9708158a7bb75d150ae0bd062",
}


def drilon():
    """Local events in combined (9 of 22) and surgery-only (18 of 51) groups."""
    treated, total, events = 22, 73, 27
    weights = [
        math.comb(events, k) * math.comb(total - events, treated - k)
        for k in range(treated + 1)
    ]
    assert sum(weights) == math.comb(total, treated)
    return float(Fraction(sum(w for w in weights if w <= weights[9]), sum(weights)))


def verify_counts():
    # Callegaro Table 1 rows in print order, then Supplementary Table 1.
    histology = (478, 197, 510, 201, 448, 288, 802, 73, 755)
    total = sum(histology)
    assert total == 3752 == 2239 + 1513 == 641 + 3111
    assert round(100 * histology[-1] / total, 1) == 20.1
    assert round(100 * 2239 / total, 1) == 59.7
    assert 337 + 249 + 11 == 597  # tenths of percentage points, reported
    assert 553 * 2 == 1106  # CTx matching
    assert 740 - 686 == 643 - 589 == 54  # CTx survival, tenths of points
    assert 428 + 121 == 549  # Haas
    assert 23 + 10 == 33 and 33 + 8 == 41  # Bishop
    assert round(drilon(), 3) == 0.792
    print(f"Histology total {total}, received RT {2239 / total:.2%}, Other {755 / total:.2%}")
    print(f"Drilon crude recurrence {9/22:.2%} vs {18/51:.2%}, two-sided Fisher P={drilon():.5f}")
    with (HERE / "evidence.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert [r["id"] for r in rows] == [f"rt82-{i:02}" for i in range(1, 11)]
    assert rows[7]["root"] == "jseries-esmo-rt" and rows[7]["record"] == "PMID:34303806"
    assert all(r["record"] == "PMID:30384013" for r in rows[:7])
    print("Ten checks linked. Model coefficients and survival curves are published estimates.")


def verify_version(role, path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGESTS[role]:
        raise ValueError(f"Different file for {role}. Compare versions before reuse.")
    if role in ("methods", "tables"):
        with zipfile.ZipFile(path) as archive:
            root = ElementTree.fromstring(archive.read("word/document.xml"))
            text = "".join(node.text or "" for node in root.iter() if node.tag.endswith("}t"))
            media = [name for name in archive.namelist() if name.startswith("word/media/")]
            if role == "methods":
                assert "nine categories" in text and "myxoid liposarcoma" in text
            else:
                assert len(media) == 2 and all(name.endswith(".emf") for name in media)
                assert "Supplementary Figure 1" in text and "radiotherapy (B)" in text
    print(f"Matched {role} edition.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in DIGESTS:
        parser.add_argument("--" + name, type=Path)
    paths = parser.parse_args()
    verify_counts()
    for key, value in vars(paths).items():
        if value:
            verify_version(key, value)
