"""Independent conditional reconstruction, DOI 10.7717/peerj.21497, Table S1.

Run python -B crosscheck.py [path_to_public_archive]
Requires SciPy, plus Pillow and NumPy for optional source checks. Uses only event
order and risk counts. Does not recover clinical attributes of individual patients.
Binary baseline covariate, no ties, no delayed entry, no missing data, unit
weights, univariate Cox with Jeffreys penalty and likelihood-ratio profiling.
This is independent arithmetic, not an execution of the authors' R code.
"""

import hashlib
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from itertools import product
from math import erfc, exp, isclose, log, sqrt
from pathlib import Path
from statistics import NormalDist

from scipy.optimize import brentq, minimize_scalar

# Figure S3C: ordered observations, 1 for a death. Table 1 gives four R0.
observed = (1, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0)
times = tuple(i for i, event in enumerate(observed) if event)
totals = tuple(len(observed) - i for i in times)
assert totals == (12, 11, 10, 5, 4)
printed = {
    "Metastasis": (5.28, 0.179, 1.71),
    "Margin status": (14.13, 0.021, 4.06),
}
z = NormalDist().inv_cdf(0.975)


def archive(root):
    import numpy as np
    from PIL import Image

    def checked(name, expected):
        path = root / name
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected
        return path

    article = ET.parse(
        checked(
            "PMC13374579",
            "90901e6b35ac15de8c6b666d245a1d7fd18cef6376a85429e4a29a0d419feade",
        )
    )
    body = " ".join(" ".join(article.getroot().itertext()).split())
    assert "zero survival events in the reference category" in body
    assert "positive surgical margins (R1/R2)" in body
    margins = [
        tuple("".join(cell.itertext()) for cell in row) for row in article.iter("tr")
    ]
    assert all(r in margins for r in [("R0", "4"), ("R1", "2"), ("R2", "6")])
    with zipfile.ZipFile(
        checked(
            "peerj-14-21497-s001.docx",
            "aa43464538b88350dd5967e6fe6b83220e5e257f403c36118e5a0a587561ddeb",
        )
    ) as src:
        doc = ET.fromstring(src.read("word/document.xml"))
    rows = [
        ["".join(cell.itertext()).strip() for cell in row.findall("{*}tc")]
        for row in doc.findall(".//{*}tr")
    ]
    for label, (hr, p, lo) in printed.items():
        assert [label, str(hr), f"{lo} - Inf", str(p), "Firth's Penalized"] in rows

    image = Image.open(
        checked(
            "peerj-14-21497-s005.png",
            "ef2cb57ccd4d596a3fff5605a74823ec9fcf3a34b7da38c3a99504e8a2c37744",
        )
    )
    rgb = np.asarray(image.convert("RGB"))
    # Larger y means shorter observation in the scatterplot. Read the
    # median dark-pixel height per column and the black death strip.
    for width in (1, 2):
        order = []
        for x in np.rint(768 + 29.5 * np.arange(12)).astype(int):
            intensity = rgb[290:500, x - width : x + width + 1].mean(axis=(1, 2))
            y = np.median(np.flatnonzero(intensity < 219))
            event = int(rgb[547, x, 0] < 140)
            order.append((y, event))
        assert tuple(d for _, d in sorted(order, reverse=True)) == observed
    print("Archive matches paper, group sizes, event sequence and Table S1.")


