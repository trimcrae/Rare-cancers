"""Audit surgical cohort claims. Optional cache mode re-reads XML and XLSX."""

import csv
import hashlib
import io
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent

# Counts are ordered by fully mature TLS status, negative then positive.
# Keys are 1-based tr indices in Table 1, including headers.
SELECTED = {
    35: (22, 17),
    37: (49, 23),
    38: (74, 73),
    40: (30, 13),
    41: (41, 35),
    42: (52, 48),
    65: (41, 31),
    68: (10, 22),
    70: (73, 60),
    71: (50, 36),
    73: (10, 9),
    74: (38, 22),
    75: (2, 5),
    77: (8, 16),
    78: (36, 27),
    79: (12, 6),
    80: (67, 47),
}
# Supplement cells by sheet and row. Values ordered by the given column letters.
SHEETS = {
    3: ("FH", {5: (21, 26), 6: (22, 12), 7: (13, 2), 8: (56, 40)}),
    4: (
        "B",
        {6: (165,), 11: (103,), 19: (17,), 20: (16,), 21: (54,), 22: (96,), 25: (183,)},
    ),
    5: (
        "BDF",
        {
            15: (10, 47, 57),
            16: (26, 35, 61),
            17: (51, 14, 65),
            27: (0, 14, 137),
            28: (0, 82, 82),
            29: (123, 96, 219),
        },
    ),
    7: ("B", {13: (84,), 14: (42,), 16: (69,), 17: (57,), 18: (126,)}),
    9: ("CDE", {5: (55, 29, 84), 7: (14, 28, 42), 9: (69, 57, 126)}),
}


def chi2(data):
    # Pearson statistic with two columns. Compute chi-squared tail via the gamma recurrence.
    n, m = (sum(col) for col in zip(*data, strict=True))
    tot = n + m
    x = sum((a * m - b * n) ** 2 / ((a + b) * n * m) for a, b in data)
    df = len(data) - 1
    z = x / 2
    shape = 1 if df % 2 == 0 else 0.5
    p = math.exp(-z) if shape == 1 else math.erfc(math.sqrt(z))
    while shape < df / 2:
        p += math.exp(-z) * z**shape / math.gamma(shape + 1)
        shape += 1
    return x, p, tot


def numerical():
    died, other, cancer, unknown = (sum(SELECTED[i]) for i in (71, 73, 74, 75))
    assert all(
        sum(SELECTED[i][j] for i in (73, 74, 75)) == SELECTED[71][j] for j in [0, 1]
    )
    assert died == cancer + other + unknown == 86
    assert sum(SELECTED[70]) + died == 219
    assert [round(x * 100 / 219, 1) for x in (died, cancer, cancer + unknown)] == [
        39.3,
        27.4,
        30.6,
    ]
    assert round(100 * cancer / died, 1) == 69.8
    assert sum(SELECTED[35]) == 39
    (sn, sp), (cn, cp) = SELECTED[37], SELECTED[38]
    assert (sn + sp, cn + cp) == (72, 147)
    assert [
        round(100 * x / y, 1)
        for x, y in [(cp, sp + cp), (cn, sn + cn), (cp, cn + cp), (sp, sn + sp)]
    ] == [76, 60.2, 49.7, 31.9]
    assert round(chi2([(sn, sp), (cn, cp)])[1], 4) == 0.0131
    assert round(chi2([(sn, cn), (sp, cp)])[1], 4) == 0.0131
    assert round(chi2([SELECTED[i] for i in (40, 41, 42)])[1], 4) == 0.1295
    assert sum(SELECTED[65]) == 72
    assert sum(SELECTED[68]) == 32
    assert sum(SELECTED[77]) + 9 == 33
    assert tuple(a - b for a, b in zip(SELECTED[68], SELECTED[77], strict=True)) == (
        2,
        6,
    )
    assert tuple(sum(SELECTED[i][j] for i in range(77, 81)) for j in (0, 1)) == (
        123,
        96,
    )
    assert round(24 / 219 * 100, 1) == 11
    assert (round(100 * 22 / 96, 1), round(100 * 10 / 123, 1)) == (22.9, 8.1)
    assert round(chi2([(10, 22), (113, 74)])[1], 4) == 0.0021
    # Table 3 combined marker row, Wald consistency only.
    se = math.log(5.59 / 1.28) / (2 * 1.96)
    assert (
        abs(math.sqrt(5.59 * 1.28) - 2.68) < 0.01
        and round(math.erfc(math.log(2.68) / (math.sqrt(2) * se)), 3) == 0.009
    )
    s3, s4, s5, s9 = (SHEETS[i][1] for i in (3, 4, 5, 9))
    dense3 = sum(sum(s3[j]) for j in (5, 6))
    dense5 = s5[15][1] + s5[16][1]
    assert dense3 + sum(s3[7]) == sum(s3[8]) == dense5 + s5[17][1] == 96
    assert dense3 == 81 and dense5 == s5[28][1] == 82
    assert s5[27][2] - s5[27][1] == 123 and s5[27][0] == 0
    assert s5[27][2] + s5[28][2] == 219
    assert 183 - s4[19][0] == sum(s4[i][0] for i in (20, 21, 22)) == 166
    assert [
        round(100 * x / y, 1)
        for x, y in [
            (166, 183),
            (166, 219),
            (96, 166),
            (96, 219),
            (s4[6][0], 183),
            (s4[11][0], 183),
        ]
    ] == [90.7, 75.8, 57.8, 43.8, 90.2, 56.3]
    assert [sum(v) for v in zip(s9[5], s9[7], strict=True)] == list(s9[9])
    x, p, n = chi2([s9[5][:2], s9[7][:2]])
    assert n == 126 and round(math.sqrt(x / n), 2) == 0.30 and p < 0.001
    print(
        "86 deaths, 60 attributed to this cancer. Density subsets 81 and 82. Verified 32 any local, 24 local first and 33 composite by reported definition."
    )


