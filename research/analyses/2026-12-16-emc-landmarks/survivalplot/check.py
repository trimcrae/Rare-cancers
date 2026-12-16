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


def span(lo, hi):
    s = [
        100 * (784.5 + j - y) / (323 + j - i)
        for y in [lo, hi]
        for i, j in product([-4, 4], repeat=2)
    ]
    return min(s), max(s)


assert span(610, 625)[1] < 57.5 and span(595, 598)[0] < 58 < span(595, 598)[1]
assert 10 + (659 - 629) / 14.6 < 12.1 and 10 + (774 - 629) / 14.6 > 19.9
if len(sys.argv) == 2:
    import numpy as np
    from PIL import Image

    raw = Path(sys.argv[1])
    verify(raw)
    x = np.array(Image.open(raw / "fig2").convert("RGB")).astype(int)
    assert x.shape == (867, 800, 3)
    for start, end, lo, hi in [(625, 650, 590, 603), (659, 774, 610, 625)]:
        z = x[535:690, start : end + 1, :]
        mask = (z[:, :, 2] - z[:, :, 0] > 20) & (z[:, :, 0] < 200)
        assert mask.any(axis=0).all()
        y = np.where(mask)[0] + 535
        print(start, end, y.min(), y.max(), span(y.min(), y.max()))
        assert lo <= y.min() <= y.max() <= hi
