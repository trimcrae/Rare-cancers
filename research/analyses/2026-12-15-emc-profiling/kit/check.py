"""Check reported distant relapses and distinguish treatment histories."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from lxml import etree, html

BASE = Path(__file__).resolve().parent


def text(x):
    return " ".join(" ".join(x.itertext()).split())


def pdf(path):
    return subprocess.check_output(["pdftotext", "-layout", path, "-"]).decode()


def extract(d):
    s = pdf(d / "ijms-19-01855-s001.pdf").split("Table S2.")[0]
    return [
        list(m)
        for m in re.findall(
            r"^\s*#(\d+)\s*\*?\s+Y\s+.*?\s+(Y \([a-z, LN]+\)|UKN|N)\s*$",
            s,
            re.MULTILINE,
        )
    ]


def pub(d, k):
    return [
        {
            "url": "https://pubmed.ncbi.nlm.nih.gov/"
            + x.findtext("MedlineCitation/PMID")
            + "/",
            "title": text(x.find(".//ArticleTitle")),
        }
        for x in etree.parse(str(d / k)).xpath("//PubmedArticle")
    ]


def check(d, a, rows):
    for k, m in a["retrieval"].items():
        if "sha256" in m:
            assert hashlib.sha256((d / k).read_bytes()).hexdigest() == m["sha256"], k
    for k in ("puba", "kitcita"):
        assert pub(d, k) == a[k]
    assert extract(d) == rows

    def article(n):
        return etree.parse(str(d / n))

    def body(n):
        return text(article(n).find("body"))

    it = "PMC6073125"
    for p in (body(it), text(html.parse(str(d / "mdpi")).getroot())):
        assert "never received imatinib" in p
        assert "treated with sunitinib with a prolonged response" in p
        assert "other mutated case in addition to sample #1" in p
    assert "p.D579del" in body(it)
    m = body("PMC8395296")
    for term in (
        "multiple bilateral pulmonary metastases",
        "NR4A3 gene region rearrangement",
        "1669 T>G",
        "subsequently treated with imatinib",
        "stable for 3 years",
    ):
        assert term in m, term
    assert "RECIST" not in m
    assert "but was not administered sunitinib" in body("PMC9052449")
    assert "Urbini" in text(article("PMC9052449").xpath("//ref")[19])
    assert "Sustained response to imatinib" in text(
        article("PMC9052449").xpath("//ref")[22]
    )
    assert "sunitinib" in body("sunit")
    assert "E554K mutation was detected in 2/48 cases" in text(
        article("puba").getroot()
    )
    for k in ("huangdocx", "h2", "h3", "h4", "h5", "h6", "h7", "h8"):
        with ZipFile(d / k) as z:
            doc = text(etree.fromstring(z.read("word/document.xml")))
            assert not re.search("sunitinib|imatinib|E554K", doc, re.IGNORECASE)
    with ZipFile(d / "h8") as z:
        hs = text(etree.fromstring(z.read("word/document.xml")))
        assert "EMC20" in hs and not re.search("KIT|sunitinib|imatinib", hs)
    op = pdf(d / "ovarypdf")
    assert (
        "received additional treatment" in op
        and "didn" in op.split("received additional treatment")[0][-10:]
    )
    assert "1727 T > C" in op
    assert json.loads((d / "ocr").read_text())["message"]["total-results"] == 0
    print("Original articles, references and supplemental data checked.")


if __name__ == "__main__":
    a = json.loads((BASE / "sources.json").read_text())
    rows = list(csv.reader((BASE / "relapse.csv").open()))[1:]
    assert [int(x) for x, y in rows] == list(range(1, 21))
    assert Counter(y for _, y in rows) == Counter(
        {
            "Y (lung)": 8,
            "Y (lung, LN)": 1,
            "Y (abdomen)": 1,
            "Y (LN)": 1,
            "N": 7,
            "UKN": 2,
        }
    )
    assert rows[0] == ["1", "Y (abdomen)"]
    assert len(a["puba"]) == 12 and len(a["kitcita"]) == 7
    if len(sys.argv) > 1:
        check(Path(sys.argv[1]), a, rows)
    print(
        "Urbini Table S1, 20 patients. Nine lung histories. KIT case 1 lists abdomen."
    )
