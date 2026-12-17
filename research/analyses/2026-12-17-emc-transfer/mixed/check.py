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

from scipy.stats import chi2_contingency, fisher_exact


def bounds(fig, x):
    a, b, n = (188, 2035.5, 75) if fig == "2" else (169, 2028, 80)
    z = [
        (x + i - a - j) * n / (b + k - a - j) for i, j, k in product([-2, 2], repeat=3)
    ]
    return min(z), max(z)


def test():
    rows = read("plot.csv")
    assert len(rows) == 13 and len(read("checks.csv")) == 26
    a, b = [bounds(r["figure"], int(r["x"])) for r in rows if r["subtype"] == "myxoid"]
    assert max(a[0], b[0]) < 29.3 < min(a[1], b[1])
    assert round((17.74 + 29.35) / 24, 1) == 2.0
    assert [round(n * 100 / 90, 1) for n in [15, 13, 21, 56, 27]] == [
        16.7,
        14.4,
        23.3,
        62.2,
        30.0,
    ]
    assert 13 + 21 + 56 == 15 + 75 == 90 and 15 + 74 == 89 and 27 - 15 == 12
    assert 48 + 40 == 88 and 48 + 2 < 56 and 20 + 70 == 26 + 64 == 90
    assert 6 + 14 + 59 + 7 + 4 == 90 and 38 + 5 == 43
    assert [
        round(100 * a / b, 1) for a, b in [(62, 88), (62, 90), (38, 44), (38, 43)]
    ] == [70.5, 68.9, 86.4, 88.4]
    pairs = [
        (3, 3),
        (3, 23),
        (0, 2),
        (0, 6),
        (0, 3),
        (1, 2),
        (0, 3),
        (3, 10),
        (3, 10),
        (5, 19),
        (2, 9),
        (3, 12),
    ]
    pp = [0.06, 0.54, 1, 0.26, 1, 0.43, 1, 0.45, 0.45, 0.53, 1, 0.70]
    pc = [4, 30.7, 2.7, 8, 4, 2.7, 4, 13.3, 13.3, 25.3, 12, 19]
    assert [
        d
        for d in range(23, 91)
        if all(
            round(b * 100 / d, 1) == pct
            for (_, b), pct in zip(pairs[:11], pc[:11], strict=True)
        )
    ] == [75]
    for i, ((x, y), expected) in enumerate(zip(pairs, pp, strict=True)):
        m, n = (15, 75) if i < 11 else (12, 63)
        t = [[x, m - x], [y, n - y]]
        fisher = fisher_exact(t).pvalue
        if i == 3:
            assert round(fisher, 3) == 0.584
            assert round(chi2_contingency(t, correction=False).pvalue, 2) == expected
        else:
            assert round(fisher, 2) == expected
    assert 62 + 16 == 78 and 60 + 80 > 106 and round(60 / 80 * 100) == 75
    assert round(17 * 100 / 27) == 63 and round(22 * 100 / 27) == 81 and 17 / 25 == 0.68
    if len(sys.argv) == 2:
        import io
        from subprocess import check_output
        from zipfile import ZipFile

        import fitz
        import numpy as np
        from PIL import Image

        raw = Path(sys.argv[1])
        verify(raw)
        d = E.parse(raw / "PMC13584204")
        s = " ".join(" ".join(d.getroot().itertext()).split())
        for t in [
            "98 patients",
            "97 patients",
            "16.7%",
            "14.4%",
            "23.3%",
            "62.2%",
            "greater than 10",
            "44 patients",
            "86.4%",
            "left atrium",
            "dedifferentiated CS",
        ]:
            assert t in s, t
        tables = d.findall(".//table")
        for t in [
            "Myxoid 1",
            "Chondrosarcoma 7",
            "Mesenchymal 1",
            "Insufficient data 4",
        ]:
            assert t in " ".join(" ".join(tables[0].itertext()).split()), t
        assert "n = 76" in norm(tables[2])
        for row, (x, y), prob, pct in zip(
            tables[2].findall(".//tr")[1:], pairs, pp, pc, strict=True
        ):
            v = [norm(c) for c in row]
            assert (
                int(v[3].split()[0]) == x
                and int(v[4].split()[0]) == y
                and float(v[5]) == prob
                and float(v[4].split("(")[1].split(")")[0]) == pct
            )
        with fitz.open(raw / "PMC13584204.1.pdf") as doc:
            for r in rows:
                page = doc[int(r["figure"]) + 3]
                a = np.array(
                    Image.open(
                        io.BytesIO(doc.extract_image(page.get_images()[0][0])["image"])
                    ).convert("RGB")
                ).astype(int)
                y = int(r["y"])
                left = 189 if r["figure"] == "2" else 170
                assert int(
                    np.where(a[y, left:].min(axis=1) < 165)[0][-1] + left
                ) == int(r["x"])
                red, green, blue = a[y, left + 4]
                if r["figure"] == "2":
                    assert (
                        "death"
                        if max(red, green, blue) < 90
                        else "censoring"
                        if red > 195
                        else "progression"
                    ) == r["event"]
                else:
                    assert 75 < red < 170 and green < 96 and blue > 115
        with ZipFile(raw / "oyag348_supplementary_data.zip") as arc:
            assert len(arc.namelist()) == 2
            with ZipFile(
                io.BytesIO(
                    arc.read(next(k for k in arc.namelist() if k.endswith(".docx")))
                )
            ) as g:
                text = norm(E.fromstring(g.read("word/document.xml")))
                for term in ["Right Atrium", "Dedifferentiated Chondrosarcoma", "46.8"]:
                    assert term in text
        assert "≥10" in (raw / "fda").read_text()
        assert "sarcomatous transformation of chondromatosis" in norm(
            E.parse(raw / "dulan").find(".//body")
        )
        assert "effector memory cells (EMC)" in norm(
            E.parse(raw / "PMC11099233").find(".//body")
        )
        for k, term in [
            ("PMC2395351.1.pdf", "17/27"),
            ("PMC2395634.1.pdf", "5.8 months"),
            ("PMC13754409.1.pdf", "60 (75%)"),
        ]:
            assert term in " ".join(
                check_output(
                    ["pdftotext", "-layout", str(raw / k), "-"], text=True
                ).split()
            ), term
    print("Mixed trial, imaging and safety checks passed")


test()
