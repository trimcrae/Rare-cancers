"""Compare raw histology, fusion results and final categories. AI source audit only."""

import csv
import hashlib
import json
import re
import sys
import zipfile
from collections import Counter
from io import BytesIO
from pathlib import Path

import openpyxl
from lxml import etree as et
from lxml import html

here = Path(__file__).resolve().parent
emc = "extraskeletal myxoid chondrosarcoma"
nos = "sarcoma, not otherwise specified"


def txt(el):
    return " ".join(" ".join(el.itertext()).split())


def cell(v):
    name, count = re.fullmatch(
        r"(.+?)\s*\(n\s*=\s*(\d+)\)", " ".join(v.split())
    ).groups()
    return name.lower(), int(count)


def read_jin(folder):
    wb = openpyxl.load_workbook(BytesIO((folder / "PMC12076812_3").read_bytes()))
    s = wb["Supp. table 4"]
    assert [c.value for c in s[2]] == [
        "Initial pathological diagnosis",
        "Histology-specific fusions",
        "Final diagnosis",
    ]
    assert len(wb.sheetnames) == 9

    def merged(j, i):
        q = s.cell(j, i)
        if q.value:
            return q.value, j
        parents = [g for g in s.merged_cells.ranges if q.coordinate in g]
        assert len(parents) == 1 and parents[0].min_col == i
        first = parents[0].min_row
        return s.cell(first, i).value, first

    vals = []
    for j in range(3, s.max_row + 1):
        a, initial_row = merged(j, 1)
        c, final_row = merged(j, 3)
        i, k = cell(a)
        f, l = cell(c)
        g, n = cell(s.cell(j, 2).value)
        vals.append([j, initial_row, i, k, g, n, final_row, f, l])
    rr = list(wb["Supp. table 5"].values)[10:]
    assert next(row for row in rr if row[1] == "EMC")[2] == 2
    assert sorted({v[1]: v[3] for v in vals}.values()) == sorted(r[2] for r in rr)
    return [list(map(str, v)) for v in vals]


def hu(folder):
    with zipfile.ZipFile(folder / "PMC9128172_9") as z:
        x = et.fromstring(z.read("word/document.xml"))

    def rows(tab):
        return [
            [txt(c) for c in r.xpath('./*[local-name()="tc"]')]
            for r in tab.xpath('./*[local-name()="tr"]')
        ]

    tabs = x.xpath('//*[local-name()="tbl"]')
    s2, s5 = rows(tabs[1]), rows(tabs[4])
    assert s2[24][0].lower() == emc and s2[24][1] == "2"
    assert s5[0][-2:] == ["Diagnosis", "Treatment"] and len(s5) == 54
    assert s5[22][0].lower() == emc and s5[22][1] == "2"
    assert s5[23][:2] == ["", ""]
    assert all(
        v[2] == "TAF15-NR4A3"
        and v[-2:] == ["√", ""]
        and v[-3].replace(" ", "") == "Notdone"
        for v in s5[22:24]
    )
    assert sum("NR4A3" in row[2] for row in s5) == 2
    marked = [row[2] for row in s5 if row[-1] == "√"]
    assert len(marked) == 9 and all("ALK" in v or "NTRK" in v for v in marked)


def scan(folder):
    pm = set()
    for key, num in (("q0", 99), ("q1", 32)):
        ids = json.loads((folder / key).read_text())["esearchresult"]["idlist"]
        doc = et.parse(str(folder / (key + "a")))
        assert len(ids) == num and set(ids) == {
            a.findtext("./MedlineCitation/PMID") for a in doc.findall("PubmedArticle")
        }
        pm.update(
            a.text
            for a in doc.xpath('//PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]')
        )
    ids = json.loads((folder / "pmc").read_text())["esearchresult"]["idlist"]
    assert len(ids) == 45
    pm.update("PMC" + p for p in ids)
    for name in sorted(pm):
        if (folder / name).exists():
            doc = et.parse(str(folder / name))
            body = doc.find("body")
            kind = "xml"
        else:
            suffix = "html" if (folder / (name + "html")).exists() else "ht"
            doc = html.parse(str(folder / (name + suffix)))
            body = doc.find(".//article")
            kind = "html"
        if body is None:
            yield [name, "unavailable", ""]
        else:
            n = len(
                re.findall(
                    r"extra[- ]?skeletal myxoid|\bES?MCS?\b|\bNR4A3\b|myxoid chondrosarcoma",
                    txt(body),
                    re.IGNORECASE,
                )
            )
            yield [name, kind, str(n)]


