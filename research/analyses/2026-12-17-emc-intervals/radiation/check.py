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


def verify(raw):
    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    return book


import io
import zipfile
from math import comb, erfc, log, sqrt
from statistics import mean, median, stdev

pmids = [
    "36343656",
    "37345191",
    "38243293",
    "38849448",
    "39717535",
    "42279277",
    "21398051",
    "26880867",
    "41579133",
]
keys = [
    "9817485",
    "10216760",
    "10797984",
    "11161510",
    "11663967",
    "13255587",
    "4241354",
    "4735941",
    "13158947",
]
checks = read("checks.csv")
coverage = read("coverage.csv")
assert list(checks[0]) == [
    "id",
    "report",
    "stream",
    "domain",
    "locator",
    "reported",
    "test",
    "status",
    "reader_guidance",
    "root",
]
assert list(coverage[0]) == ["record", "area", "locator", "assessment", "outcome"]
assert len(checks) == 26 and all(
    row["id"] == f"radverify-{n:02}"
    and all(row.values())
    and row["status"]
    in {"compatible", "conflict_as_printed", "conditional", "unresolved"}
    for n, row in enumerate(checks, 1)
)
assert {r["report"] for r in checks} == {"pmid:" + p for p in pmids}
assert all(
    all(r.values()) and r["outcome"] in {"Checked", "Unresolved", "Not applicable"}
    for r in coverage
)
for p in pmids:
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + p} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "results",
        "linked sources",
    }


def fisher(k, n, total, N):
    def weight(i):
        return comb(total, i) * comb(N - total, n - i)

    return sum(
        weight(i) for i in range(min(n, total) + 1) if weight(i) <= weight(k)
    ) / comb(N, n)


assert 27 + 61 == 88 and round(8800 / 120) == 73 and round(8800 / 97) == 91
assert (
    2 + 5 + 2 == 9
    and 13 + 21 + 1 == 35
    and 12 + 50 == 62
    and 15 + 50 == 65
    and 30 * 2 == 60
)
assert fisher(2, 11, 6, 35) == 1 and fisher(1, 13, 6, 35) > 0.05
assert (
    sum([77, 34, 32, 16, 16, 14, 5, 4])
    == 94 + 62 + 30 + 12
    == 103 + 95
    == 122 + 76
    == 198
)
assert 9 + 6 + 4 == 19 and 13 - 9 == 4 and 3 + 2 + 1 + 1 == 7
assert 7 + 2 + 4 == 13 and 8 + 2 == 10
assert (
    median([103, 96, 103, 59, 80, 53, 76, 14, 52, 85, 77, 28, 30, 7, 39, 87, 36, 18])
    == 56
)
assert median([951, 142, 146, 132, 48, 947, 102]) == 142
hist = [
    [1, 6, 15, 24, 13, 3, 22, 12, 13, 9, 4, 7, 16, 71, 5, 4],
    [0, 4, 12, 12, 8, 3, 8, 6, 6, 3, 4, 3, 8, 29, 2, 2],
    [1, 6, 15, 22, 13, 3, 18, 11, 11, 9, 4, 7, 13, 59, 5, 3],
    [0, 0, 0, 2, 0, 0, 4, 1, 2, 0, 0, 0, 3, 12, 0, 1],
]
assert [sum(r) for r in hist] == [225, 110, 200, 25]
assert all(a == c + d and b <= a for a, b, c, d in zip(*hist, strict=True))
gross = [0.13, 0.1, 0.14, 0.03, 0.04]
clinical = [0.14, 0.11, 0.07, 0.02, 0.04]
assert round(mean(gross) * 10, 2) == 0.88 and round(mean(clinical) * 10, 2) == 0.76
assert mean(gross) * 10 - 0.05 > 0.82 and abs(mean(clinical) * 10 - 0.74) < 0.05
for x, sd, se in [
    ([8.5, 29.3, 3.2, 3.9, 3.5], 11.18, 5),
    ([4, 8.8, 2.7, 4.1, 3.4], 2.41, 1.08),
]:
    assert round(stdev(x), 2) == sd and round(stdev(x) / sqrt(5), 2) == se
goals = [
    (92.69, 94.87, 2.3),
    (82.77, 85.04, 2.7),
    (7.92, 7.12, 10.6),
    (65.3, 61.58, 5.9),
    (99.06, 98.9, 0.16),
    (94.09, 94.57, 0.51),
    (52.08, 51.52, 1.08),
    (51.15, 50.82, 0.65),
    (0.13, 0, 200),
    (56.09, 51.54, 8.45),
    (0.34, 0, 200),
    (65.56, 63.45, 3.27),
    (87.12, 88.46, 1.53),
    (79.6, 81.19, 1.98),
    (50.05, 50.42, 0.74),
]
assert all(abs(200 * abs(a - b) / (a + b) - v) < 0.06 for a, b, v in goals)


def regression(t):
    out = []
    for tr in t.findall(".//tr"):
        z = [norm(c) for c in tr]
        for i in (1, 5):
            if len(z) < i + 4:
                continue
            try:
                h, l, u, p = map(float, [v.lstrip("< ") for v in z[i : i + 4]])
                if min(h, l, u) <= 0:
                    continue
            except ValueError:
                continue
            w = erfc(abs(log(h)) * 3.92 / log(u / l) / sqrt(2))
            out.append((h, l, u, p, w))
    return out


def model(t, n):
    x = regression(t)
    assert len(x) == n
    assert all(
        abs(h - sqrt(l * u)) < 0.025 and abs(p - w) < 0.016 for h, l, u, p, w in x
    )
    return x


def rows(t):
    return [[norm(c) for c in tr] for tr in t.findall(".//tr")]


