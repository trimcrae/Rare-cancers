"""Conditional replay from Figure S3C. No participant file or fitted object."""

import csv
import hashlib
import itertools
import json
import math
import statistics
import sys
import tarfile
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

N = (12, 11, 10, 5, 4)
Z = statistics.NormalDist().inv_cdf(0.975)
ROOT = Path(__file__).resolve().parent
FILES = json.loads((ROOT / "sources.json").read_text())["files"]


def root(f, lo, hi):
    """Invert a bracketed continuous function in either direction."""
    val = f(lo)
    assert val * f(hi) < 0
    for _ in range(70):
        mid = (lo + hi) / 2
        if f(mid) * val > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def likelihood(b, counts, deaths=5, penalty=0.5):
    """counts = numbers in reference just before each event, deaths in other group."""
    total, expected, info, third = 0, 0, 0, 0
    for n, r in zip(N, counts, strict=True):
        a = (n - r) * math.exp(b)
        p = a / (r + a)
        v = p * (1 - p)
        expected += p
        total += math.log(r + a)
        info += v
        third += v * (1 - 2 * p)
    ll = deaths * b - total + penalty * math.log(info)
    return ll, deaths - expected + penalty * third / info, info


def fit(r):
    def score(b):
        return likelihood(b, r)[1]

    # Check for additional turning points over the search range.
    signs = [score(i / 20) > 0 for i in range(-240, 241)]
    assert signs == sorted(signs, reverse=True)
    b = root(score, -12, 12)
    ll = likelihood(b, r)[0]

    def edge(t):
        return 2 * (ll - likelihood(t, r)[0]) - Z**2

    low, high = root(edge, -12, b), root(edge, b, 12)
    p = math.erfc(math.sqrt(ll - likelihood(0, r)[0]))
    assert abs(score(b)) < 1e-10 and max(abs(edge(t)) for t in (low, high)) < 1e-10
    return math.exp(b), p, math.exp(low), math.exp(high)


def controls():
    """Could ordinary binary Cox models give S1's other rows? No linked assignments."""
    patterns = set()
    for reference in itertools.product((0, 1), repeat=12):
        if sum(reference) in (0, 12):
            continue
        deaths = sum(1 - reference[12 - n] for n in N)
        risk = tuple(sum(reference[-n:]) for n in N)
        patterns.add((risk, deaths))
    target = {
        "FISH": (0.84, 0.14, 5.19, 0.85),
        "Cellularity": (10.23, 0.88, 119.42, 0.064),
        "Location": (2.31, 0.35, 15.49, 0.387),
        "Ethnicity": (2.31, 0.25, 21.17, 0.459),
        "Block age": (0.79, 0.13, 4.85, 0.799),
    }
    hits = {key: [] for key in target}
    for ref, d in sorted(patterns):

        def model(x, ref=ref, d=d):
            return likelihood(x, ref, d, 0)

        if not model(-12)[1] > 0 > model(12)[1]:
            continue
        b = root(lambda x: model(x)[1], -12, 12)
        se = model(b)[2] ** -0.5
        hr, lo, hi = [round(math.exp(x), 2) for x in (b, b - Z * se, b + Z * se)]
        for key, val in target.items():
            p = round(math.erfc(abs(b / se) / math.sqrt(2)), 2 if key == "FISH" else 3)
            if (hr, lo, hi, p) == val:
                hits[key].append((ref, d))
    assert all(hits.values())
    assert ((4, 3, 3, 2, 2), 3) in hits["FISH"]
    print("Ordinary Cox controls compatible with some binary coding:", ", ".join(hits))


