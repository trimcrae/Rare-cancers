"""Offline arithmetic and optional public-page visual landmarks for IMMUNOSARC."""

import hashlib
import json
import sys
from math import erfc, sqrt
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

base = Path(__file__).parent
sources = json.loads((base / "sources.json").read_text())

# Table 1, order in Moura. Trial phases (Ib, II), whole, paired gene and protein.
rows = [
    (4, 7, 11, 4, 5),
    (2, 9, 11, 4, 3),
    (2, 8, 10, 4, 3),
    (3, 4, 7, 6, 6),
    (2, 5, 7, 4, 6),
    (0, 7, 7, 5, 4),
    (0, 7, 7, 4, 5),
    (0, 4, 4, 3, 3),
    (0, 1, 1, 0, 0),
]
assert all(a + b == c for a, b, c, _, _ in rows)
assert [sum(x) for x in zip(*rows)] == [13, 52, 65, 34, 35]


def bounds(n, a, b):
    return max(a + b - n, 0), min(a, b)


assert bounds(*rows[7][2:]) == (2, 3)
ranges = [bounds(*row[2:]) for row in rows]
lower, upper = (sum(values) for values in zip(*ranges))
assert (lower, upper) == (14, 31)
nonemc_max = upper - ranges[7][1]
assert nonemc_max == 28 and nonemc_max >= 23
print(
    "From diagnosis margins alone, overlap and maximum non-EMC overlap:",
    lower,
    upper,
    nonemc_max,
)
assert bounds(4, 3, 2) == (1, 2)
assert bounds(65, 64, 59) == (58, 59)
assert bounds(65, 23, 57) == (15, 23)
assert bounds(59, 23, 57) == (21, 23)
print(
    "EMC paired for both assays: 2–3. Dynamic and baseline score overlap: 15–23, or 21–23 if nested within baseline blood."
)
# Panel 4C. Lowercase for an event, uppercase for censoring. A string represents one time.
seq = list("rrrrr") + ["rr"] + list("brrrrrrRrBbrBbBb")


def logrank(order, verify=False):
    a, b = 16, 7
    delta = var = 0
    for i, d in enumerate(order):
        na = d.count("r")
        nb = d.count("b")
        n = a + b
        k = na + nb
        if n > 1:
            delta += na - k * a / n
            var += k * a * b * (n - k) / (n * n * (n - 1))
        a -= na + d.count("R")
        b -= nb + d.count("B")
        if verify and i in (9, 16, 20):
            assert (a, b) == {9: (6, 6), 16: (1, 4), 20: (0, 1)}[i]
    assert a == b == 0
    return erfc(abs(delta) / sqrt(2 * var))


p = logrank(seq, True)
assert round(p, 4) == 0.0014 and round(p, 3) == 0.001
print("P, graph, split double drop:", p, logrank(list("".join(seq))))
for i in (5, 6):
    alt = seq.copy()
    alt[i], alt[i + 1] = alt[i + 1], alt[i]
    print("Moving first blue event one position:", logrank(alt))


def check(root):
    import pymupdf as pdf
    from PIL import Image

    path = Path(root)
    for name, record in sources.items():
        if "sha256" in record:
            assert (
                hashlib.sha256((path / name).read_bytes()).hexdigest()
                == record["sha256"]
            ), name
    for k in [key for key in sources if key.startswith("bin")][:4]:
        with ZipFile(path / k) as z:
            doc = ET.fromstring(z.read("word/document.xml"))
        text = "".join(n.text or "" for n in doc.findall(".//{*}t")).lower()
        assert "chondrosarc" not in text and "emc" not in text
    main = pdf.open(path / "main.pdf")
    trial = pdf.open(path / "trial.pdf")
    supp = pdf.open(path / "supp.pdf")

    def clean(page):
        return " ".join(page.get_text().replace("\xad", "").replace("\x07", "").split())

    assert "Extraskeletal myxoid chondrosarcoma 0 4 (7)" in clean(trial[3])
    assert "17.4 months" in " ".join(map(clean, supp))
    assert "3 (8%) 0 (0%)" in clean(main[44]) and "3 (9%) 0 (0%)" in clean(main[44])
    txt = " ".join(map(clean, main))
    for word in [
        "p=0.014",
        "p=0.001, HR=0.74",
        "57 patients with paired",
        "34 baseline and 34 week 13",
    ]:
        assert word in txt, word
    assert (
        "0.014" in (path / "medline").read_text()
        and "0.014" in json.loads((path / "cross").read_text())["message"]["abstract"]
    )

    def crop(page, coords):
        pix = page.get_pixmap(matrix=pdf.Matrix(2.8, 2.8), clip=pdf.Rect(*coords))
        return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)

    chart = crop(supp[11], (108, 109, 478, 674))
    for i, above in [(10, False), (22, True)]:
        r, _, b = chart.getpixel((int(103 + 27.8 * (i - 0.5)), 170))
        assert (r < b) == above
    panel = crop(main[41], (35, 807, 430, 1174))
    for y, x in zip(
        range(234, 624, 26),
        [302, 308, 321, 324, 331, 338, 338, 353, 358, 404, 484, 503, 597, 668, 839],
        strict=True,
    ):
        assert any(
            r > g + 60
            for r, g, b in [panel.getpixel((x + dx, y)) for dx in range(-2, 3)]
        )
    for x, y in [(350, 246), (698, 317), (908, 397), (1073, 534)]:
        assert any(
            g > r + 60
            for r, g, b in [panel.getpixel((x + dx, y)) for dx in range(-2, 3)]
        )
    print("Hashes, printed text, heatmap colors and event positions verified.")


if len(sys.argv) > 1 and sys.argv[1] != "--scipy":
    check(sys.argv[1])

if "--scipy" in sys.argv:
    from scipy.stats import CensoredData
    from scipy.stats import logrank as scipy_logrank

    def times(group):
        return [i for i, event in enumerate(seq) for c in event if c == group]

    test = scipy_logrank(
        *[CensoredData(uncensored=times(c), right=times(c.upper())) for c in "rb"]
    )
    assert abs(test.pvalue - p) < 1e-12
    print("SciPy independent arithmetic", test)
