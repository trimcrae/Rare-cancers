"""Offline count checks plus optional reproduction from the public PDF and tables."""

import csv
import hashlib
import json
import sys
from pathlib import Path
from statistics import stdev

from alternatives import verify_alternatives
from scipy.stats import chi2_contingency, fisher_exact

P = Path(__file__).resolve().parent


def rows(k):
    with (P / (k + ".csv")).open() as f:
        return list(csv.DictReader(f))


book = json.loads((P / "sources.json").read_text())
claims = rows("checks")
assert len({r["id"] for r in claims}) == len(claims) == 24
assert all(
    r["report"] == book["identifiers"]["32340113"]["doi"] and all(r.values())
    for r in claims
)
counts = [[int(r["red"]), int(r["blue"])] for r in rows("icons")]
red, blue = zip(*counts, strict=True)
assert len(counts) == 170 - 30 - 22 - 12 - 35 == 71
assert (sum(red), sum(blue)) == (139, 21)
assert [i for i, n in enumerate(red) if n == 0] == [35] and blue[35] == 1
assert sum(bool(n) for n in blue) == 12
assert round(stdev(red), 2) == 1.81 and round(stdev([n for n in blue if n]), 2) == 1.48
assert round(sum(red) / 71, 2) == 1.96 and sum(blue) / 12 == 1.75
hist = [13, 6, 4, 5, 3, 3, 3, 1, 1, 3, 1, 2, 1, 3, 1, 2, 2, 1, 15, 1]
assert sum(hist) == 71 and max(hist) == 15 and round(500 / 71, 1) == 7.0
assert 63 + 3 + 1 + 2 + 2 == 70 + 1 == 52 + 19 == 71
assert 109 + 37 == 128 + 18 == 146 and 160 - 146 == 14
assert round(3400 / 139, 1) == 24.5 and round(1100 / 21, 1) == 52.4
assert round(4500 / 111, 1) == 40.5 and 9 + 36 + 66 + 28 == 139
assert round(17 / 21, 2) == 0.81 and round(89 / 139, 2) == 0.64
assert 105 - 9 == 139 - 18 - 15 - 9 - 1 == 96 and round(9600 / 139, 1) == 69.1
pairs = [
    ([44, 46, 34, 15], [15, 6, 0, 0]),
    ([96, 18, 15, 9, 1], [9, 7, 4, 1, 0]),
    ([84, 26, 26, 3], [11, 7, 2, 1]),
    ([45, 31, 63], [7, 5, 9]),
    ([22, 81, 33, 3], [4, 10, 7, 0]),
    ([9, 36, 66, 28], [0, 17, 2, 2]),
    ([12, 112, 15], [0, 21, 0]),
]
assert all(sum(m) == 139 and sum(b) == 21 for m, b in pairs)
assert [round(chi2_contingency(p).pvalue, 3) for p in pairs] == [
    0.002,
    0.09,
    0.325,
    0.976,
    0.658,
    0.000,
    0.086,
]
assert [
    round(fisher_exact(a).pvalue, 3)
    for a in [[[105, 34], [10, 11]], [[71, 68], [13, 8]], [[95, 33], [14, 4]]]
] == [0.017, 0.483, 1]


def archive(raw):
    from io import BytesIO

    import fitz
    import numpy as np
    import scipy.ndimage as nd
    from lxml import etree as et
    from PIL import Image

    for k, d in book["items"].items():
        if d.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == d["sha256"], k
    assert json.loads((raw / "updates").read_text())["message"]["total-results"] == 0

    def clean(t):
        return " ".join("".join(t.itertext()).split())

    a = et.parse(str(raw / "xml"))
    assert not a.findall(".//supplementary-material")
    tr = a.findall(".//table-wrap")[1].findall(".//tr")
    assert [int(clean(t[-1]).split(" ")[0]) for t in tr[7:27]] == hist
    assert "Extra skeletal Myxoid Chondrosarcoma" in clean(tr[10])
    for h in [a, et.HTML((raw / "publisher").read_bytes())]:
        tt = clean(h.getroot() if hasattr(h, "getroot") else h)
        for phrase in [
            "All patients had at least 1 malignant nodule",
            "3.2 ± 1.8",
            "52.4% of them",
            "98 (69.1)",
            "5 (7.0)",
        ]:
            assert phrase in tt, phrase
    with fitz.open(raw / "pdf", filetype="pdf") as pdf:
        data = pdf.extract_image(pdf[6].get_images()[0][0])["image"]
    im = np.array(Image.open(BytesIO(data)).convert("RGB")).astype(int)
    assert im.shape == (936, 1347, 3)
    r, _, b = im.transpose(2, 0, 1)
    for difference in [170, 185, 195, 205]:
        mx = np.zeros((71, 2), dtype=int)
        for j, s in enumerate([1, -1]):
            labels, n = nd.label((r - b) * s > difference)
            for y, x in nd.center_of_mass(labels > 0, labels, np.arange(1, n + 1)):
                i = np.searchsorted([176, 302, 430, 551, 678, 805], y)
                c = round((x - (73 if i == 6 else 133)) / 120.6)
                assert 0 <= c < (11 if i == 6 else 10)
                mx[10 * i + c, j] += 1
        assert mx.tolist() == counts


if len(sys.argv) > 1:
    archive(Path(sys.argv[1]))
print("Checked 24 claims, 71 diagrams, 160 lesions and 10 table tests")
verify_alternatives()
