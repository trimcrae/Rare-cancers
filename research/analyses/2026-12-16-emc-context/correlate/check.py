"""Fixed-score comparison sensitivity in IMMUNOSARC. No patient linkage."""

import hashlib
import json
import sys
from itertools import combinations
from math import erfc, sqrt
from pathlib import Path

# Approximate horizontal pixel positions, relative to column 335.
xpos = [
    261,
    270,
    290,
    293,
    304,
    315,
    332,
    336,
    345,
    412,
    532,
    560,
    700,
    706,
    805,
    827,
    848,
    1059,
    1129,
    1162,
    1180,
    1405,
]
# Ordered exits. r = lower, b = higher. Capitals denote right censoring.
A = list("bbrrr") + ["rr"] + list("rrrrrrrRbBbbBbBb")
B = list("rrbrr") + ["rb"] + list("brrrrrrBrBbrBbBb")
C = list("rrrrr") + ["rr"] + list("brrrrrrRrBbrBbBb")
panels = [A, B, C]


def lr(seq):
    n0 = sum(x.lower().count("r") for x in seq)
    n1 = sum(x.lower().count("b") for x in seq)
    o_e = v = 0
    for x in seq:
        n = n0 + n1
        k = x.count("r") + x.count("b")
        if n > 1:
            v += (k * n0 * n1 * (n - k)) / (n * n * (n - 1))
            o_e += x.count("r") - k * n0 / n
        n0 -= x.lower().count("r")
        n1 -= x.lower().count("b")
    return erfc(abs(o_e) / sqrt(2 * v))


def counts(seq, start=0):
    s = "".join(seq[start:]).lower()
    return s.count("r"), s.count("b")


def gap(seq):
    r, b = counts(seq)
    mr, mb = counts(seq, 10)
    return mb / b - mr / r


def omit(seq, drop):
    return [
        "".join(t for j, t in enumerate(group) if (i, j) not in drop)
        for i, group in enumerate(seq)
    ]


def count_check(seq, k):
    # Independent calculation from the four six-month cells alone.
    nr, nb = counts(seq)
    r, b = counts(seq, 10)
    possible = []
    for i in range(k + 1):
        j = k - i
        # Largest drop at fixed group sizes omits early lower and late higher.
        assert nr - r >= i and b >= j
        possible.append((b - j) / (nb - j) - r / (nr - i))
    return min(possible)


def analyze():
    assert (max(0, 3 + 3 - 4), min(3, 3)) == (2, 3)
    assert 25 * (481 - 2 - 38) / (999 - 38) > 11.4
    assert (706 + 4 - 78) * 6 / (465 - 78) < 10
    assert (805 - 4 - 78) * 6 / (465 - 78) > 11
    for s, n, p in zip(
        panels,
        [
            (13, 10, 4, 8, 0, 5, 0, 1),
            (13, 10, 5, 7, 1, 4, 0, 1),
            (16, 7, 6, 6, 1, 4, 0, 1),
        ],
        [0.0029, 0.0045, 0.0014],
        strict=True,
    ):
        assert sum((counts(s, i) for i in (0, 10, 17, 21)), ()) == n
        assert round(lr(s), 4) == p
        assert "".join(s[:10]).islower()
        entries = [(i, j) for i, w in enumerate(s) for j in range(len(w))]
        print("original, month 6 difference, P", gap(s), lr(s))
        for k in (1, 2, 3):
            alts = [omit(s, d) for d in combinations(entries, k)]
            assert min(map(gap, alts)) == count_check(s, k) > 0
            late = [omit(s, d) for d in combinations(entries[-8:], k)]
            print("minimum late gap", min(map(gap, late)))
            print(
                "omit",
                k,
                "overall minimum gap",
                round(min(map(gap, alts)), 5),
                "late P range",
                min(map(lr, late)),
                max(map(lr, late)),
            )
        for tie in (s[5], s[5][::-1]):
            ss = s[:5] + list(tie) + s[6:]
            assert abs(lr(ss) - p) < 0.0006
            late_split = [
                lr(omit(ss, d))
                for d in combinations([(i, 0) for i in range(len(ss) - 8, len(ss))], 3)
            ]
            print("split tie, dropping three late", min(late_split), max(late_split))


def rawcheck(root):
    import io

    import numpy as np
    import pymupdf
    from PIL import Image
    from scipy.stats import CensoredData, logrank

    for name, row in json.loads(
        Path(__file__).with_name("sources.json").read_text()
    ).items():
        if "sha256" in row:
            assert (
                hashlib.sha256((root / name).read_bytes()).hexdigest() == row["sha256"]
            ), name
    assert "1536P Biological processes" in (root / "cr21").read_text()
    assert json.loads((root / "sem").read_text())["abstract"] is None
    assert (
        json.loads((root / "openalex").read_text())["abstract_inverted_index"] is None
    )
    doc = pymupdf.open(root / "main.pdf")
    orig = pymupdf.open(root / "trial.pdf")

    def clean(d):
        return " ".join(
            " ".join(p.get_text() for p in d)
            .replace("\xad", "")
            .replace("\x07", "")
            .split()
        )

    assert "date of therapy onset" in clean(doc) and "date of enrollment" in clean(orig)
    assert "3 (8%) 0 (0%)" in clean([doc[44]]) and "3 (9%) 0 (0%)" in clean([doc[44]])
    pix = pymupdf.Pixmap(orig, orig[5].get_images()[1][0])
    bars = np.frombuffer(pix.samples, dtype=np.uint8).reshape(649, 1033, 3).astype(int)
    for y in [65, 112, 124, 183]:
        close = np.max(np.abs(bars[y, :500, :] - [47, 85, 151]), axis=1) < 19
        assert close[40:475].mean() > 0.97 and close[479]
    a = np.asarray(
        Image.open(io.BytesIO(doc.extract_image(doc[41].get_images()[0][0])["image"]))
    ).astype(int)
    assert a.shape == (4962, 3732, 3)
    for panel, s, y in zip("ABC", panels, [619, 2151, 3693], strict=True):

        def test(group, s=s):
            def ix(g):
                return [i for i, w in enumerate(s) for k in w if k == g]

            return CensoredData(uncensored=ix(group), right=ix(group.upper()))

        assert abs(logrank(test("r"), test("b")).pvalue - lr(s)) < 1e-10
        for group in "rb":
            survival = 1
            for i, (x, w) in enumerate(zip(xpos, s, strict=True)):
                if group not in w.lower():
                    continue
                at = counts(s, i)[int(group == "b")]
                new = survival * (1 - w.count(group) / at)
                ym = y + round(614 * (1 - (survival + new) / 2))
                part = a[ym - 5 : ym + 6, 335 + x - 3 : 335 + x + 4]
                color = part[:, :, 0] - part[:, :, 1]
                if group == "b":
                    color = -color
                assert color.max() > 20, (panel, i, x, ym, group, color.max())
                survival = new
    print("Recorded hashes, text, chart positions and SciPy checks passed.")


if __name__ == "__main__":
    analyze()
    if len(sys.argv) > 1:
        rawcheck(Path(sys.argv[1]))