def replay(raw):
    import openpyxl

    book = verify(raw)
    ts = []
    docs = []
    for j, (key, pid, nf, nt) in enumerate(
        zip(
            keys,
            pmids,
            [1, 7, 5, 5, 6, 3, 4, 3, 4],
            [4, 5, 5, 4, 8, 3, 2, 3, 2],
            strict=True,
        )
    ):
        root = E.parse(raw / ("PMC" + key))
        assert root.findtext('.//article-id[@pub-id-type="pmid"]') == pid
        doi = root.findtext('.//article-id[@pub-id-type="doi"]').lower()
        assert (
            json.loads((raw / f"{j}cross").read_bytes())["message"]["DOI"].lower()
            == doi
        )
        assert (
            json.loads((raw / f"{j}notice").read_bytes())["message"]["total-results"]
            == 0
        )
        assert book["items"][f"{j}notice"]["url"].endswith(
            "updates:" + doi + "&rows=10"
        )
        assert len(root.findall(".//graphic")) == nf
        assert (
            sum(
                k.startswith(f"{j}_")
                and k.endswith(".jpg")
                and r.get("sha256") is not None
                for k, r in book["items"].items()
            )
            == nf
        )
        ts.append(root.findall(".//table-wrap"))
        assert len(ts[-1]) == nt
        docs.append(norm(root.getroot()).lower())
    assert all(
        "extraskeletal myxoid chondrosarcoma" in docs[j] for j in [0, 1, 2, 3, 4, 5, 8]
    )
    assert all(
        "sarcoma with myxoid and chondroid features" in docs[j]
        and "nr4a3" not in docs[j]
        for j in [6, 7]
    )
    assert "Intermediate27" in norm(ts[0][0]) and "High61" in norm(ts[0][0])
    assert all(
        s in docs[1]
        for s in [
            "adjuvant rt was around 60 gy",
            "50 gy",
            "median age",
            "mean with standard error",
        ]
    )
    assert "4 (17)" in norm(ts[1][3])
    r = rows(ts[2][2])[2:]
    assert (
        len(r) == 20
        and sum("partly" in x[9].lower() for x in r) == 3
        and sum(x[9].startswith("NA") for x in r) == 2
    )
    assert all(float(x[7]) > 0.5 and x[-1] == "Nonpalpable" for x in r[:7])
    r = rows(ts[3][0])
    n = next(i for i, x in enumerate(r) if x[0] == "Angiosarcoma")
    assert [
        [int(x[k].split("/")[0]) for x in r[n : n + 16]] for k in range(1, 5)
    ] == hist
    assert "on the ptv" in docs[4] and "on the ctv" in docs[4]
    mats = [rows(t)[2:] for t in ts[4][2:]]
    assert [float(x) for x in mats[3][0][2::2]] == gross
    assert [float(x) for x in mats[3][1][2::2]] == clinical
    assert [m[3][1:3] for m in (mats[1], mats[4], mats[3])] == [
        ["0.59", "0.55"],
        ["0.58", "0.50"],
        ["0.48", "0.74"],
    ]
    assert [float(m[0][3]) for m in (mats[0], mats[1], mats[4], mats[5])] == [
        0.88,
        0.83,
        0.83,
        0.81,
    ]
    for i, m in enumerate(mats):
        assert [len([v for v in row[1:] if v]) for row in m] == [10] * 4 + [6] + [
            10
        ] * 3
        if i in (0, 1, 4, 5):
            assert (
                round(mean(float(x) * 10 for x in m[6][2::2]), 2)
                == {0: 0.44, 1: 1.12, 4: 1, 5: 1.38}[i]
            )
    with zipfile.ZipFile(raw / "4_mmc1.docx") as z:
        doc = E.fromstring(z.read("word/document.xml"))
        entries = [
            [norm(c).replace(" ", "") for c in row if c.tag.endswith("}tc")]
            for row in doc.iter()
            if row.tag.endswith("}tr")
        ]
        import re

        values = [
            tuple(float(re.match(r"[0-9.]+", x).group()) for x in row[i:j])
            for row in entries
            if row[0] != "ROI"
            for i, j in [(3, 5)]
        ]
        assert values == [v[:2] for v in goals]
    for t, n in zip(ts[5][1:], [43, 32], strict=True):
        model(t, n)
    with zipfile.ZipFile(next(raw.glob("5_*.zip"))) as z:
        w = openpyxl.load_workbook(
            io.BytesIO(z.read(next(k for k in z.namelist() if k.endswith(".xlsx")))),
            data_only=True,
        )
    for i, n in [(6, 39), (8, 3)]:
        table = E.Element("table")
        for row in w.worksheets[i - 1].values:
            tr = E.SubElement(table, "tr")
            for v in row:
                E.SubElement(tr, "td").text = str(v)
        x = model(table, n)
        if i == 8:
            assert all(l < 1 < u for _, l, u, *_ in x)
    r = [x for x in rows(ts[7][2]) if len(x) == 11 and x[0].isdigit()]
    assert len(r) == 18
    assert sum(x[4] == "Right flank" for x in r) == 2
    assert median(int(x[5]) for x in r) == 56
    assert sum("Positive" in x[-3:-1] for x in r) == 8
    assert sum(x[-1] == "Positive" for x in r) == 2
    assert sum("Positive" in x[-3:] for x in r) == 10
    assert sum(x[-3:] == ["NA"] * 3 for x in r) == 4
    assert "oligometastatic disease" in docs[8] and "n=9, 47%" in docs[8]
    assert "local control rate up to 78%" in (raw / "ab1ref51").read_text()
    assert (
        "30" in (raw / "ref4full").read_text()
        and "MRI" in (raw / "ref4full").read_text()
    )


if len(sys.argv) > 1:
    replay(Path(sys.argv[1]))
print(len(checks), "checks and", len(coverage), "coverage entries")
