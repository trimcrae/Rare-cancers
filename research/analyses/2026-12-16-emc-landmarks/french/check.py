import csv
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as E

here = Path(__file__).resolve().parent


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def pmdata(f):
    for a in E.parse(f).findall("PubmedArticle"):
        z = {
            r.get("IdType"): norm(r)
            for r in a.findall("./PubmedData/ArticleIdList/ArticleId")
        }
        assert z["pubmed"] == a.findtext("./MedlineCitation/PMID")
        yield {
            "pmid": z["pubmed"],
            "pmcid": z.get("pmc", ""),
            "doi": z.get("doi", "").lower(),
            "title": norm(a.find(".//ArticleTitle")),
            "year": norm(a.find(".//PubDate/Year"))
            or norm(a.find(".//PubDate/MedlineDate"))[:4],
        }


def verify(raw):
    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    return book


from itertools import product
from math import comb, erfc, log, sqrt


def bounds(h, l, u):
    def w(h, l, u):
        return erfc(abs(log(h)) * 1.96 * sqrt(2) / log(u / l))

    p = [w(h + i, l + j, u + k) for i, j, k in product([-0.005, 0.005], repeat=3)]
    return min(p), w(h, l, u), max(p)


def test():
    assert sum([58, 52, 18, 9, 7, 3, 11, 24]) == 182 == 115 + 67 and 52 == 41 + 11
    assert 182 - 41 == 115 - 20 + 67 - 21 == 141 and 182 - 52 == 130
    assert [
        round(x / y * 100, 1) for x, y in [(20, 115), (21, 67), (80, 115), (30, 67)]
    ] == [17.4, 31.3, 69.6, 44.8]
    assert (
        round(erfc(sqrt(182 * (20 * 46 - 21 * 95) ** 2 / (2 * 41 * 141 * 115 * 67))), 5)
        == 0.02978
    )
    z = [comb(41, i) * comb(141, 115 - i) for i in range(42)]
    assert round(sum(n for n in z if n <= z[20]) / sum(z), 5) == 0.04225
    assert 17 + 49 == 18 + 30 + 18 == 29 + 5 + 29 + 2 + 1 == 66
    assert [i for i in range(22) if 0 <= 17 - i <= 20] == list(range(18))
    assert 4 + 9 + 8 == 9 + 12 == 4 + 5 + 5 + 6 + 1 and 18 * 4 == 72
    assert [n for n in range(26) if 4 * n == 32] == [8]
    assert (
        103 + 68 == 182 - 11
        and 71 + 39 + 30 + 34 == 174
        and 101 + 72 == 173
        and 33 + 39 == 72
    )
    assert [
        round(100 * x / y, 1) for x, y in [(30, 64), (34, 64), (30, 63), (33, 63)]
    ] == [46.9, 53.1, 47.6, 52.4]
    assert 68 + 37 + 7 + 32 + 17 + 12 == 173 and 103 + 55 + 23 == 181 == 71 + 110
    assert 38 + 17 == 55 and 51 + 45 == 96 and 55 + 96 + 31 == 182
    assert 0.02 < bounds(0.51, 0.28, 0.93)[0] < bounds(0.51, 0.28, 0.93)[2] < 0.04
    assert bounds(0.67, 0.41, 1.12)[2] < 0.2
    assert bounds(0.51, 0.30, 0.85)[0] < 0.01 < bounds(0.51, 0.30, 0.85)[2]
    assert all(l < 1 < h for l, h in [(0.55, 1.94), (0.43, 1.45), (0.38, 1.37)])
    risk = [
        [115, 66, 45, 27, 17, 10],
        [67, 47, 40, 30, 19, 13],
        [115, 69, 48, 28, 17, 10],
        [67, 47, 41, 30, 22, 13],
        [115, 83, 59, 37, 24, 18],
        [67, 56, 45, 34, 25, 16],
    ]
    for i, v in enumerate(risk):
        assert v == sorted(v, reverse=True) and v[0] == (67 if i % 2 else 115)
        if i >= 4:
            assert all(x >= y for x, y in zip(v, risk[i - 2], strict=True))
    assert len(read("checks.csv")) == 20
    print("Wald envelope", bounds(0.51, 0.28, 0.93))
    if len(sys.argv) == 2:
        import io
        from subprocess import check_output

        import fitz
        import numpy as np
        from PIL import Image

        raw = Path(sys.argv[1])
        verify(raw)
        s = " ".join(
            check_output(
                ["pdftotext", "-layout", str(raw / "madrid"), "-"], text=True
            ).split()
        )
        for term in [
            "41 extraskeletal, 11 skeletal",
            "20 (17.4) 21 (31.3) .029",
            "(n Z 130)",
            "(n Z 141)",
            "EMC 0.443 No 49/141 Yes 17/41",
            "32.0% (18 of 25)",
            "0.28-0.93; P < .001",
            "30 (47.6)",
            "34 (52.4)",
            "0.68 (0.41-1.13) .135",
            "71.8% with poRT and 64.2% without",
            "0.33 (0.131-0.80)",
            "0.72; 95% CI, 0.38-1.37",
            "margin status missing in 11",
            *[" ".join(map(str, v)) for v in risk],
        ]:
            assert term in s, term
        with fitz.open(raw / "madrid", filetype="pdf") as doc:
            x = np.array(
                Image.open(
                    io.BytesIO(doc.extract_image(doc[7].get_images()[0][0])["image"])
                )
            ).astype(int)
        assert x.shape == (1211, 1595, 3)
        assert np.where(x[1090, :, 0] < 219)[0].tolist() == [
            714,
            715,
            885,
            886,
            1056,
            1057,
            1058,
            1228,
            1229,
            1399,
            1400,
        ]
        for i, c, hr in [(538, 893.5, 0.52), (568, 826.5, 0.33)]:
            assert np.where(x[i, :, 2] - x[i, :, 0] > 28)[0].mean() == c
            assert all(
                abs((c + i - 714.5 - j) * 2 / (685 + k - j) - hr) < 0.02
                for i, j, k in product([-2, 2], repeat=3)
            )
        for k, t in [
            ("PMC8045153", "64.2 to 71.8%"),
            ("PMC12559311", "extracranial chondrosarcoma cohorts"),
        ]:
            assert t in norm(E.parse(raw / k).find(".//body"))
        assert (
            json.loads((raw / "updates").read_text())["message"]["total-results"] == 0
        )


test()
