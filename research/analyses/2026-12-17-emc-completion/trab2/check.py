"""Replay subgroup counts, KM, trajectory and full-text exclusion. Optional local cache."""

import csv
import hashlib
import json
import subprocess
import sys
from itertools import pairwise, product
from math import isclose
from pathlib import Path
from statistics import median
from xml.etree import ElementTree as ET

base = Path(__file__).resolve().parent


def read(f):
    with (base / (f + ".csv")).open(encoding="utf8", newline="") as fp:
        return list(csv.DictReader(fp))


def text(e):
    return " ".join("".join(e.itertext()).split())


def km(times):
    # Ordered, no ties. True marks censoring.
    s = 1
    out = []
    assert len({t for t, c in times}) == len(times)
    for i, (t, c) in enumerate(sorted(times)):
        n = len(times) - i
        if not c:
            s *= 1 - 1 / n
        out.append((t, round(s, 8)))
    return out


def risks(times):
    return [sum(t >= m for t, c in times) for m in range(0, 22, 3)]


def parse(tokens):
    return [(float(t.rstrip("*")), t.endswith("*")) for t in tokens]


a = read("checks")
assert [z["id"] for z in a] == [f"trab2-{i:02}" for i in range(1, 23)]
assert [r["id"] for r in a if r["status"] == "conflict_as_printed"] == [
    "trab2-10",
    "trab2-14",
]
b = read("coverage")
assert len(b) == 19 and len(read("passages")) == 2
for p in ["27418251", "24696229"]:
    assert {r["area"] for r in b if r["record"] == "PMID:" + p} == {
        "text",
        "results",
        "tables",
        "figures",
        "supplements",
        "linked sources",
    }
assert [round(i / 73 * 100, 1) for i in [2, 6]] == [2.7, 8.2]
assert 37 + 36 == 73 and 39 + 37 == 76 and 31 - 1 - 1 == 29
assert sum([45, 27, 4, 3, 2]) == 81 and round(41 / 113 * 100, 1) == 36.3
french_pfs = (6.067, 6.267, 7.645)
french_os = (9.641, 15, 18.967, 21.4)
assert list(french_pfs) == sorted(french_pfs) and list(french_os) == sorted(french_os)
grosso_pfs, grosso_6mo = 14.0, 88
assert 12.5 < grosso_pfs and 100 > grosso_6mo
osh = ["26.4", "10.4", "23.0*", "19.2*", "12.5", "24.2", "6.4", "3.4"]
pfh = ["13.0", "7.4", "22.2*", "7.5", "12.5", "0.5*", "0.3", "1.0"]
oh = parse(osh[:5])
p, q = parse(pfh[:5]), parse(pfh[5:])
assert km(oh) == [(10.4, 0.8), (12.5, 0.6), (19.2, 0.6), (23, 0.6), (26.4, 0)]
assert median(t for t, c in oh) == 19.2 and sum(c for t, c in oh) == 2
assert risks(p) == [5, 5, 5, 3, 3, 1, 1, 1] and risks(q) == [3] + 7 * [0]
assert km(p) == [(7.4, 0.8), (7.5, 0.6), (12.5, 0.4), (13, 0.2), (22.2, 0.2)]
assert km(q) == [(0.3, 0.66666667), (0.5, 0.66666667), (1, 0)]
# Manual centers on original JPEGs. Compare sensitivity to +/- two center pixels, +/- one axis pixel.
f2 = [
    (51, 194),
    (116, 198),
    (189, 210),
    (253, 210),
    (334, 225),
    (444, 217),
    (570, 178),
    (690, 136),
]
f3 = [
    (47, 172),
    (75, 177),
    (99, 161),
    (129, 147),
    (169, 172),
    (207, 195),
    (270, 195),
    (317, 203),
    (372, 244),
    (427, 225),
    (485, 227),
    (537, 230),
    (598, 225),
    (653, 219),
    (707, 229),
]
v2 = [20 + (249 - y) / 3 for x, y in f2]
v3 = [(296 - y) / 11 for x, y in f3]
assert (
    round(100 * (min(v2) / 38.4 - 1)) == -27 and round(100 * (v2[-1] / 38.4 - 1)) == 50
)
assert v2[-2] > max(1.2 * min(v2), min(v2) + 5)
assert abs((570 - 51) / 696 * 10 - 7.4) < 0.1
assert all(
    abs((x - 51) / 696 * 10 * 365.25 / 12 / 7 - w) < 1.5
    for (x, y), w in zip(f2, [0, 4, 8, 12, 18, 24, 32, 40], strict=True)
)
assert max(v3[:4]) - min(v3[:4]) < 5
assert (
    round(100 * (min(v3) / 11.3 - 1)) == -58 and round(100 * (v3[-1] / 11.3 - 1)) == -46
)
assert isclose((v3[-1] / min(v3) - 1) * 100, 29, abs_tol=1)
assert isclose((v3[-2] / min(v3) - 1) * 100, 48, abs_tol=1)
for lo, hi in product([295, 296, 297], [141, 142, 143]):
    for low, last in product(range(242, 247), range(227, 232)):
        assert (lo - last) / (lo - low) < 1.455
        assert (lo - last) / (lo - hi) * 14 < 11.3
assert (748 - 53.5 - 4) / (749 - 47 + 2) * 24 > 22.8
hist = [5, 3, 1, 2, 1, 1, 1, 1]
assert sum(hist) == 15
print(
    "Mixed OS median 26.4, PFS risk sets verified. Fig 3 c about −46% vs baseline and +29% vs low point. Phase I histologies sum to 15."
)

