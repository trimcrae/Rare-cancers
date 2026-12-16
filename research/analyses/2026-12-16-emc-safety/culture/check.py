"""Check extracted survival curves, figure labels, sample sources and actual citation passages."""

import csv
import hashlib
import json
import sys
from pathlib import Path

from scipy.stats import chi2

here = Path(__file__).resolve().parent


def read(k):
    with (here / k).open() as f:
        return list(csv.DictReader(f))


x = {
    375: (17, [42, 52, 56, 60, 67, 70, 70, 77, 87]),
    376: (12, [32, 46, 49, 56, 56, 56, 59, 60, 73, 77]),
    406: (20, [52, 52, 52, 73, 77, 80, 84, 87, 87, 94, 97, 111]),
    408: (20, [59, 59, 66, 66, 73, 77, 84, 87, 94, 101, 111]),
    414: (20, [24, 31, 42, 49, 59, 70, 80, 84, 105, 108, 108, 111, 111, 111]),
    530: (20, [60, 91, 110, 116, 133, 140, 168, 175, 186, 196, 203]),
    534: (
        20,
        [65, 67, 81, 84, 88, 95, 119, 126, 126, 130, 140, 144, 161, 161, 176, 214, 245],
    ),
    15: (19, [57, 60, 88, 91, 95, 102, 102, 133, 165, 179, 258]),
    17: (20, [56, 63, 63, 67, 67, 91, 119, 123, 165, 182]),
}


def prob(left, right, weight=0):
    a, c = left
    b, d = right
    o = v = 0
    for t in sorted(set(c + d)):
        m, n = c.count(t), d.count(t)
        h = m + n
        r = a + b
        w = r**weight
        o += w * (m - a * h / r)
        v += w * w * (a * b * h * (r - h) / (r * r * (r - 1)))
        a -= m
        b -= n
    return chi2.sf(o * o / v, 1)


def runs(path, axis):
    return sorted(
        [
            tuple(round(r, 3) for r in (u[axis], u[1 - axis], v[1 - axis]))
            for k, u, *rest in path["items"]
            if k == "l"
            for v in rest
            if abs(u[axis] - v[axis]) < 0.02 and abs(v[1 - axis] - u[1 - axis]) > 0.35
        ]
    )


def vectors(raw):
    from io import BytesIO

    import fitz
    import numpy as np
    from PIL import Image

    d = fitz.open(raw / "paper", filetype="pdf")
    pages = {i: d[i].get_drawings() for i in [10, 11, 12]}
    for k, (n, days) in x.items():
        pg = 10 if k in [375, 376, 406, 408, 414] else 11
        rows = pages[pg][k]
        half = (1.111 if pg == 10 else 1.164) / 2
        lines = runs(rows, 0)
        xs = sorted({t for t, y, z in lines if abs(y - z) > 1.3})
        centers = [(t + y) / 2 for t in xs for y in xs if abs(y - t - 2 * half) < 0.025]

        # Pixels in the PDF coordinate system are points. The last three axes are broken.
        def time(x, k=k, pg=pg):
            if k in (375, 376):
                return (x - 113.83) / 1.751
            if pg == 10:
                return 20 + (x - 362.60) / 1.594
            return 50 + (x - 109.98 - (247.31 if k < 90 else 0)) / 0.6664

        times = [time(v) for v in centers]
        assert all(abs(t - round(t)) < 0.20 for t in times)
        assert list(map(round, times)) == sorted(set(days))
        top, span = (279.29, 119.28) if pg == 10 else (453, 124.92)
        for t, mid in zip(times, centers, strict=True):
            vertical = [(u, v) for pos, u, v in lines if abs(pos - mid) < 0.60]
            a, b = min(min(j) for j in vertical), max(max(j) for j in vertical)
            lo = n * (a - top) / span
            hi = n * (b - top) / span
            before = sum(j < round(t) for j in days)
            after = sum(j <= round(t) for j in days)
            if k in [530, 534]:
                # Dashed paths need not reach the adjacent plateaus. Check that ink lies
                # within the interval, and spans the interior of every multi-event jump.
                assert (
                    before - 0.13 <= lo < before + 0.90
                    and after - 0.90 < hi <= after + 0.13
                ), (k, t, lo, hi)
            else:
                assert abs(lo - before) < 0.04 and abs(hi - after) < 0.04
        assert abs((rows["rect"].y1 - half - top) * n / span - len(days)) < 0.04
    print("Nine comparison curves match the PDF under the printed group sizes")

    def ycenter(k):
        b = pages[12][k]["rect"]
        return (b.y0 + b.y1) / 2

    # Figure 6A. Recover axis ticks from paths and verify spacing.
    for k, ticks in [
        (1, [85.89, 116.53, 147.10, 177.66, 208.22]),
        (43, [251.72, 277.48, 303.25, 328.95, 354.72, 380.41]),
    ]:
        lines = runs(pages[12][k], 1)
        assert all(sum(abs(t - j) < 0.51 for t, _, _ in lines) >= 2 for j in ticks)
    ptx = [(208.22 - ycenter(n)) * 2000 / (208.22 - 85.89) for n in (15, 9, 3)]
    myo = [(380.41 - ycenter(n)) * 500 / (380.41 - 251.72) for n in (57, 51, 45)]
    assert np.allclose(ptx, [810, 1520, 417], atol=2)
    assert (
        np.allclose(myo, [128, 33, 165], atol=2)
        and (380.41 - ycenter(49)) * 500 / (380.41 - 251.72) > 140
    )
    print("Figure 6 central marks", ptx, myo)
    # Panel B. Check displayed color only, never raw staining or biological expression.
    pix = np.asarray(
        Image.open(BytesIO(d.extract_image(125)["image"])).convert("RGB"), dtype=float
    )
    assert pix.shape == (2304, 2513, 3)
    for x0 in [900, 1740]:
        for gap in [0, 60, 120]:

            def score(a, gap=gap, x0=x0):
                f = pix[a + gap : a + 660 - gap, x0 + gap : x0 + 670 - gap]
                return [
                    np.mean((f[:, :, 0] > z) & (f[:, :, 0] - f[:, :, 1] > 35))
                    for z in [70, 110, 150]
                ]

            scores = np.array([score(a) for a in [45, 820, 1600]])
            assert np.all(scores[1] > scores[0]) and np.all(scores[1] > scores[2])


