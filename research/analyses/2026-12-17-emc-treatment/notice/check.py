"""Verify transcribed comparisons. Supply the cache path to extract tables and figure data."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from statistics import median
from xml.etree import ElementTree as ET
from zipfile import ZipFile

BASE = Path(__file__).resolve().parent
RECEIPTS = json.loads((BASE / "sources.json").read_text())
REPORTS = [
    ("n", "31168580", "PMC6683855", "10.1093/annonc/mdz170"),
    ("a", "31081028", "PMC6637376", "10.1093/annonc/mdz124"),
]
CENTERS = [
    4818,
    3296,
    3090,
    2970,
    2112,
    1948,
    1940,
    1803,
    1536,
    1429,
    1384,
    1232,
    1057,
    1013,
    903,
    767,
    746,
    700,
    618,
    547,
    489,
    471,
    350,
    260,
    163,
    142,
]
MARGINS = [
    [3113, 3208, 1659, 7917],
    [5280, 2388, 417, 1869],
    [4693, 2492, 981, 7731],
    [5643, 2170, 302, 1839],
]
HR = [0.654, 0.843, 0.681]
DISEASE = re.compile(r"extraskeletal|myxoid chondrosarc|NR4A3|\bEMC\b", re.IGNORECASE)


def text(n):
    return " ".join("".join(n.itertext()).split())


def read(name):
    with (BASE / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def percentage(a, b):
    return round(100 * a / b, 1)


def offline():
    rows = read("checks.csv")
    assert [r["id"] for r in rows] == [f"notice-{i:02}" for i in range(1, 19)]
    assert [r["id"] for r in rows if r["status"] == "publicly_corrected"] == [
        "notice-02"
    ]
    assert rows[1]["root"] == rows[3]["root"] == "notice-fig"
    assert all(all(r.values()) for r in rows)
    assert {r["stream"] for r in rows} == {"mixed_context", "downstream"}
    assert len(read("passages.csv")) == 4
    for tag, pid, _, doi in REPORTS:
        assert pid in RECEIPTS["identifiers"] and doi in RECEIPTS["identifiers"]
        assert sum(r["report"] == doi for r in rows) == (3 if tag == "n" else 15)
        assert {
            r["area"] for r in read("coverage.csv") if r["record"] == "PMID:" + pid
        } == {"text", "tables", "figures", "supplements", "results", "linked sources"}
    total = sum(CENTERS)
    assert len(CENTERS) == 26 and total == 35784 == 47023 - 11239
    n = total - 6287
    assert n == 29497 and n - 29467 == 30
    assert 14661 + 14886 - n == 50 and 19490 + 6043 + 4494 - n == 530
    assert total - 27952 - 3652 == 4180 and [
        round(x * 100 / total, 2) for x in [4180, 4310]
    ] == [11.68, 12.04]
    n_nonmet = 23327
    assert n - 3603 == 25894 == 23006 + 2888 and 23006 < n_nonmet < n - 3603
    out, inside, finalout, finalin = map(sum, MARGINS)
    assert out == finalout == 15897 and inside == finalin == 9954
    operated = out + inside
    assert operated == 25851 and n - operated == 3646
    assert 15896 + inside + 3647 == n and percentage(15896, n) == 53.9
    assert percentage(inside, n) == percentage(9949, n) == 33.7
    assert percentage(inside, operated) == 38.5
    assert [percentage(i, out) for i in MARGINS[0]] == [19.6, 20.2, 10.4, 49.8]
    assert round((2498 / out) / (616 / inside), 2) == 2.54
    assert [round(v, 2) for v in HR] == [0.65, 0.84, 0.68]
    assert 0.618 < HR[2] < 0.749
    assert all(a > b for a, b in [(1.766, 1.537), (3.153, 2.467)])


def figure(raw):
    from PIL import Image

    # Compare offsets between colored lines at four interior x positions.
    # This tests duplication, without estimating survival from the curves.
    with Image.open(raw / "afig") as f:
        assert f.size == (794, 965)

        def gap(x, top):
            green = []
            blue = []
            for y in range(top, top + 125):
                r, g, b = f.getpixel((x, y))
                if g - b > 30 and g - r > 75:
                    green.append(y)
                if b - g > 30 and b - r > 75:
                    blue.append(y)
            return median(blue) - median(green)

        for x in [607, 653, 701, 742]:
            assert gap(x, 20) > gap(x, 660) + 5


def supplement(raw):
    with ZipFile(raw / "adoc") as doc:
        assert len([n for n in doc.namelist() if n.startswith("word/media/")]) == 3
        xml = ET.fromstring(doc.read("word/document.xml"))
    assert not DISEASE.search(text(xml))
    counts = []
    for para in xml.findall(".//{*}p"):
        row = (
            "".join(
                (x.text or "")
                if x.tag.endswith("}t")
                else "\t"
                if x.tag.endswith("}tab")
                else ""
                for x in para.iter()
            )
            .strip()
            .split("\t")
        )
        if len(row) >= 3 and row[-2].isdigit():
            counts.append(int(row[-2]))
    assert counts == CENTERS


def tables(d):
    choices = [
        [[text(x) for x in tr] for tr in table.findall(".//tr")]
        for table in d.findall(".//table-wrap")
    ]
    assert len(choices) == 5
    a, _, c, _, e = choices

    def count(r, i):
        return int(r[i].split("(")[0].replace(" ", ""))

    def section(start, n):
        j = next(i for i, r in enumerate(a) if r[0] == start)
        return [sum(count(x, k) for x in a[j : j + n]) for k in [1, 2, 3]]

    for start, length in [("Leiomyosarcoma", 12), ("<18", 6), ("No", 3)]:
        assert section(start, length) == [35784, 29497, 9954]
    assert section("Male", 2) == [35784, 29547, 9954]
    assert section("Deep seated", 3) == [35784, 30027, 9954]
    assert section("Chondrosarcoma", 1) == [1136, 901, 454]
    assert section("Yes", 1) == [4180, 3603, 701]
    m = [r for r in c if r[0] in {"R0", "R1", "R2", "Unknown"}]
    assert [
        [count(r, k) for r in m[j : j + 4]] for j in [0, 4] for k in [1, 2]
    ] == MARGINS
    assert m[2][1] == "1659 (8.5)" and m[3][1] == "7917 (50.0)"
    assert [r[1:3] for r in c if r[0] == "Reoperation"] == [
        ["2498 (15.7)", "616 (6.2)"]
    ]
    assert [float(r[1]) for r in e if r[0] == "Surgery in a NETSARC center"] == HR
    assert [float(r[1]) for r in e if r[0] == "NF1"] == [1.748, 1.537, 2.467]
    assert [float(r[1]) for r in e if r[0] == "Metastases at diagnosis"] == [
        1.766,
        3.153,
    ]
    body = text(d.find("body"))
    abstract = text(d.find(".//article-meta/abstract"))
    assert all(
        a in body
        for a in [
            "29 467",
            "29 497",
            "15 896",
            "23 327",
            "0.64, 0.83, and 0.68",
            "Disease-free survival",
        ]
    )
    assert all(a in abstract for a in ["4310", "9949", "0.681"])


def replay(raw):
    for key, v in RECEIPTS["items"].items():
        if "sha256" in v:
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == v["sha256"]
            ), key

    def data(k):
        return json.loads((raw / k).read_bytes())

    links = ET.parse(raw / "both")
    pairs = [
        (x.get("RefType"), x.findtext("PMID"))
        for x in links.findall(".//CommentsCorrections")
    ]
    assert ("ErratumFor", "31081028") in pairs and ("ErratumIn", "31168580") in pairs
    assert {b for a, b in pairs if a == "CommentIn"} == {
        r["record"].split(":")[1] for r in read("passages.csv")[1:]
    }
    for tag, pid, k, doi in REPORTS:
        d = ET.parse(raw / k)
        assert {pid, k, doi} <= {
            text(a) for a in d.findall(".//article-meta/article-id")
        }
        assert not DISEASE.search(text(d.find("body")))
        assert data(tag + "cross")["message"]["DOI"].lower() == doi
        assert (
            data("nnotice" if tag == "n" else "anotice2")["message"]["total-results"]
            == 0
        )
        if tag == "n":
            assert "Figure 1F was identical to 1D" in text(d.find("body"))
            assert any("31081028" in text(r) for r in d.findall(".//related-article"))
        else:
            assert any("31168580" in text(r) for r in d.findall(".//related-article"))
            tables(d)
    supplement(raw)
    figure(raw)
    hits = []
    for j in range(5):
        papers = ET.parse(raw / f"cited{j}").findall("PubmedArticle")
        for q in papers:
            s = text(q.find(".//ArticleTitle"))
            if q.find(".//Abstract") is not None:
                s += " " + text(q.find(".//Abstract"))
            if re.search(
                r"myxoid chondrosarc|chondrosarc.*?myxoid|NR4A3|\bEMC\b",
                s,
                re.IGNORECASE,
            ):
                hits.append(q.findtext(".//PMID"))
    assert hits == ["32612944"]
    assert sum(len(data(x)["results"]) for x in ["arefs", "arefs2"]) == 354
    assert len(data("nrefs")["results"]) == 55
    chi = ET.parse(raw / "PMC7308468")
    assert "10.1093/annonc/mdz124" in text(chi.find('.//ref[@id="B16"]'))
    p = chi.find('.//xref[@rid="B16"]/..')
    assert "incomplete or marginal surgery" in text(p)
    assert [x.get("rid") for x in p.findall("xref")][:3] == ["B16", "B17", "B18"]


if __name__ == "__main__":
    offline()
    if len(sys.argv) > 1:
        replay(Path(sys.argv[1]))
    print(
        "Verified the NETSARC correction and comparison records",
        "with source extraction" if len(sys.argv) > 1 else "from transcriptions",
    )