def norm(e):
    return " ".join(" ".join(e.itertext()).split())


def workbook(path):
    with ZipFile(path) as z:
        xlsx = z.read(next(k for k in z.namelist() if k.endswith(".xlsx")))
    with ZipFile(io.BytesIO(xlsx)) as w:
        strings = [norm(r) for r in ET.fromstring(w.read("xl/sharedStrings.xml"))]
        result = {}
        for k in [2, 3, 4, 5, 6, 7, 9]:
            cells = {}
            sheet = ET.fromstring(w.read(f"xl/worksheets/sheet{k}.xml"))
            for c in sheet.iterfind(".//{*}c"):
                v = c.findtext("{*}v")
                if v:
                    cells[c.attrib["r"]] = (
                        strings[int(v)] if c.get("t") == "s" else v
                    ).strip()
            result[k] = cells
    return result


def archive(path, src):
    for k, r in src["receipts"].items():
        if "sha256" in r:
            assert hashlib.sha256((path / k).read_bytes()).hexdigest() == r["sha256"], k
    assert (path / "publisher-supp").read_bytes() == (path / "supp.zip").read_bytes()
    w = workbook(path / "supp.zip")
    for k, (cols, rows) in SHEETS.items():
        for i, counts in rows.items():
            got = tuple(int(w[k][c + str(i)]) for c in cols)
            assert got == counts, (k, i, got)
    a = ET.parse(path / "article.xml")
    label = "extraskeletal myxoid chondrosarcoma"
    assert len(list(a.iter("table-wrap"))) == 3
    assert all(
        label in norm(t.find("table-wrap-foot")).lower() for t in a.iter("table-wrap")
    )
    assert norm(a.getroot()).lower().count(label) == 3
    assert all(label in w[i][cell].lower() for i, cell in [(2, "A89"), (6, "A74")])
    body = norm(a.find("body"))
    web = " ".join(re.sub("<[^>]+>", " ", (path / "publisher").read_text()).split())
    for s in [
        "died of disease",
        "76.0% vs. 60.2%",
        "166/183",
        "24 (10.9%",
        "82/96",
        "33 events",
        "9 isolated regional nodal progressions",
    ]:
        assert s in body and s in web, s
    assert "death from any cause" in body and "date of diagnosis" in body
    rows = [[norm(c) for c in row] for row in next(a.iter("table-wrap")).iter("tr")]
    ntest = 0
    ncount = 0
    for i, row in enumerate(rows, 1):
        if i < 3:
            continue
        if not row[1]:
            data = []
            for entry in rows[i:]:
                if not entry[1]:
                    break
                data.append((int(entry[1]), int(entry[3])))
            if row[-1] != "NA":
                assert f"{chi2(data)[1]:.4f}" == row[-1], i
                ntest += 1
            continue
        neg, pos = int(row[1]), int(row[3])
        if i in SELECTED:
            assert (neg, pos) == SELECTED[i]
        assert neg + pos == int(w[2]["B" + str(i + 1)])
        n, m = (50, 36) if 73 <= i <= 75 else (123, 96)
        for x, d, v in [
            (neg, n, row[2]),
            (pos, m, row[4]),
            (neg + pos, n + m, w[2]["C" + str(i + 1)]),
        ]:
            assert abs(100 * x / d - float(v)) <= 0.05000001, (i, v)
        ncount += 1
    assert (ncount, ntest) == (60, 18)
    table3 = list(a.iter("table-wrap"))[2]
    assert [norm(x) for x in list(table3.iter("tr"))[68]][5:] == [
        "2.68",
        "1.28",
        "5.59",
        "0.009",
    ]
    assert (
        json.loads((path / "correction").read_text())["message"]["total-results"] == 0
    )
    assert not ET.parse(path / "pubmed").findall(".//CommentsCorrections")
    assert json.loads((path / "pmsearch").read_text())["esearchresult"]["idlist"] == [
        "42279277"
    ]
    assert json.loads((path / "eplinks").read_text())["linksets"][0]["linksetdbs"][0][
        "links"
    ] == ["42792676"]
    assert [
        x["doi"].split("doi.org/")[1]
        for x in json.loads((path / "oc").read_text())["results"]
    ] == [src["downstream"]["doi"]]
    c = ET.parse(path / "citing.xml")
    ids = [r.get("id") for r in c.iter("ref") if "Beyond Surgical Margins" in norm(r)]
    assert len(ids) == 1
    citations = [
        norm(p) for p in c.iter("p") if any(t.get("rid") in ids for t in p.iter("xref"))
    ]
    assert len(citations) == 1 and "organized antitumor immune activity" in citations[0]
    print(
        "Checked 60 counts, 180 percentages, 18 tests, supplementary cells, public versions, and citing passage."
    )


if __name__ == "__main__":
    src = json.loads((HERE / "sources.json").read_text())
    numerical()
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]), src)
    entries = list(csv.DictReader((HERE / "checks.csv").open()))
    assert len(entries) == len({x["id"] for x in entries}) == 19
    assert all(x["report"] == src["doi"] for x in entries[:-1])
    assert entries[-1]["report"] == src["downstream"]["doi"]
