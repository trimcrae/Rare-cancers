"""Independent AI read of PeerJ 14:e21497, Figures 3 and S3C, 16 Dec 2026.

python -B crosscheck.py [path_to_public_files]
Without files, stdlib only. With files, requires Pillow and openpyxl.
Only relative ranks, events and at-risk boundaries are needed.
"""

import hashlib
import math
import statistics
import sys
from pathlib import Path

# S3C left to right, score ranks 1 (lowest) through 12 (highest).
# Follow-up order read bottom to top in the middle scatter. Black = dead.
order = (10, 12, 11, 7, 6, 9, 5, 8, 4, 3, 2, 1)
deaths = {4, 8, 10, 11, 12}
poor = {6, 7, 9, 10, 11, 12}
high = set(range(7, 13))
assert sorted(order) == list(range(1, 13))
assert len(deaths & poor) == 3 and len(deaths & high) == 4


def check_group(group):
    # Numbers already followed to an event or censored BEFORE years 0, 4, 8, 12, 16.
    counts = [
        (len(set(order[i:]) & group), len(set(order[i:]) - group))
        for i in (0, 2, 6, 10, 11)
    ]
    expected = variance = 0
    for i, rank in enumerate(order):
        if rank in deaths:
            frac = len(set(order[i:]) & group) / (len(order) - i)
            expected += frac
            variance += frac * (1 - frac)
    p = math.erfc(abs(len(deaths & group) - expected) / math.sqrt(2 * variance))
    print("Counts group / other", counts, "log-rank P", round(p, 8))
    return counts, p


clinical, p = check_group(poor)
assert clinical == [(6, 6), (4, 6), (0, 6), (0, 2), (0, 1)] and round(p, 3) == 0.055
score, p = check_group(high)
assert score == [(6, 6), (4, 6), (1, 5), (0, 2), (0, 1)] and round(p, 4) == 0.0099
# Figure 3B assigns this high-score risk set to Low-risk, contrary to S3C and the prose.
pairs = [(r, s) for i, r in enumerate(order) if r in deaths for s in order[i + 1 :]]


def concordance(values):
    discord = [(r, s) for r, s in pairs if values[r - 1] <= values[s - 1]]
    print(
        "Concordant", len(pairs) - len(discord), "/", len(pairs), "discordant", discord
    )
    assert len(pairs) == 37 and discord == [(10, 12), (10, 11)]


concordance(range(1, 13))

if len(sys.argv) > 1:
    import openpyxl
    from PIL import Image

    source = Path(sys.argv[1])

    def original(name, sha):
        path = source / name
        assert hashlib.sha256(path.read_bytes()).hexdigest() == sha
        return path

    original(
        "article", "90901e6b35ac15de8c6b666d245a1d7fd18cef6376a85429e4a29a0d419feade"
    )
    original(
        "peerj-14-21497-g003.jpg",
        "dc92f56016a7ae0dbf0a77cb8a73412c0c2203cf2f62118ca6eacfb1ee5e47b4",
    )
    fig = original(
        "peerj-14-21497-s005.png",
        "ef2cb57ccd4d596a3fff5605a74823ec9fcf3a34b7da38c3a99504e8a2c37744",
    )
    a = Image.open(fig).convert("RGB")
    assert a.size == (1182, 990)
    for rank in range(1, 13):
        x = 768 + (rank - 1) * 29
        assert (a.getpixel((x, 530))[0] > 140) == (rank in high)
        assert (a.getpixel((x, 550))[0] < 100) == (rank in deaths)
        assert (a.getpixel((x, 565))[0] > 200) == (rank in poor)
    # Verify visual order from death markers against the original pixels.
    # y coordinates ascend down the image. First three events precede censoring.
    assert all(
        max(a.getpixel((x, y))) < 30
        for x, y in [(1033, 497), (1092, 490), (1062, 465), (975, 405), (858, 395)]
    )
    workbook = original(
        "peerj-14-21497-s009.xlsx",
        "20165fd3ff09ec2d5a24b3c20b78515f42a3309119f248ed055c7484deb45e75",
    )
    wb = openpyxl.load_workbook(workbook, read_only=True, data_only=True)
    sheet = wb.active.values
    header = next(sheet)
    weights = {"PXN": 1.16, "H1FX": 1.58, "TYMS": 1.0}
    cols = [
        header.index(f"Si{i:02d}") for i in (22, 1, 10, 20, 5, 15, 14, 9, 19, 2, 16, 17)
    ]
    genes = {row[0]: [row[i] for i in cols] for row in sheet if row[0] in weights}
    wb.close()
    assert genes.keys() == weights.keys()
    for mode in ("sample z", "population z", "unscaled"):
        scores = [0.0] * 12
        for gene, values in genes.items():
            scale = {
                "sample z": statistics.stdev(values),
                "population z": statistics.pstdev(values),
                "unscaled": 1.0,
            }[mode]
            for i, v in enumerate(values):
                scores[i] += weights[gene] * (v - statistics.mean(values)) / scale
        ranks = sorted(range(1, 13), key=lambda i: scores[i - 1])
        print(mode, "increasing ranks compared with S3C", ranks)
        assert ranks == [2, 1, 3, 5, 4, 6, 7, 8, 9, 10, 11, 12]
        assert {i + 1 for i, v in enumerate(scores) if v > 0} == high
        concordance(scores)
