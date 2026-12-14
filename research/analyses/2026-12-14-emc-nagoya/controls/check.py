"""Recalculate C-CAT Tables 1-3 and compare Table 4 histology markers."""

import csv
import json
import re
import subprocess
import sys
from hashlib import sha256
from math import comb
from pathlib import Path

base = Path(__file__).resolve().parent
header = [
    "table",
    "group",
    "N",
    "CR",
    "PR",
    "long_SD",
    "other_SD",
    "PD",
    "ORR_pct",
    "DCR_pct",
    "T4_marker_pct",
]


def text(e):
    return " ".join("".join(e.itertext()).split())


def extract(cache):
    from lxml import etree, html

    def tables(doc):
        return [
            [[text(c) for c in row] for row in t.xpath(".//tbody/tr")]
            for t in doc.xpath("//table")
        ]

    xml = etree.parse(str(cache / "PMC10859616"))
    web = html.parse(str(cache / "pmc"))
    data = tables(xml)
    assert data == tables(web)
    assert [
        text(th)
        for th in xml.xpath(
            '//table[ancestor::table-wrap[@id="cas16050-tbl-0004"]]//th'
        )
    ][1:] == ["Trabectedin", "Eribulin", "Pazopanib"]
    assert "8%/13% (OR: 0.5; p = 0.1)" in text(xml.getroot())
    markers = {r[0]: r[1:] for r in data[3][1:15]}
    assert len(markers) == 14
    assert not any(markers["Gastrointestinal stromal tumor"][:2])
    for i, t in enumerate(data[:3]):
        for name, *values in t:
            marker = markers.get(name, [""] * 3)[i]
            if marker:
                marker = re.fullmatch(r"◎ \(DCR (\d+)%\)", marker)[1]
            yield [
                str(i + 1),
                name.replace("‐", "-"),
                *(v.rstrip("%") for v in values),
                marker,
            ]


def verify(cache, rows):
    from lxml import etree

    for k, s in json.loads((base / "sources.json").read_text()).items():
        if s.get("status") == 200:
            raw = (cache / k).read_bytes()
            assert len(raw) == s["bytes"] and sha256(raw).hexdigest() == s["sha256"]
    assert list(extract(cache)) == rows
    # Page positions and alignment in layout-preserving text, also visually checked.
    pages = (
        subprocess.check_output(["pdftotext", "-layout", str(cache / "pdf"), "-"])
        .decode()
        .replace("\xad", "")
        .split("\f")
    )

    def line(idx, prefix):
        return next(s for s in pages[idx].splitlines() if s.strip().startswith(prefix))

    for i in range(3):
        row = next(v for v in rows if v[:2] == [str(i + 1), "Other sarcoma"])
        assert line(i + 6, "Other sarcoma").replace("%", "").split()[2:] == row[2:10]
    headings = line(10, "Trabectedin")
    other = line(10, "Other sarcoma")
    assert other.index("◎ (DCR 26%)") == headings.index("Trabectedin")
    assert other.index("◎ (DCR 29%)") == headings.index("Pazopanib")
    assert "(" not in other[headings.index("Eribulin") : headings.index("Pazopanib")]
    assert line(8, "Non-liposarcoma").split()[1:] == [
        "182",
        "3",
        "18",
        "25",
        "74",
        "61",
        "12%",
        "25%",
    ]
    assert line(7, "L-sarcoma (lipo/leio)").split()[2:] == [
        "123",
        "0",
        "9",
        "18",
        "41",
        "55",
        "8%",
        "22%",
    ]
    assert line(7, "Non-L-sarcoma").split()[1:] == [
        "122",
        "1",
        "16",
        "10",
        "34",
        "61",
        "13%",
        "22%",
    ]
    assert "Document is current" in (cache / "mark").read_text()
    assert json.loads((cache / "updates").read_text())["message"]["total-results"] == 0
    assert json.loads((cache / "pubquery").read_text())["esearchresult"]["idlist"] == [
        "38115234"
    ]
    assert not etree.parse(str(cache / "pubmed")).xpath("//CommentsCorrections")
    print("Cache, XML, PMC HTML, PDF spot checks and correction checks passed.")


def pct(k, n):
    return (200 * k + n) // (2 * n)