def check():
    # One reference label per censored observation, none at the five deaths.
    # Four censors occur after death 3 but before death 4, three after death 5.
    rows = {}
    for flags in itertools.product((0, 1), repeat=7):
        a, b = sum(flags), sum(flags[4:])
        if a:
            rows[(a, b)] = (a, a, a, b, b)
    assert len(rows) == 19
    fits = {k: fit(r) for k, r in rows.items()}

    controls()
    for label, hr, pvalue, printed, expected in (
        ("Metastasis", 5.28, 0.179, 1.71, (2, 2)),
        ("Margins", 14.13, 0.021, 4.06, (4, 3)),
    ):
        hits = [
            k
            for k, (h, p, _, _) in fits.items()
            if round(h, 2) == hr and round(p, 3) == pvalue
        ]
        assert hits == [expected]
        h, p, low, high = fits[expected]
        assert (low < 1) == (p > 0.05)
        assert round(math.exp(low), 2) == printed and high > math.log(
            sys.float_info.max
        )
        print(
            label,
            rows[expected],
            f"HR {h:.6f}, p {p:.7f}, CI {low:.6f} to {high:.6f}, exp again {math.exp(low):.5f} to overflow",
        )
    with (ROOT / "checks.csv").open() as f:
        checks = list(csv.DictReader(f))
    assert len({r["id"] for r in checks}) == len(checks) == 8
    assert all(r["report"] == "10.7717/peerj.21497" and r["root"] for r in checks)


def verify(folder):
    from PIL import Image

    for name, meta in FILES.items():
        if "sha256" in meta:
            assert (
                hashlib.sha256((folder / name).read_bytes()).hexdigest()
                == meta["sha256"]
            )
    assert json.loads((folder / "updates").read_text())["message"]["total-results"] == 0
    assert not ET.parse(folder / "pubmed").findall(".//CommentsCorrections")
    ep = json.loads((folder / "epmc").read_text())
    assert ep["hitCount"] == 1 and ep["resultList"]["result"][0]["citedByCount"] == 0
    article = ET.parse(folder / "PMC13374579").getroot()
    s = " ".join(" ".join(article.itertext()).split())
    for text in (
        "10.7717/peerj.21497",
        "zero survival events in the reference",
        "R0 4 R1 2 R2 6",
        "NED 3 AWD 4 DOD 5",
        "14.13",
        "coxphf",
    ):
        assert text in s, text
    with ZipFile(folder / "peerj-14-21497-s001.docx") as f:
        doc = ET.fromstring(f.read("word/document.xml"))
        data = [
            ["".join(c.itertext()).strip() for c in row.findall("{*}tc")]
            for row in doc.iterfind(".//{*}tr")
        ]
        for row in (
            ["Metastasis", "5.28", "1.71 - Inf", "0.179"],
            ["Margin status", "14.13", "4.06 - Inf", "0.021"],
            ["Cellularity", "10.23", "0.88 - 119.42", "0.064"],
            ["Location", "2.31", "0.35 - 15.49", "0.387"],
            ["Ethnicity", "2.31", "0.25 - 21.17", "0.459"],
            ["Block age", "0.79", "0.13 - 4.85", "0.799"],
            ["FISH", "0.84", "0.14 - 5.19", "0.85"],
        ):
            assert row in [r[:4] for r in data], row
    with tarfile.open(folder / "coxphf.tar.gz") as f:
        code = f.extractfile("coxphf/R/coxphf.R").read().decode()
        for text in (
            "pl=TRUE",
            "penalty=0.5",
            "fit$ci.lower <- exp(value",
            "fit$ci.upper <- exp(value",
            "fit$prob <- 1 - pchisq",
        ):
            assert text in code
        assert (
            b"XL=XL+penalty*dlog(DET)" in f.extractfile("coxphf/src/coxphf.f90").read()
        )
    # Figure S3C. Marker order and strips independently reusable from systematic/biomarkers.
    img = Image.open(folder / "peerj-14-21497-s005.png").convert("RGB")
    obs = []
    for x in [round(768 + i * 29.5) for i in range(12)]:
        dots = [y for y in range(290, 505) if sum(img.getpixel((x, y))) < 680]
        obs.append(
            (
                statistics.median(dots),
                img.getpixel((x, 547))[0] < 150,
                img.getpixel((x, 563))[0] > 150,
            )
        )
    obs.sort(reverse=True)
    assert min(r[0] - s[0] for r, s in itertools.pairwise(obs)) > 4
    assert tuple(12 - i for i, (_, death, _) in enumerate(obs) if death) == N
    assert [poor for _, _, poor in obs] == [True] * 6 + [False] * 6
    print(
        "Figure S3C order, Table S1, paper, public records and package source verified."
    )


if __name__ == "__main__":
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    check()
