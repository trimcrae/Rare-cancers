"""Reconcile ALTER-S006 and the three rows in the linked Figure 4. No patient inference."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from io import BytesIO
from math import log, sqrt
from pathlib import Path
from statistics import median

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import binomtest, norm

HERE = Path(__file__).resolve().parent


def read(file):
    with (HERE / file).open() as f:
        return list(csv.DictReader(f))


def txt(node):
    return " ".join("".join(node.itertext()).split())


def rows(node):
    return [[txt(cell) for cell in row] for row in node.findall(".//tbody/tr")]


def number(s):
    return int(s.split()[0])


book = json.loads((HERE / "sources.json").read_text())
checks = read("checks.csv")
assert [x["id"] for x in checks] == [f"maintenance-{n:02}" for n in range(1, 47)]
assert all(len(x) == 10 and all(x.values()) for x in checks)
assert {x["report"] for x in checks} <= {x["doi"] for x in book["identifiers"].values()}
cites = read("cites.csv")
assert len(cites) == len({x["pmid"] for x in cites}) == 35
assert sum(bool(x["reference"]) for x in cites) == 23
for c in cites:
    entry = book["identifiers"][c["pmcid"] or c["pmid"]]
    assert entry["doi"] == c["doi"] and entry["pubmed_url"].endswith(
        "/" + c["pmid"] + "/"
    )
bars = read("bars.csv")
groups = "LMSFUO"
# Order: complete, partial, stable, progression, no assessment.
tab = np.array(
    [
        [0, 2, 15, 0, 0],
        [0, 2, 12, 1, 0],
        [1, 0, 1, 1, 1],
        [0, 1, 2, 0, 0],
        [0, 1, 2, 0, 0],
        [0, 1, 6, 0, 0],
    ]
)
assert tab.sum(0).tolist() == [1, 7, 38, 2, 1]
assert tab.sum(1).tolist() == [17, 15, 4, 3, 3, 7]
for i, (count, expected) in enumerate([(8, [7, 30]), (46, [83, 99])]):
    assert sum(tab.sum(0)[: i + 2]) == count
    assert [
        round(100 * x) for x in binomtest(count, 49).proportion_ci(0.95)
    ] == expected
assert [round(100 * x / 48, 1) for x in [8, 46]] == [16.7, 95.8]
assert [int(b["row"]) for b in bars] == list(range(1, 50))
assert Counter(b["end_marker"] for b in bars) == {"PD": 29, "arrow": 11, "cap": 9}
assert 29 + 2 + 3 + 2 + 1 == 37 and 37 + 11 + 1 == 55 - 6 == 49


def duration(x):
    return (float(x) - 38) / 27.65


def group(c):
    return [b for b in bars if b["color"] == c]


def markers(seq):
    return [sum(b["response"] == r for b in seq) for r in ["CR", "PR", "SD", "none"]]


fig = np.array([markers(group(c)) for c in groups])
assert fig.sum(1).tolist() == tab.sum(1).tolist()
assert fig.sum(0).tolist() == [1, 7, 38, 3]
assert fig.tolist() == [
    [0, 1, 16, 0],
    [0, 3, 11, 1],
    [0, 1, 2, 1],
    [1, 0, 1, 1],
    [0, 1, 2, 0],
    [0, 1, 6, 0],
]
assert [b["row"] for b in group("O")] == ["7", "16", "17", "30", "32", "37", "38"]
assert all(b["end_marker"] == "PD" for b in group("O"))
assert round(median(duration(b["end_x"]) for b in group("O")), 1) == 6.8
resp = [b for b in bars if b["response_x"]]
assert len(resp) == 8 and sum(b["end_marker"] == "arrow" for b in resp) == 3
assert round(median(duration(b["response_x"]) for b in resp), 1) == 11.9
assert np.quantile(
    np.repeat([4, 5, 6, 7, 8], [24, 5, 15, 1, 4]), [0.25, 0.5, 0.75]
).tolist() == [4, 5, 6]
for risk, censors, events in [
    ([49, 34, 16, 11, 3, 2, 0], [0, 6, 12, 15, 19, 20, 20], [0, 9, 21, 23, 27, 27, 29]),
    (
        [49, 44, 36, 31, 19, 14, 7, 5, 0],
        [0, 5, 12, 16, 27, 31, 37, 39, 43],
        [0, 0, 1, 2, 3, 4, 5, 5, 6],
    ),
]:
    assert (49 - np.array(risk) - np.array(censors)).tolist() == events
assert round(100 * 43 / 44, 1) == 97.7 < round(100 * 48 / 49, 1) == 98
assert [round(100 * x / 49) for x in [28, 25, 3, 20, 19, 1, 19, 14, 5]] == [
    57,
    51,
    6,
    41,
    39,
    2,
    39,
    29,
    10,
]
# Study type, publication count, registry count, registry count type.
design = {
    "NCT03951571": ("RANDOMIZED", 88, 88, "ACTUAL"),
    "NCT03792542": ("NA", 40, 44, "ESTIMATED"),
    "NCT03890068": ("NA", 49, 49, "ACTUAL"),
    "NCT03527888": ("NA", 42, 40, "ACTUAL"),
    "NCT01878448": ("NA", 166, 166, "ACTUAL"),
}
assert sum(x[1] for x in design.values()) == 385
assert sum(x[1] for x in design.values() if x[0] == "NA") == 297
assert 9 + 5 == 14 and 40 + 16 == 56 and 14 + 56 == 49 + 21
assert round(24 * 7 * 12 / 365.25, 1) == 5.5


# Fit the three published medians by intercept-only REML. Variances inferred
# from the printed log intervals; the second fit uses unrounded candidate inputs.
def reconstruct(var):
    y = np.log([7.3, 9.1, 5.5])

    def loss(t):
        w = 1 / (var + t)
        return (
            np.log(var + t).sum()
            + log(w.sum())
            + sum(w * (y - np.average(y, weights=w)) ** 2)
        )

    fit = minimize_scalar(
        loss, method="bounded", bounds=(0, 1), options={"xatol": 1e-12}
    )
    assert fit.success
    tau2 = fit.x
    w = 1 / (var + tau2)
    ci = np.exp(np.average(y, weights=w) + np.array([-1.96, 0, 1.96]) / sqrt(w.sum()))
    v0 = 1 / var
    typical = 2 / (v0.sum() - (v0**2).sum() / v0.sum())
    i2 = tau2 / (tau2 + typical)
    assert np.round(ci, 2).tolist() == [5.11, 6.96, 9.47]
    assert round(tau2, 2) == 0.04 and abs(i2 - 0.5403) < 0.001
    assert round(100 * sum(w[:2]) / w.sum()) == 59
    print(
        "Figure 4", ci.round(4), "I²", round(i2, 5), "weights", (w / w.sum()).round(4)
    )


reconstruct((np.log(np.array([11.19, 13.48, 7.28]) / [4.76, 6.15, 4.16]) / 3.92) ** 2)
reconstruct(np.array([1 / 21, (log(12.5 / 5.7) / 3.92) ** 2, 1 / 49]))
assert [round(9.1 * sqrt(a), 2) for a in [5.7 / 12.5, 12.5 / 5.7]] == [6.15, 13.48]


def raw_check(raw):
    import fitz
    from PIL import Image

    def xml(k):
        return ET.parse(raw / k).getroot()

    def js(k):
        return json.loads((raw / k).read_text())

    for k, d in book["items"].items():
        if "sha256" in d:
            data = (raw / k).read_bytes()
            assert (
                len(data) == int(d["bytes"])
                and hashlib.sha256(data).hexdigest() == d["sha256"]
            ), k
    assert {c["pmid"] for c in cites} == {
        x["id"] for x in js("cites")["citationList"]["citation"]
    }
    extra = read("other-cites.csv")
    europe = {c["doi"].lower() for c in cites}
    new = {r["doi"].lower() for r in extra}
    s2 = {r["citingPaper"]["externalIds"]["DOI"].lower() for r in js("s2")["data"]}
    assert s2 - europe == new and len(new) == 3
    links = set(js("linked")["linksets"][0]["linksetdbs"][0]["links"])
    assert links - {r["pmid"] for r in cites} == {"43106346"}
    assert "9.1 months from the start of maintenance" in (raw / "pubCancer").read_text()
    assert "ref-CR43" in (raw / "springer").read_text()
    assert "102240" in txt(xml("addPub2").find(".//ReferenceList"))
    for c in cites:
        if c["pmcid"]:
            t = xml(c["pmcid"])
            r = c["reference"]
            assert t.findtext('.//article-id[@pub-id-type="doi"]') == c["doi"]
            assert t.find(f'.//ref[@id="{r}"]') is not None
            if c["pmcid"] == "PMC13003748":
                assert "33–36" in txt(t.find(".//body"))
            else:
                assert t.find(f'.//body//xref[@rid="{r}"]') is not None
    for k in ["changes", "PMC13400519-updates", "PMC12698413-updates"]:
        assert js(k)["message"]["total-results"] == 0
    t = xml("PMC10520347")
    base, resp, safe = [rows(t.find(f'.//table-wrap[@id="tbl{i}"]')) for i in [1, 2, 3]]
    assert [
        number(x[1])
        for x in base
        if x[0] in ["Extraskeletal myxoid chondrosarcoma", "Lung", "PR", "SD"]
    ] == [1, 25, 9, 40]
    assert [number(x[1]) for x in base if x[0] in ["4", "5", "6", "7", "8"]] == [
        24,
        5,
        15,
        1,
        4,
    ]
    assert [
        [number(s) for s in resp[i][2:7]] for i in [0, 4, 5, 6, 7, 8]
    ] == tab.tolist()
    for i, row in enumerate(resp):
        n, r, p, s, d, na, orr, dcr = map(number, row[1:9])
        assert n == r + p + s + d + na and [
            round(100 * x / n) for x in [r + p, r + p + s]
        ] == [orr, dcr], i
    assert [x[9].split()[0] for x in resp] == [
        "12.5",
        "19.1",
        "9.0",
        "NE",
        "7.7",
        "19.1",
        "3.6",
        "NE",
        "7.8",
        "9.1",
    ]
    assert resp[-1][-1] == "98.0"
    assert len(safe) == 29
    for row in safe:
        a, b, c = map(number, row[1:])
        assert a == b + c
        for col in row[1:]:
            if col != "0":
                assert round(number(col) * 100 / 49) == int(
                    re.search(r"\((\d+)\)", col)[1]
                )
    paragraph = next(
        txt(x)
        for x in t.findall(".//body//p")
        if txt(x).startswith("Most of the anlotinib")
    )
    mild = paragraph.split("Of all the grade")[1].split("Of the grade")[0]
    printed = [int(x) for x in re.findall(r"\((\d+)%\)", mild)]
    assert printed == [round(number(row[1]) * 100 / 49) for row in safe[:12]]
    assert [
        i for i, q in enumerate(printed) if q != round(number(safe[i][2]) * 100 / 49)
    ] == [0, 3, 4]
    protocol = fitz.open(raw / "mmc2.pdf")
    assert (
        "chondrosarcoma" in protocol[4].get_text() and "QoL" in protocol[17].get_text()
    )
    assert "FAS is the primary" in protocol[9].get_text()
    app = fitz.open(raw / "mmc1.pdf")
    values = re.findall(
        r"(\d\.\d+)\s+(\d\.\d+)-(\d\.\d+)\s+(0\.\d+)",
        app[1].get_text() + app[2].get_text(),
    )
    assert len(values) == 18
    for row in values:
        h, l, u, p = map(float, row)
        assert (
            l < h < u and abs(2 * norm.sf(abs(log(h)) * 3.92 / log(u / l)) - p) < 0.01
        ), row
    pdf = fitz.open(raw / "paper", filetype="pdf")
    image = next(x for x in pdf[8].get_images() if x[2:4] == (1776, 1528))
    im = np.asarray(Image.open(BytesIO(pdf.extract_image(image[0])["image"]))).astype(
        int
    )
    for xx, yy in [
        (185, [435, 462, 490, 519, 546, 575]),
        (542, [1260, 1281, 1302, 1324, 1346, 1367]),
    ]:
        palette = im[yy, xx]
        for i, b in enumerate(bars):
            y = round(754.8 + 14.27 * i)
            color = groups.index(b["color"])
            end = int(b["end_x"])
            strip = im[y, 40:end]
            d = np.linalg.norm(strip[:, None, :] - palette[None, :, :], axis=2)
            assert Counter(d.argmin(1)).most_common(1)[0][0] == color, (i + 1, xx)
            if b["response_x"]:
                pixel = im[y, int(b["response_x"])]
                target = [255, 0, 0] if i == 0 else [20, 160, 240]
                assert np.linalg.norm(pixel - target) < 35
            if b["end_marker"] == "PD":
                patch = im[y - 3 : y + 3, end + 5 : end + 11, :]
                assert (np.linalg.norm(patch - [90, 18, 143], axis=2) < 60).any(), i
    for nct, (alloc, _, count, kind) in design.items():
        k = "trial" if nct == "NCT03890068" else nct
        rec = js(k)["protocolSection"]
        assert rec["identificationModule"]["nctId"] == nct
        d = rec["designModule"]
        assert d["designInfo"]["allocation"] == alloc
        assert d["designInfo"]["interventionModel"] == (
            "SINGLE_GROUP" if alloc == "NA" else "PARALLEL"
        )
        assert d["enrollmentInfo"] == {"count": count, "type": kind}
    meta = xml("PMC13400519")
    studies = rows(meta)
    assert len(studies) == 21 and sum(int(x[5]) for x in studies) == 1230
    assert {r[1]: int(r[5]) for r in studies if r[2] == "RCT"} == {
        k: v[1] for k, v in design.items()
    }
    assert "after chemotherapy failure" in txt(meta.find('.//fig[@id="Fig4"]'))
    assert "disease control after undergoing chemotherapy" in txt(meta.find(".//body"))
    abstracts = {
        r.findtext(".//PMID"): txt(r.find(".//Abstract"))
        for k in ["liuGood", "RCTpubmed"]
        for r in xml(k).findall(".//PubmedArticle")
    }
    for key, terms in {
        "32974853": ["7.3", "13.6", "Five patients", "16 had stable"],
        "38294686": ["progression or recurrence", "24.0 weeks"],
        "39918552": ["NCT03951571", "88 patients", "randomly assigned"],
        "32110053": ["thirty-two", "retrospectively"],
        "35692789": ["single-arm", "42 patients"],
        "29895706": ["166"],
    }.items():
        assert all(w in abstracts[key] for w in terms), key
    print(
        "Source bytes, XML tables, figure colors, supplements, registrations and linked reports checked"
    )


if len(sys.argv) > 2:
    raise SystemExit("check.py [raw_directory]")
if len(sys.argv) == 2:
    raw_check(Path(sys.argv[1]))
print(len(checks), "checks", Counter(x["status"] for x in checks))
