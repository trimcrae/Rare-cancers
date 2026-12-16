"""Check joint stopping rules, Kaplan–Meier feasibility and archived evidence."""

import csv
import hashlib
import io
import json
import sys
from math import comb, exp, fsum, sqrt
from pathlib import Path

from scipy.stats import binomtest, norm

here = Path(__file__).resolve().parent


def run(n, ys, tol=1.2):
    p = [(1.0, n, 0, [])]
    for y in ys:
        ls = []
        for s, m, g, u in p:
            for b in range(1, m + 1):
                for d in range(1, b):
                    z = s * (1 - d / b)
                    if abs(1174.5 - 1016 * z - y) <= tol:
                        ls.append((z, b - d, g + d / (b * (b - d)), u + [(b, d)]))
        p = ls
        if not p:
            print("fail", y)
            break
    return p


a = [218.5, 278.5, 360, 450.5]
b = [218.5, 249, 281, 313, 345, 377, 409, 478.5, 585, 622, 658.5, 695.5, 769]


def pool(prior, none):
    t = [(x, 0, j, d) for x, (j, d) in zip([324, 332, 450, 542], prior)] + [
        (x, 1, j, d)
        for x, (j, d) in zip(
            [279, 294, 306, 312, 319, 329, 332, 429, 438, 448, 531, 537, 545], none
        )
    ]
    t.sort()

    def rec(i, last, s, g, p):
        if i == len(t):
            if (
                round(100 * s, 1) == 49.3
                and round(100 * s * exp(-1.96 * sqrt(g)), 1) == 36.2
                and round(100 * s * exp(1.96 * sqrt(g)), 1) == 67.3
            ):
                yield s, g, p
            return
        x, k, n, d = t[i]
        after = next((v[2] for v in t[i + 1 :] if v[1] != k), [7, 0][1 - k])
        if n > last[k]:
            return
        for other in range(after, last[1 - k] + 1):
            if t[i - 1][0] == x and other != last[1 - k]:
                continue
            if i + 1 < len(t) and t[i + 1][0] == x and other != after:
                continue
            m = n + other
            yield from rec(
                i + 1,
                (n - d, other)[:: (1 - 2 * k)],
                s * (1 - d / m),
                g + d / (m * (m - d)),
                p + [(m, d)],
            )

    yield from rec(0, (19, 35), 1, 0, [])


def binm(p):
    return [comb(25, j) * p**j * (1 - p) ** (25 - j) for j in range(26)]


def stats(p, q):
    a, b = binm(p), binm(q)

    def upto(x, k):
        return fsum(x[: max(k + 1, 0)])

    early = upto(a, 3) * upto(b, 12)
    negative = early + fsum(
        x * y * upto(a, 10 - i) * upto(b, 26 - j)
        for i, x in enumerate(a)
        for j, y in enumerate(b)
        if i > 3 or j > 12
    )
    return early, negative, 1 - negative


def fit(tol):
    fits = []
    for u, n, g, p in run(19, a, tol):
        for v, m, h, q in run(35, b, tol):
            if round(100 * v, 1) != 39.9 or round(100 * u, 1) != 71.3:
                continue
            paths = list(pool(p, q))
            if not paths:
                continue
            z = (u - v) / sqrt(u * u * g + v * v * h)
            fits.append(
                (len(paths), float(norm.sf(z)), n + m, sum(d for _, d in p + q))
            )
    print(
        tol,
        len(fits),
        sum(r[0] for r in fits),
        min(v[1] for v in fits),
        max(v[1] for v in fits),
        {v[2:] for v in fits},
    )
    return fits