def fisher(x):
    # Hold fixed 26 responses in 123 + 122 people.
    w = [comb(123, i) * comb(122, 26 - i) for i in range(27)]
    return sum(p for p in w if p <= w[x]) / sum(w)


def check(rows, histology):
    assert len(rows) == 57
    bad_n, bad_orr, bad_marker, blank = [], [], [], []
    vals = {}
    marks = 0
    for i, label, *cells, mark in rows:
        key = (int(i), label)
        assert key not in vals
        vals[key] = list(map(int, cells))
        n, c, p, l, s, d, o, r = vals[key]
        if n != c + p + l + s + d:
            bad_n.append(key)
        if pct(c + p, n) != o:
            bad_orr.append(key)
        assert pct(c + p + l, n) == r
        if mark:
            marks += 1
            if int(mark) != r:
                bad_marker.append(key)
        if not mark and label in histology and 4 * (c + p + l) >= n:
            blank.append(key)
    assert bad_n == [(3, "Non-liposarcoma")]
    assert bad_orr == [(2, "L-sarcoma (lipo/leio)"), (2, "Non-L-sarcoma")]
    assert marks == 12 and bad_marker == [(1, "Other sarcoma")]
    assert blank == [
        (1, "Alveolar soft part sarcoma"),
        (1, "Rhabdomyosarcoma"),
        (2, "Other sarcoma"),
        (3, "Rhabdomyosarcoma"),
    ]
    # Ask which integer sample-size floors reproduce the pattern if one marker moves.
    aligned = {(int(i), g) for i, g, *_, marker in rows if marker}
    aligned.remove((1, "Other sarcoma"))
    aligned.add((2, "Other sarcoma"))

    def eligible(floor):
        return {
            k
            for k, (n, c, p, l, *_) in vals.items()
            if k[1] in histology and n >= floor and 4 * (c + p + l) >= n
        }

    assert [m for m in range(1, 63) if eligible(m) == aligned] == [5, 6]
    for i in (1, 2, 3):
        totals = vals[i, "Total"][:6]
        hh = [r[:6] for (t, g), r in vals.items() if t == i and g in histology]
        assert [sum(col) for col in zip(*hh)] == totals
        for a, b in [
            ("Translocation-related sarcoma (TRS)", "Non-TRS"),
            ("L-sarcoma (lipo/leio)", "Non-L-sarcoma"),
        ]:
            assert [x + y for x, y in zip(vals[i, a][:6], vals[i, b][:6])] == totals
    assert [
        a - b for a, b in zip(vals[3, "Total"][:6], vals[3, "Liposarcoma"][:6])
    ] == [182, 3, 18, 25, 75, 61]
    assert vals[3, "Non-L-sarcoma"][4] + vals[3, "Leiomyosarcoma"][4] == 75
    n, c, p, l, s, d, *_ = vals[3, "Non-liposarcoma"]
    assert n - c - p - l - d == 75 and s == 74
    assert [
        pct(sum(vals[i, "Other sarcoma"][1:4]), vals[i, "Other sarcoma"][0])
        for i in range(1, 4)
    ] == [5, 26, 29]
    assert pct(sum(vals[1, "Other sarcoma"][1:5]), 19) == 32
    assert [x for x in range(27) if pct(x, 123) == 8 and pct(26 - x, 122) == 13] == [10]
    assert vals[2, "L-sarcoma (lipo/leio)"][:3] == [123, 0, 9]
    assert vals[2, "Non-L-sarcoma"][:3] == [122, 1, 16]
    assert round(fisher(9), 5) == 0.10134 and round(fisher(10), 5) == 0.22052
    print("Verified 57 rows, 12 markers, and reproduced the three discrepancies.")


if __name__ == "__main__":
    with (base / "counts.csv").open() as f:
        fields, *rows = csv.reader(f)
    assert fields == header
    histology = {
        r[1]
        for r in rows
        if r[0] == "3"
        and r[1]
        not in [
            "Liposarcoma",
            "Non-liposarcoma",
            "L-sarcoma (lipo/leio)",
            "Non-L-sarcoma",
            "Translocation-related sarcoma (TRS)",
            "Non-TRS",
            "Total",
        ]
    }
    assert len(histology) == 14
    check(rows, histology)
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]), rows)
