"""Compare six survival panels with conditional curves built from the published table."""

import csv
import hashlib
import io
import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np

here = Path(__file__).resolve().parent
with (here.parent / "eleven/mayo.csv").open() as f:
    c = list(csv.DictReader(f))


def fit(z, w="os", drop=(), curve=False):
    a = []
    for r in c:
        i = int(r["case"])
        if i in drop or i not in z:
            continue
        y = float(r["last_month"])
        d = int(r["death"])
        if w != "os":
            m = r["metastasis_month"]
            if w == "incident" and m == "0":
                continue
            if m:
                y = float(m)
            d = int(m != "")
        a.append((y, d, z[i], i))
    a = sorted(a)
    u = v = 0.0
    s = [1, 1]
    steps = []
    for t in sorted({y for y, d, _, _ in a if d}):
        mask = [x for x in a if x[0] > t or x[0] == t]
        n, j = len(mask), sum(x[2] for x in mask)
        m, k = [sum(x[f] for x in mask if x[0] == t and x[1]) for f in [1, 2]]
        if j:
            s[1] *= 1 - k / j
        if n > j:
            s[0] *= 1 - (m - k) / (n - j)
        if n > 1:
            u += k - m * j / n
            v += m * j * (n - j) * (n - m) / (n * n * (n - 1))
        steps.append(tuple(s))
    if curve:
        return steps
    return math.erfc(abs(u) / (2 * v) ** 0.5) if v else 1


def code(f):
    return {int(r["case"]): int(f(r)) for r in c}


z = code(lambda r: float(r["size_cm"]) >= 10)
a = code(lambda r: float(r["size_cm"]) > 10)
hot = {k: int(k in [1, 9, 10]) for k in z if c[k - 1]["ploidy"]}
# In Panel A and Panel B the same example fits both plots. No recoding of records.
test = {k: int(v or k == 8) for k, v in z.items() if k != 3}
alt = {k: int(v or k == 8) for k, v in z.items() if k != 15}
mitosis = {k: int(k in [1, 3, 9, 11, 12, 13, 15, 18]) for k in z}
atypia = {k: int(k in [1, 3, 9, 11]) for k in z}
inputs = [
    (test, "os"),
    (test, "met"),
    (code(lambda r: int(r["high"])), "os"),
    (mitosis, "met"),
    (atypia, "met"),
    (hot, "os"),
]
heights = [fit(*v, curve=True) for v in inputs]
assert all(
    abs(fit(alt, w) - fit(test, w)) < 1e-8
    and fit(alt, w, curve=True) == fit(test, w, curve=True)
    for w in ("os", "met")
)
assert [round(fit(*v), 6) for v in inputs] == [
    0.032871,
    0.026895,
    0.043497,
    0.036506,
    0.004715,
    0.000087,
]
assert abs(fit(hot, "met") - 0.027135913) < 1e-8
assert max(float(r["last_month"]) for r in c if z[int(r["case"])]) == 264
assert [i + 1 for i, r in enumerate(c) if float(r["last_month"]) > 264] == [8]
assert sum(float(r["size_cm"]) == 10 for r in c) == 4
assert len(hot) == 13 and sum(hot.values()) == 3
dist = [fit({k: int(k in t) for k in hot}) for t in itertools.combinations(hot, 3)]
assert len(dist) == 286 and sum(p <= fit(hot) + 1e-10 for p in dist) == 1
# Compare horizontal marks above the 100% line with the expected censors.
crosses = np.array(
    [238.5, 278.5, 347, 602, 635, 651.5, 711, 795.5, 1144.5, 1264, 1677.5, 1726.5]
)
years = (crosses - 214.5) * 25 / (2027.5 - 214.5)


def upper(t):
    return sorted(
        {
            float(r["last_month"]) / 12
            for r in c
            if int(r["case"]) in t
            and r["death"] == "0"
            and (not t[int(r["case"])] or float(r["last_month"]) < 8)
        }
    )


assert len(upper(test)) == 12 and len(upper(alt)) == 11
assert (
    max(abs(years - upper(test))) < 0.24
    and min(abs(years[6] - np.array(upper(alt)))) > 0.6
)
print("Upper censor years", years.round(2), "conditional alternative", upper(alt))
# x extents from the original 4328 x 5149 monochrome raster. Last two fields index step and group.
cuts = [
    [
        (274, 335, 0, 1),
        (380, 611, 1, 1),
        (654, 699, 2, 1),
        (763, 1763, 3, 1),
        (1813, 1888, 4, 1),
    ],
    [(2515, 3525, 0, 0), (3196, 4097, -1, 1)],
    [(1012, 1500, -1, 1)],
    [(3164, 3620, -1, 1)],
    [(632, 1600, -1, 0), (295, 578, 3, 1)],
    [(2534, 2576, 0, 1), (2614, 2849, 1, 1), (3300, 3977, -2, 0)],
]
axis = [(58, 1387), (68, 1396), (1814, 3144), (1813, 3142), (3562, 4889), (3548, 4878)]
if len(sys.argv) > 1:
    import fitz
    from PIL import Image

    b = (Path(sys.argv[1]) / "olipdf").read_bytes()
    assert (
        hashlib.sha256(b).hexdigest()
        == json.loads((here / "sources.json").read_text())["pdf"]["sha256"]
    )
    doc = fitz.open(stream=b, filetype="pdf")
    ref = doc[4].get_images()[0][0]
    im = Image.open(io.BytesIO(doc.extract_image(ref)["image"])).convert("L")
    ink = np.asarray(im) < 120
    if ink.mean() > 0.5:
        ink = ~ink
    assert ink.shape == (5149, 4328)
    xs = np.where(ink[35:57, 210:1800].sum(0) > 9)[0] + 210
    assert np.allclose(
        crosses, [v.mean() for v in np.split(xs, np.flatnonzero(np.diff(xs) > 1) + 1)]
    )
    for h, cc, (top, bottom) in zip(heights, cuts, axis, strict=True):
        for x, x2, j, g in cc:
            y = round(bottom - h[j][g] * (bottom - top))
            assert ink[y - 7 : y + 8, x:x2].mean(1).max() > 0.45, (x, y)
print(
    "Six-panel hypotheses checked. Hot spot large-sample p",
    fit(hot),
    "fixed-label permutation",
    1 / len(dist),
)