def archive(folder, manifest):
    from xml.etree import ElementTree as ET

    import fitz
    import numpy as np
    from PIL import Image

    for k, r in manifest.items():
        if r.get("status") == 200:
            data = (folder / k).read_bytes()
            assert (
                len(data) == r["bytes"]
                and hashlib.sha256(data).hexdigest() == r["sha256"]
            )
    assert (
        json.loads((folder / "corrections").read_bytes())["message"]["total-results"]
        == 0
    )
    ms = json.loads((folder / "registry").read_bytes())["resultsSection"][
        "outcomeMeasuresModule"
    ]["outcomeMeasures"]
    elig = json.loads((folder / "registry").read_bytes())["protocolSection"][
        "eligibilityModule"
    ]["eligibilityCriteria"]
    assert all(
        "greater than or equal to " + n + "/mcL" in elig for n in ("1,500", "100,000")
    )
    for k in [0, 1, 2, 3, 4, 5]:
        assert (
            ms[k]["dispersionType"]
            == ("97.5" if k == 4 else "95") + "% Confidence Interval"
        )
        c = ms[k]["classes"][int(k >= 2)]["categories"][0]["measurements"][0]
        assert [float(c[v]) for v in ["value", "lowerLimit", "upperLimit"]] == [
            [11.1, 4.2, 22.6],
            [49.3, 36.2, 67.3],
            [344.8, 4.1, 685.6],
            [16.4, 3.4, 29.4],
            [32.5, 6.5, 58.5],
            [-10.9, -13.5, -8.4],
        ][k]
    for key in ["prior", "paper"]:
        txt = " ".join("".join(ET.parse(folder / key).getroot().itertext()).split())
        for token in [
            "1,500/μL",
            "100,000/μL",
            "32.5 pg/mL; 95% CI",
            "71.3%",
            "39.9%",
            "0.021",
            "16.4 ng/mL",
            "344.8 pg/mL",
            "10.9 ng/mL",
        ]:
            assert token in txt, (key, token)
    for key in ["protocol", "oldprotocol"]:
        with fitz.open(stream=(folder / key).read_bytes(), filetype="pdf") as d:
            txt = " ".join(" ".join(page.get_text() for page in d).split())
            for token in [
                ".89 probability",
                "95% confidence interval of the change",
                "27 instances",
                "PFS rate are uncorrelated",
                "3 objective responses",
            ]:
                assert token in txt, (key, token)
    with fitz.open(stream=(folder / "sup1").read_bytes(), filetype="pdf") as d:
        pic = next(v for v in d[0].get_images() if v[2:4] == (1450, 1397))
        im = Image.open(io.BytesIO(d.extract_image(pic[0])["image"])).convert("RGB")
        r, g, blue = np.array(im).astype(int).transpose(2, 0, 1)
        for color, xs, ys in [
            ((r > 164) & (r - g > 62), [328, 398, 500, 590], a),
            (
                (r < 157) & (blue < 171) & (abs(r - g) < 22),
                [286, 300, 309, 315, 324, 331, 385, 433, 443, 486, 534, 541, 595],
                b,
            ),
        ]:
            for x, y in zip(xs, ys, strict=True):
                assert color[int(y) - 2 : int(y) + 4, x - 1 : x + 2].sum() >= 3, (x, y)


if __name__ == "__main__":
    assert __debug__
    with (here / "checks.csv").open() as f:
        rows = list(csv.DictReader(f))
        assert all(x["id"] == f"cabozantinib-{i:02d}" for i, x in enumerate(rows, 1))
    ci = binomtest(6, 54).proportion_ci()
    assert [round(100 * x, 1) for x in ci] == [4.2, 22.6]
    assert (
        6 + 33 + 9 + 6 == 54
        and 10 + 6 + 2 + 1 + 34 + 1 == 54
        and 31 + 11 == 42
        and 8 + 3 == 7 + 4 == 11
    )
    assert [round(100 * x / 54, 1) for x in [6, 21, 9, 4]] == [11.1, 38.9, 16.7, 7.4]
    early, negative, _ = stats(0.1, 0.45)
    alt = stats(0.1, 0)[1] * stats(0, 0.45)[1]
    print(early, negative, alt, stats(0.3, 0.45)[2], stats(0.1, 0.65)[2])
    assert (
        round(early, 3) == 0.530
        and round(negative, 3) == 0.883
        and round(alt, 3) == 0.889
    )
    assert stats(0.3, 0.45)[2] > 0.90 and stats(0.1, 0.65)[2] > 0.92
    for tolerance, n, k in [(1.8, 2, 10), (2, 9, 46), (2.5, 18, 135)]:
        solutions = fit(tolerance)
        assert len(solutions) == n and sum(r[0] for r in solutions) == k
        assert all(
            round(r[1], 3) == 0.021 and r[2] <= 19 and r[3] == 22 for r in solutions
        )
    manifest = json.loads((here / "sources.json").read_bytes())["items"]
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]), manifest)