def audit(rows):
    sizes = {}
    totals = Counter()
    pairs = Counter()
    paths = Counter()
    for j, a, i, k, g, n, c, f, l in rows:
        for col, x, y in [("initial", a, k), ("final", c, l)]:
            sizes[col, x] = int(y)
            totals[col, x] += int(n)
        pairs[i == f, g != "negative", i == nos] += int(n)
        if emc in (i, f) or "nr4a3" in g:
            paths[i, g, f] += int(n)
    assert totals == sizes and sum(totals.values()) == 2 * 788
    assert sum(1 for k, _ in sizes if k == "initial") == 37
    assert pairs == {
        (False, True, False): 61,
        (False, True, True): 33,
        (False, False, False): 45,
        (True, False, True): 117,
        (True, False, False): 426,
        (True, True, False): 106,
    }
    assert paths == {
        (emc, "negative", "sarcoma, unclassified"): 2,
        ("chondrosarcoma", "taf15::nr4a3", emc): 1,
        ("myxoid liposarcoma", "ewsr1::nr4a3", emc): 1,
        (nos, "ewsr1::nr4a3", emc): 1,
    }
    assert (
        sum(
            int(n) for _, _, _, _, _, n, _, f, _ in rows if f == "sarcoma, unclassified"
        )
        == 43
    )
    print(
        "Jin, 788 across all three columns. Initial EMC 2, final EMC 3, retained 0. Label changes with positive fusion",
        61 + 33,
        "and with negative result",
        45,
    )


def raw(folder, src, rows, screen):
    for k, v in src.items():
        if "sha256" in v:
            data = (folder / k).read_bytes()
            assert (
                hashlib.sha256(data).hexdigest() == v["sha256"]
                and len(data) == v["bytes"]
            ), k
    for key in ("fig29079538", "fig29079541"):
        assert json.loads((folder / key).read_text())["doi"] == src[key]["doi"]
    assert rows == read_jin(folder)
    assert screen == list(scan(folder))
    hu(folder)
    for a, b in [
        ("PMC12076812_2", "fig29079538raw"),
        ("PMC12076812_3", "fig29079541raw"),
    ]:
        assert src[a]["sha256"] == src[b]["sha256"]
    checks = {
        "PMC12076812": ["94/788", "61/595", "105/788"],
        "PMC9128172": [
            "13/88",
            "40/53",
            "may be considered for the second‐line treatment in nine patients",
        ],
        "PMC9052449": ["not administered sunitinib", "10 months", "EWSR1-NR4A3"],
        "PMC6073125": [
            "never received imatinib",
            "sunitinib with a prolonged response",
        ],
        "PMC8395296": [
            "multiple bilateral pulmonary metastases",
            "Her disease has been stable for 3 years",
            "NR4A3 gene region rearrangement",
        ],
    }
    for name, phrases in checks.items():
        text = txt(et.parse(str(folder / name)).find("body"))
        assert all(v in text for v in phrases), name
    for name in (
        "PMC12076812cw",
        "PMC9128172cw",
        "PMC9052449cwretry",
        "PMC6073125cw",
        "PMC8395296cwretry",
    ):
        assert json.loads((folder / name).read_text())["message"]["total-results"] == 0
    korean = html.parse(str(folder / "PMC11124674ht"))
    assert "Extraskeletal myxoid chondrosarcoma 1" in [
        txt(r) for r in korean.xpath("//article//tr")
    ]
    assert "34 soft tissue sarcomas and five normal samples" in txt(
        korean.find(".//article")
    )
    chinese = html.parse(str(folder / "PMC9827227html"))
    assert "At the two-year follow-up" in txt(chinese.find(".//article"))
    print(
        "Source, supplementary and discovery checks passed. Figure readings require visual review."
    )


if __name__ == "__main__":
    rows = list(csv.reader((here / "flows.csv").open()))[1:]
    screen = list(csv.reader((here / "screen.csv").open()))[1:]
    src = json.loads((here / "sources.json").read_text())
    assert len(rows) == 118 and len({r[0] for r in screen}) == len(screen) == 125
    assert Counter(r[1] for r in screen) == {"xml": 107, "html": 17, "unavailable": 1}
    assert sum(bool(r[2]) and int(r[2]) > 0 for r in screen) == 57
    assert ["PMC12076812", "xml", "0"] in screen
    audit(rows)
    print(
        "XML/HTML availability",
        Counter(r[1] for r in screen),
        "with term",
        sum(bool(r[2]) and int(r[2]) > 0 for r in screen),
    )
    if len(sys.argv) > 1:
        raw(Path(sys.argv[1]), src, rows, screen)