def verify(raw):
    from io import BytesIO

    import openpyxl
    from lxml import etree as ET

    def txt(a):
        return " ".join("".join(a.itertext()).split())

    for k, v in json.loads((here / "sources.json").read_text())["items"].items():
        if "sha256" in v:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k

    def get(k):
        return json.loads((raw / k).read_text())

    assert get("updates")["message"]["total-results"] == 0
    d = ET.parse(str(raw / "PMC9793741"))
    b = txt(d.find(".//body"))
    for token in [
        "n = 42",
        "n = 72",
        "n = 88",
        "n = 17",
        "87 days",
        "56 days",
        "50% survival",
        "mean survival",
        "very high expression of PTX3",
        "Its decrease was confirmed",
        "RNA counts less than 150",
        "European Collection of Animal Cell Cultures",
        "Gehan",
        "0.0332",
    ]:
        assert token in b, token
    assert "decreased expression of PTX3, a protein" in txt(d.find(".//abstract"))
    assert (
        "94042258" in (raw / "ecacc").read_text()
        and "34413129" in (raw / "cell").read_text()
    )
    gt = ET.parse(str(raw / "PMC8571037"))
    assert "we did not detect a EWSR1-translocation" in txt(gt.find('.//fig[@id="F2"]'))
    assert len(get("aacr")) == 6
    for i in range(6):
        v = get("fig" + str(i))["files"][0]
        assert (raw / f"data{i}").stat().st_size == v["size"]
        assert (
            hashlib.md5((raw / f"data{i}").read_bytes()).hexdigest()
            == v["computed_md5"]
        )

    def book(j):
        return openpyxl.load_workbook(
            BytesIO((raw / f"data{j}").read_bytes()), read_only=True
        )

    t1 = list(book(1).worksheets[1].values)
    t2 = list(book(2).worksheets[0].values)
    assert (
        t1[299][0] == t2[9][0]
        and t1[299][4:6] == ("bone", "chondrosarcoma")
        and t2[9][1] == "EMC"
    )
    assert (
        t2[9][9].startswith("ECACC")
        and "94042258" in t2[9][12]
        and (t2[9][4], *t2[9][7:9]) == (2, 4, 2)
    )
    assert t1[333][4] == t1[539][4] == "lung_NSCLC"
    assert get("clinical")["studies"] == [] and len(get("clinical2")["studies"]) == 8
    assert len(get("clinical3")["studies"]) == 95 and not any(
        "aguix" in str(r).lower() for r in get("clinical3")["studies"]
    )
    assert len(get("papers")["esearchresult"]["idlist"]) == 12
    assert {
        a.findtext(".//PMID") for a in ET.parse(str(raw / "series")).getroot()
    } == set(get("papers")["esearchresult"]["idlist"])
    linked = {r.text for r in ET.parse(str(raw / "citing")).findall(".//Link/Id")}
    records = read("passages.csv")
    assert linked == {r["pmid"] for r in records if r["body"]}
    assert {r["id"] for r in get("ext1")["resultList"]["result"]} == linked | {
        "43073194"
    }
    for r in records:
        if not r["body"]:
            continue
        d = ET.parse(str(raw / r["body"]))
        assert (
            d.findtext('.//article-meta/article-id[@pub-id-type="pmid"]') == r["pmid"]
        )
        k = r["ref"]
        cited = txt(d.find(f'.//ref[@id="{k}"]'))
        assert "Aloy" in cited and "chondrosarcoma" in cited.lower()
        assert len(d.findall(f'.//body//xref[@rid="{k}"]')) == int(r["explicit"])
        if not int(r["explicit"]):
            assert r["range"] in txt(d.find(".//body"))
        if k == "CR218":
            table = d.find('.//table-wrap[@id="Tab5"]')
            row = next(
                r
                for r in table.findall(".//tr")
                if r.find('.//xref[@rid="CR218"]') is not None
            )
            assert (
                "In vivo" in txt(row)
                and "SER (1 Gy)" in txt(row)
                and "SW1353" in txt(row)
            )
    vectors(raw)


if __name__ == "__main__":
    assert (
        13 + 12 + 17 == 42
        and 6 + 6 + 20 + 20 + 20 == 72
        and 9 + 20 + 20 + 20 + 19 == 88
    )
    assert 42 + 72 + 88 == 202
    for r in read("curves.csv"):
        i, j = int(r["arm"]), int(r["reference"])
        for k in [i, j]:
            n, t = x[k]
            assert t == sorted(t)
        assert [x[a][1][(x[a][0] - 1) // 2] for a in [i, j]] == [
            int(r["median"]),
            int(r["reference_median"]),
        ]
        for w, field in enumerate(["log_rank", "gehan"]):
            assert abs(prob(x[i], x[j], w) - float(r[field])) < 0.00000051
    assert len(read("passages.csv")) == 12
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    print("Verified five conditional survival comparisons and citation routing")
