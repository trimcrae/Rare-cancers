"""Recompute reported units, optional direct comparisons from raw source receipts."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as et
from collections import Counter
from math import comb
from pathlib import Path

base = Path(__file__).resolve().parent


def table(name):
    with (base / f"{name}.csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


# Counts transcribed from each Table 1 row, in print order.
bins = [
    (31, 9, 2, 5, 12, 28, 90),
    (187, 9, 1, 1, 0, 11, 6),
    (20, 0, 0, 0, 0, 0, 0),
    (10, 1, 0, 0, 0, 1, 10),
    (20, 0, 0, 0, 0, 0, 0),
    (20, 0, 0, 0, 0, 0, 0),
    (15, 0, 0, 0, 0, 0, 0),
    (10, 0, 0, 0, 0, 0, 0),
    (20, 1, 0, 0, 0, 1, 5),
    (10, 3, 0, 0, 0, 3, 30),
    (5, 0, 0, 0, 0, 0, 0),
    (10, 0, 0, 0, 0, 0, 0),
    (10, 3, 0, 0, 0, 3, 30),
    (5, 0, 0, 0, 0, 0, 0),
    (5, 0, 0, 0, 0, 0, 0),
    (5, 0, 0, 1, 0, 1, 20),
    (22, 1, 1, 0, 0, 2, 9),
]
# Oliveira Table 3 in its own case order. One means positive, including focal.
historical = {
    "Desmin": "010000000000100000",
    "S-100": "001000001100000000",
    "Chromogranin": "000000010000000000",
    "Synaptophysin": "111001110111011101",
}
manifest = json.loads((base / "sources.json").read_text(encoding="utf-8"))
data = table("checks")
coverage = table("coverage")
references = table("references")
forward = table("passages")
assert [r["id"] for r in data] == [f"marker-{i:02}" for i in range(1, 40)]
assert Counter(r["report"] for r in data) == {
    "10.1038/modpathol.2017.189": 36,
    "10.1007/s12105-022-01425-w": 1,
    "10.3389/fonc.2025.1477649": 2,
}
assert {r["area"] for r in coverage if r["record"] == "PMID:29327709"} == {
    "tables",
    "figures",
    "text",
    "linked sources",
    "supplements",
    "results",
}
assert [int(r["reference"]) for r in references] == list(range(1, 43))
assert len({r["pmid"] for r in forward}) == len(forward) == 27
assert data[-2]["root"] == data[-1]["root"]
for n, *parts, k, pct in bins:
    assert k == sum(parts) <= n and round(100 * k / n) == pct
assert tuple(map(sum, zip(*bins[2:], strict=True)))[:6] == bins[1][:6]
assert sum([4, 3, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1]) == 22
assert 19 + 12 == 4 + 17 + 10 == 29 + 2 == 24 + 7 == 31
assert 23 + 5 == 28 == 24 - 2 + 7 - 1
assert sum([1, 1, 3, 3, 1, 1, 1]) == 11 and sum([1, 1, 2, 1]) == 5
assert [tuple(sum(r[i:5]) for r in bins[:2]) for i in range(1, 5)] == [
    (28, 11),
    (19, 2),
    (17, 1),
    (12, 0),
]
assert round(1100 / 28) == 39
assert [
    round(a * 100 / b)
    for a, b in [
        (15, 29),
        (0, 28),
        (8, 25),
        (1, 15),
        (0, 14),
        (5, 24),
        (13, 31),
        (90, 97),
        (15, 39),
    ]
] == [52, 0, 32, 7, 0, 21, 42, 93, 38]
assert [i for i in range(32) if round(100 * i / 31) == 26] == [8]
assert [v.count("1") for v in historical.values()] == [2, 3, 1, 13]
assert [(round(300 / n), round(100 / n)) for n in (18, 23)] == [(17, 6), (13, 4)]
assert [
    (a, b) for a, b in [(28, 31), (23, 28), (23, 31)] if round(a * 100 / b) == 80
] == []
assert round(1300 / 16) == 81 and round(500 / 16) == 31
# Probability-ordered exact test for two of three negatives in the larger group.
weights = [comb(24, i) * comb(7, 3 - i) for i in range(4)]
assert sum(weights) == comb(31, 3)
p = sum(w for w in weights if w <= weights[2]) / sum(weights)
assert p > 0.05
print(f"Yoshida. Positivity by EWSR1 status, exploratory two-sided exact P = {p:.4f}.")


def raw_check(folder):
    import xlrd
    from lxml import html

    for key, d in manifest["items"].items():
        if "sha256" in d:
            assert (
                hashlib.sha256((folder / key).read_bytes()).hexdigest() == d["sha256"]
            ), key
        else:
            assert "error" in d

    def pdf(name):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(folder / name), "-"], encoding="utf-8"
        )

    def xml(name):
        return et.parse(folder / name)

    def body(name):
        return " ".join("".join(xml(name).find("body").itertext()).split())

    def page(name):
        return html.fromstring((folder / name).read_bytes().decode("utf-8"))

    pages = pdf("yoshpdf").split("\f")
    assert len([x for x in pages if x.strip()]) == 9
    matches = re.findall(
        r"\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*\((\d+)%\)", pages[3]
    )
    assert [tuple(map(int, r)) for r in matches] == bins
    content = " ".join(page("html").text_content().split())
    assert "in at least 5% of tumor cells" in content and "diffuse (>50%)" in content
    assert (
        "incompatible phenotype" in content and "disease-specific survival" in content
    )
    assert "osteochondroma" not in content.lower()
    assert "supplementary" not in [
        h.text_content().strip().lower() for h in page("html").xpath("//h2")
    ]
    for k in ("notice", "40342824cr", "35312984cr", "study68cr"):
        c = json.loads((folder / k).read_text())["message"]
        assert not c.get("update-to") and not c.get("relation")
    assert not xml("yosh").findall("./PubmedArticle[1]//CommentsCorrections")
    assert [a.text for a in xml("cited").findall(".//Link/Id")] == [
        r["pmid"] for r in forward
    ]
    assert {a.text for a in xml("refs").findall(".//MedlineCitation/PMID")} == {
        r["pmid"] for r in references if r["pmid"]
    }
    assert [
        r.get("DOI", "")
        for r in json.loads((folder / "notice").read_text())["message"]["reference"]
    ] == [r["doi"] for r in references]
    old = pdf("ref3").split("\f")[3]
    assert "in 18 Patients" in old
    for marker, pattern in historical.items():
        row = next(line for line in old.splitlines() if line.strip().startswith(marker))
        cells = row.split()[1:]
        assert len(cells) == 18
        assert (
            "".join("1" if s.endswith(("⫹", "+")) else "0" for s in cells) == pattern
        ), (marker, cells)
    assert "focal expression of desmin" in body("PMC9052449")
    assert "EWSR1-NR4A3 fusion" in body("PMC9052449")
    assert "INSM1" not in body("PMC4015728")
    assert "five" in body("PMC4015728").lower()
    head = page("art9018918")
    assert "INSM1 is frequently positive (80%)" in head.text_content()
    assert "Yoshida" in head.get_element_by_id("CR99").text_content()
    assert "osteochondroma (OC)" in body("PMC12060168")
    t4 = pdf("t4").split("\f")[12]
    assert "TABLE 4 Biomarkers in OC" in t4
    r = xml("PMC12060168")
    for name, ref, id_ in [("INSM1", 58, "29327709"), ("CHRNA6", 68, "38447752")]:
        assert re.search(rf"{name}\s+High\s+\({ref}\)", t4)
        assert id_ in "".join(r.find(f'.//ref[@id="B{ref}"]').itertext())
    primary = next(
        x
        for x in xml("extras").findall("PubmedArticle")
        if x.findtext(".//PMID") == "38447752"
    )
    assert "25 cases of EMC" in "".join(primary.itertext()) and "685 mimics" in "".join(
        primary.itertext()
    )
    listed = page("art1868116").get_element_by_id("t4")
    assert len(listed.xpath(".//tr")) == 37 and "INSM1" not in listed.text_content()
    for k, expected in [
        ("gene3172", (0.8882744, 0.07564433)),
        ("gene3173", (0.907307, 0.142941)),
    ]:
        sheet = xlrd.open_workbook(str(folder / k)).sheet_by_index(0)
        assert sheet.row_values(2)[2:5] == ["Symbol", "Fold change", "P-value"]
        probe = [
            sheet.row_values(i)
            for i, v in enumerate(sheet.col_values(2))
            if v == "INSM1"
        ]
        assert len(probe) == 1 and probe[0][0] == 4040474
        assert all(
            abs(a - b) < 1e-7 for a, b in zip(probe[0][3:5], expected, strict=True)
        )
        if k == "gene3172":
            subset = [
                sheet.row_values(i)
                for i in range(4, sheet.nrows)
                if sheet.cell_value(i, 3) > 2 and sheet.cell_value(i, 4) < 0.05
            ]
            assert len(subset) == len({r[0] for r in subset}) == 317
            assert (
                len({r[1] for r in subset}) == 290
                and len({r[2] for r in subset if r[2]}) == 272
            )
            assert sum(not r[2] for r in subset) == 4
    print("Raw article, displays, citation links and spreadsheet checks passed.")


if len(sys.argv) > 1:
    raw_check(Path(sys.argv[1]))