if len(sys.argv) > 1:
    from PIL import Image

    raw = Path(sys.argv[1])
    receipt = json.loads((base / "sources.json").read_text())["items"]
    verified = 0
    for k, v in receipt.items():
        if v.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
            verified += 1

    def xml(k):
        return ET.parse(raw / k).getroot()

    def data(k):
        return json.loads((raw / k).read_text())

    def pdf(k):
        return subprocess.check_output(["pdftotext", "-layout", raw / k, "-"]).decode(
            "utf-8"
        )

    doc = xml("doc")
    u = xml("r14xml")
    for t, idx, upd, orig in [
        (doc, "list", "updates", "ec"),
        (u, "uelist", "ueupdates", "uecor"),
    ]:
        assert len(t.findall(".//table-wrap")) == len(t.findall(".//fig")) == 3
        assert not t.findall(".//supplementary-material")
        assert len(xml(idx).findall(".//{*}Key")) == 7
        assert data(upd)["message"]["total-results"] == 0 and not data(orig)[
            "message"
        ].get("update-to")
    assert (raw / "pdf").read_bytes() == (raw / "sub").read_bytes()
    assert (
        "creatinine phosphokinase increased" in text(doc)
        and "creatinine phosphokinase increased" in pdf("pdf").split("\f")[2]
    )
    ct = pdf("ctep").split("\f")[109]
    assert "creatine phosphokinase" in ct and "Creatinine increased" in ct
    assert "creatine phosphokinase (CPK)" in text(xml("endo"))
    assert "Blood creatinine increased" in text(
        u
    ) and "Blood creatine phosphokinase increased" in text(u)
    assert (
        "chondrosarcoma" not in text(u).lower()
        and "EMC" not in text(u)
        and len(u.findall(".//ref")) == 27
    )

    def rows(tbl):
        return [
            [text(c) for c in tr.findall("td")]
            for tr in tbl.findall(".//tbody/tr")
            if len(tr.findall("td")) > 1
        ]

    table = rows(u.find(".//table-wrap"))
    start = next(i for i, row in enumerate(table) if "Leiomyosarcoma" in row)
    assert [int(r[-2]) for r in table[start : start + 8]] == hist
    t1, t2, t3 = map(rows, doc.findall(".//table-wrap"))
    assert len(t1) == len(t2) == 8
    assert all(
        r[0] == s[0] == str(i) and r[3] == s[1] == ("EMCS" if i <= 2 else "MCS")
        for i, (r, s) in enumerate(zip(t1, t2, strict=True), 1)
    )
    assert [float(r[6]) for r in t1] == [
        132.8,
        38.4,
        11.3,
        162.3,
        57.3,
        136.8,
        94.6,
        209.3,
    ]
    assert [r[2] for r in t1] == list("01011101")
    assert [float(r[7]) for r in t1] == [94.2, 4.3, 63, 82.6, 145.6, 116.2, 2.5, 13.4]
    assert [r[8].split()[0] for r in t1] == [
        "8.7",
        "1.1",
        "NA",
        "3.7",
        "NA",
        "7.0",
        "0.7",
        "NA",
    ]
    assert [r[3] for r in t2] == pfh and [r[6] for r in t2] == osh
    assert [r[4] for r in t2] == ["SD", "SD", "PR", "SD", "SD", "NE", "PD", "PD"]
    assert [int(r[5].replace("−", "-")) for r in t2] == [
        -1,
        -27,
        -58,
        1,
        -1,
        -2,
        12,
        46,
    ]
    counts = [r[-2:] for r in t3 if r[-1]]
    assert len(counts) == 17
    for pair in counts:
        for c in pair:
            n, pc = c.split()
            assert int(n) * 20 == float(pc.strip("()"))
        assert int(pair[1][0]) <= int(pair[0][0])
    refs = {r.findtext(".//PMID"): r for r in xml("refs").findall(".//PubmedArticle")}
    assert len(doc.findall(".//ref")) == 14
    for r in doc.findall(".//ref"):
        pmid = r.findtext('.//pub-id[@pub-id-type="pmid"]')
        t = (
            text(r.find(".//article-title"))
            .lower()
            .strip(".")
            .removeprefix("for french sarcoma group. ")
        )
        assert t == text(refs[pmid].find(".//ArticleTitle")).lower().strip(".")
    assert "JapicCTI-121850" in text(refs["25795406"])
    assert "12.5 months" in pdf("y11").split("\f")[1]
    assert any(
        "TRB" in text(r) and "37,51,52" in text(r)
        for r in xml("y17xml").findall(".//tr")
    )
    for k, row, points, count in [("fig2", 240, f2, 8), ("fig3", 288, f3, 22)]:
        im = Image.open(raw / k).convert("L")
        dark = [x for x in range(im.width) if im.getpixel((x, row)) < 80]
        assert 1 + sum(b > a + 1 for a, b in pairwise(dark)) == count
        starts = [dark[0]] + [b for a, b in pairwise(dark) if b - a > 1]
        ends = [a for a, b in pairwise(dark) if b - a > 1] + [dark[-1]]
        centers = [(a + b) / 2 for a, b in zip(starts, ends, strict=True)]
        factor = 365.25 / 12 * (10 / 696 if k == "fig2" else 24 / 702)
        spans = [(b - a) * factor for a, b in pairwise(centers)]
        assert 44 < max(spans) < 45 and min(spans) > 28
        if k == "fig3":
            assert centers[0] == 53.5 and centers[-1] == 748
        for x, y in points:
            assert (
                sum(v < 80 for v in im.crop((x - 5, y - 5, x + 6, y + 6)).tobytes())
                >= 40
            )
    assert len(data("oa")["results"]) == 45
    print(verified, "source hashes and primary checks verified")