def fit(exposed, deaths):
    # Each untied death contributes log risk of the failing individual
    # minus log of the risk set's total weight. I is observed information.
    risk = tuple((a, n - a) for a, n in zip(exposed, totals))

    def moments(b):
        h = exp(b)
        q = [h * a / (h * a + r) for a, r in risk]
        v = [p * (1 - p) for p in q]
        info = sum(v)
        third = sum(t * (1 - 2 * p) for p, t in zip(q, v))
        return info, deaths - sum(q) + third / (2 * info)

    def profile(b):
        h = exp(b)
        return (
            deaths * b - sum(log(r + a * h) for a, r in risk) + 0.5 * log(moments(b)[0])
        )

    beta = brentq(lambda b: moments(b)[1], -20, 20)
    best = profile(beta)
    # With one coefficient, there is no nuisance parameter to optimize.
    # 2 * log likelihood drop has the usual chi-square(1) reference.
    p = erfc(sqrt(max(0.0, best - profile(0.0))))
    return beta, p, best, profile, 1 / sqrt(moments(beta)[0])


def bounds(beta, best, profile):
    def loss(b):
        return 2 * (best - profile(b)) - z**2

    return tuple(exp(brentq(loss, l, u)) for l, u in [(-25, beta), (beta, 25)])


def main():
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]))
    # Collapse 4,094 nonconstant assignments into equivalent likelihoods.
    # Also test departures from the reported zero reference deaths and
    # both directions of coding, retaining the full observed death order.
    counts = Counter(
        (tuple(sum(group[i:]) for i in times), sum(group[i] for i in times))
        for group in product((0, 1), repeat=len(observed))
        if 0 < sum(group) < len(observed)
    )
    sep = {k: n for k, n in counts.items() if k[1] == len(times)}
    assert len(counts) == 542 and sum(counts.values()) == 4094
    assert len(sep) == 19 and sum(sep.values()) == 127
    assert sum(n for (e, d), n in sep.items() if e[0] == 8) == 35
    print("Assignments / distinct patterns: 4094 / 542, separated 127 / 19.")
    fits = {key: fit(*key) for key in counts}
    for label, (hr, p, lower) in printed.items():
        hits = [
            key
            for key, (b, pv, *_) in fits.items()
            if round(exp(b), 2) == hr and round(pv, 3) == p
        ]
        assert len(hits) == 1
        exposed, deaths = hits[0]
        refs = tuple(n - a for n, a in zip(totals, exposed))
        assert deaths == 5
        assert refs == ((2, 2, 2, 2, 2) if label == "Metastasis" else (4, 4, 4, 3, 3))
        beta, pv, best, profile, se = fits[hits[0]]
        lo, hi = bounds(beta, best, profile)
        check = minimize_scalar(
            lambda b, profile=profile: -profile(b),
            bounds=(-10, 10),
            method="bounded",
            options={"xatol": 1e-10},
        )
        assert check.success and abs(check.x - beta) < 1e-6
        assert round(lo, 2) != lower and round(exp(lo), 2) == lower
        assert hi > log(sys.float_info.max)
        assert (lo <= 1 <= hi) == (pv >= 0.05)
        # Reversing the reference swaps and reciprocates interval limits.
        rb, rp, rbest, rprofile, _ = fits[(refs, 0)]
        rl, rh = bounds(rb, rbest, rprofile)
        assert all(
            isclose(a, b, abs_tol=1e-9)
            for a, b in [(rb, -beta), (rp, pv), (rl, 1 / hi), (rh, 1 / lo)]
        )
        print(label, "zero-death counts", refs, "assignments", counts[hits[0]])
        print(f"  HR {exp(beta):.8f} p {pv:.8f} profile CI {lo:.8f} to {hi:.8f}")
        print(
            f"  exp(HR-scale limits) {exp(lo):.8f} to overflow, "
            f"exp cutoff {log(sys.float_info.max):.8f}"
        )
        print(f"  inverse HR {exp(rb):.8f} p {rp:.8f} CI {rl:.8f} to {rh:.8f}")
        print(
            f"  Wald via unpenalized information at Firth estimate: "
            f"CI {exp(beta - z * se):.8f} to {exp(beta + z * se):.8f}, "
            f"p {erfc(abs(beta) / (sqrt(2) * se)):.8f}"
        )
        assert round(exp(beta - z * se), 2) != lower


if __name__ == "__main__":
    main()
