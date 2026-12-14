"""Check all IMMUNOSARC I phase II bars. Requires PyMuPDF and NumPy with the public PDF."""

import argparse
import hashlib
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

import numpy as np
import pymupdf

HERE = Path(__file__).resolve().parent
LABELS = ["UPS", "EMC", "ASPS", "SFT", "ES", "CCS", "SS", "ANG"]


def scan(a, x, tol):
    colors = a[436:570:19, 779].copy()
    assert tuple(colors[1]) == (47, 85, 151)
    # The angiosarcoma bars use a brighter red than their key.
    assert tuple(colors[7]) == (192, 0, 0)
    colors[7] = (255, 0, 0)
    dist = np.max(np.abs(a[:605, x, None, :] - colors), axis=2)
    y = np.flatnonzero(dist.min(axis=1) <= tol)
    rows = []
    for ys in np.split(y, np.where(np.diff(y) > 1)[0] + 1):
        center = int(np.round(np.mean(ys)))
        c = dist[center].argmin()
        d = np.median(
            np.max(np.abs(a[center - 3 : center + 4, :, :] - colors[c]), axis=2), axis=0
        )
        # Exclude the key at lower right.
        xx = np.flatnonzero(d[: (730 if center > 425 else 995)] <= tol)
        k = int(xx[-1])
        right = a[center - 4 : center + 5, k + 1 : k + 40]
        arrow = int((right.max(axis=2) < 60).sum()) > 65
        star = (
            int(((right[:, :, 2] - right[:, :, 0] > 50) & (right[:, :, 1] < 140)).sum())
            > 12
        )
        rows.append((LABELS[c], center, k, arrow, star))
    return rows


def check(rows):
    assert len(rows) == 49
    assert Counter(r[0] for r in rows) == {
        "UPS": 6,
        "EMC": 4,
        "ASPS": 4,
        "SFT": 7,
        "ES": 7,
        "CCS": 7,
        "SS": 9,
        "ANG": 5,
    }
    assert Counter(r[0] for r in rows if r[4]) == {
        "ANG": 2,
        "SS": 1,
        "ASPS": 2,
        "EMC": 1,
    }
    assert sum(r[3] for r in rows) == 12
    emc = [r for r in rows if r[0] == "EMC"]
    assert [r[3:] for r in emc] == [
        (True, False),
        (True, False),
        (False, True),
        (True, False),
    ]
    assert all(25 * (r[2] - 2 - 38) / (999 - 38) > 11 for r in emc)
    return emc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf", type=Path)
    args = ap.parse_args()
    meta = json.loads((HERE / "sources.json").read_text())["imm"]
    b = args.pdf.read_bytes()
    assert hashlib.sha256(b).hexdigest() == next(
        v["sha256"] for v in meta if v["name"] == "s3main"
    )
    with pymupdf.open(stream=b, filetype="pdf") as d:
        page = d[5]
        p = pymupdf.Pixmap(d, page.get_images()[1][0])
        a = np.frombuffer(p.samples, dtype=np.uint8).reshape(649, 1033, 3).astype(int)
        for x in [40, 42, 44, 46]:
            for tol in [9, 15, 21]:
                check(scan(a, x, tol))
        rows = scan(a, 42, 15)
        for label, y, k, arrow, star in check(rows):
            print(
                label, y, k, round((k - 36) * 25 / 961, 2), "arrow", arrow, "star", star
            )
        print("12 plot checks passed")
        # Sensitivity: estimate central PFS at six months assuming arrows indicate censoring.
        # Avoid overinterpreting one bar close to the boundary.
        for jitter in (-3, 0, 3):
            risk = len(rows)
            survival = Fraction(1, 1)
            for _, _, k, arrow, _ in sorted(rows, key=lambda r: r[2]):
                if (k + jitter - 36) * 25 / 961 >= 6:
                    break
                if not arrow:
                    survival *= Fraction(risk - 1, risk)
                risk -= 1
            print(
                "shift",
                jitter,
                "remaining",
                risk,
                "survival",
                round(float(survival), 4),
            )


if __name__ == "__main__":
    main()
