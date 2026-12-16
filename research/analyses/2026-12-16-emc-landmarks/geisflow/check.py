"""GEIS follow-up. Run without arguments for offline arithmetic or pass the source directory."""

import csv
import hashlib
import json
import sys
from itertools import product
from math import comb, erfc, sqrt
from pathlib import Path
from statistics import median
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
DOI = "10.1038/sj.bjc.6603187"
BOOK = json.loads((HERE / "sources.json").read_text())


def read(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


checks = read("checks")
assert len(checks) == 30
for i, row in enumerate(checks, 1):
    assert (
        all(row.values()) and row["id"] == f"geisflow-{i:02}" and row["report"] == DOI
    )
    assert row["status"] in (
        "conditional",
        "unresolved",
        "compatible",
        "conflict_as_printed",
    )
    assert row["stream"] == ("primary" if i == 1 else "mixed_context")
coverage = read("coverage")
assert len(coverage) == 17 and {r["area"] for r in coverage} == {
    "text",
    "tables",
    "figures",
    "supplements",
    "results",
    "linked sources",
}
assert all(
    r["record"] == "PMID:16721358"
    and r["outcome"] in ("Checked", "Unresolved", "Not applicable")
    for r in coverage
)
passages = read("passages")
assert len(passages) == 39 and [r["position_or_target"] for r in passages[:32]] == list(
    map(str, range(1, 33))
)
assert all(
    r["source"] in BOOK["identifiers"]["anchors"]
    for r in passages
    if r["source"].startswith("https:")
)
# Conditional nesting of ASCO 9033 in the later cohort.
remaining = 93 - (11 * 6 + 9)
assert 2 * 11 - remaining == 4
assert round(100 / 44) == 2 and all(200 / n > 3.9 for n in range(1, 52))
# Table 1, columns in print order and totals by variable.
categories = [
    [(5, 20), (6, 16)],
    [(3, 7), (4, 25), (4, 4)],
    [(3, 9), (2, 6), (0, 4), (1, 2), (5, 15)],
    [(1, 7), (2, 6), (8, 23)],
    [(4, 11), (2, 15), (2, 2), (3, 8)],
]
assert all(list(map(sum, zip(*group))) == [11, 36] for group in categories)
for low, mid, high in ((35, 51, 69), (23, 59, 80)):
    assert 18 <= low <= mid <= high
assert 3 + 3 + 3 + 2 == 11 and 2 + 3 + 4 == 9 and 40 - 1 - 1 - 2 == 36
assert 1 + 7 == 3 + 1 + 1 + 1 + 1 + 1 == 8 and 3 / 6 == 0.5 and 5 + 2 + 29 == 36
assert 4 + 3 + 1 + 1 + 1 == 10 and 27 + 7 + 2 == 36
# Witnesses for consistency only. No inferred patient-level schedules.
for counts, total, mid, maximum in (
    ([1, 2, 3, 3, 3, 3, 4, 5, 6], 30, 3, 6),
    ([1, 1] + 16 * [4] + 16 * [5] + [7, 9], 162, 4.5, 9),
):
    assert (
        sum(counts) == total
        and median(counts) == mid
        and (min(counts), max(counts)) == (1, maximum)
    )
assert 800 / 80 == 10 and 500 * 10**9 / 10**6 == 500000
assert (
    32 + 35 - 40 == 27
    and round(18.2 / (60 / 3) * 100) == 91
    and round(436 / (1600 / 3) * 100, 2) == 81.75
)
for low, mid, high in ((21, 28, 34), (39, 60, 81)):
    assert low <= mid <= high
for count, pct, se in [(25, 69, 0.077), (20, 56, 0.083)]:
    p = count / 36
    assert round(100 * p) == pct and round(sqrt(p * (1 - p) / 36), 3) == se


def positive(k, p):
    return sum(
        comb(17, a) * comb(20, b) * p ** (a + b) * (1 - p) ** (37 - a - b)
        for a in range(k, 18)
        for b in range(21)
        if a + b >= 11
    )


for k, expected in [(3, [10.247, 92.319]), (4, [9.478, 90.327])]:
    result = [round(100 * positive(k, p), 3) for p in (0.2, 0.4)]
    assert result == expected
    print("Minimum to continue", k, "positive trial percent at .2 and .4", result)
assert (
    6 + 4 + 2 + 11 == 13 + 10 == 5 + 15 + 3 == 8 + 7 + 2 + 2 + 4 == 23 and 2 + 13 <= 20
)
# Test every displayed grade under one-denominator nearest rounding with ties
# permitted either way. Allow absent lower grades for febrile neutropenia.
toxicity = {
    "Haemoglobin": [4, 15, 62, 17, 2],
    "Leucocytes": [4, 7, 36, 40, 13],
    "Granulocytes": [7, 4, 19, 21, 49],
    "Platelets": [53, 9, 23, 13, 2],
    "Nausea": [35, 35, 28, 2, 0],
    "Vomiting": [49, 30, 19, 2, 0],
    "Diarrhoea": [64, 13, 19, 4, 0],
    "Anorexia": [49, 28, 23, 0, 0],
    "Asthenia": [11, 23, 53, 13, 0],
    "Stomatitis": [23, 17, 14, 46, 0],
    "Oesophagitis": [62, 15, 15, 8, 0],
    "Cutaneous": [81, 11, 8, 0, 0],
    "Hepatic": [92, 6, 0, 2, 0],
    "Flu-like": [85, 11, 4, 0, 0],
    "Febrile neutropenia": [0, 0, 0, 14, 6],
}


def fits(v, n, t):
    options = [
        [c for c in range(n + 1) if abs(100 * c - n * p) <= n * t and (p or c == 0)]
        for p in v
    ]
    return any(sum(c) == n or (sum(v) == 20 and sum(c) <= n) for c in product(*options))


sets = {}
for key, v in toxicity.items():
    assert sum(v) == (20 if key == "Febrile neutropenia" else 100)
    sets[key] = {n for n in range(1, 52) if fits(v, n, 0.5)}
    print(key, "feasible n", sorted(sets[key]))
assert all(44 not in sets[k] and fits(toxicity[k], 47, 1) for k in list(toxicity)[:4])
assert not set.intersection(*list(sets.values())[4:])
assert sets["Stomatitis"] == {35}
assert [round(x * 100 / 35) for x in (8, 6, 5, 16, 0)] == toxicity["Stomatitis"]
assert [round(x * 100 / 35) for x in (5, 2)] == [14, 6]
assert [round(1000 / n) for n in (44, 45, 47)] == [23, 22, 21]
assert round(100 * (1 - 286 / 364), 2) == 21.43 and [
    round(a / b, 2) for a, b in [(364, 21.1), (286, 20.5)]
] == [17.25, 13.95]
for low, mid, high in ((6.35, 12.5, 18), (24.30, 76.35, 156)):
    assert low <= mid <= high


# Exact, unadjusted two-sided Wilcoxon signed-rank tails with distinct nonzero magnitudes.
def possible(n):
    ranks = range(1, n + 1)
    outcomes = [
        sum(r * b for r, b in zip(ranks, bits)) for bits in product((0, 1), repeat=n)
    ]
    return {
        round(2 * sum(x <= t for x in outcomes) / 2**n, 2)
        for t in set(outcomes)
        if 2 * t < sum(ranks)
    } | {1.0}


pk = [0.33, 0.80, 1, 0.40, 0.02, 0.01, 0.02, 0.03, 0.04]
for n, pvals in [(8, pk[:6]), (6, pk[6:])]:
    print(
        "Two-sided exact compatibility, untied",
        n,
        [(p, p in possible(n)) for p in pvals],
    )
assert min(possible(6)) == 0.03 and 0.04 not in possible(6)
assert [round(erfc((10.5 - adj) / sqrt(2 * 22.75)), 4) for adj in (0, 0.5)] == [
    0.0277,
    0.036,
]


def norm(node):
    return " ".join("".join(node.itertext()).split())


def sources(base):
    import pymupdf
    from lxml import html

    def payload(key):
        return json.loads((base / key).read_bytes())

    def web(key):
        return html.fromstring((base / key).read_bytes().decode("utf8"))

    for key, item in BOOK["items"].items():
        assert item.get("url") and item.get("checked")
        if item.get("sha256"):
            buf = (base / key).read_bytes()
            assert (
                len(buf) == int(item["bytes"])
                and hashlib.sha256(buf).hexdigest() == item["sha256"]
            ), key
        else:
            assert item.get("error")
    root = ET.parse(base / "PMC2361345")
    assert (
        len(root.findall(".//ref")) == 32
        and not root.findall(".//fig")
        and not root.findall(".//supplementary-material")
    )
    assert ET.parse(base / "list").findtext("{*}KeyCount") == "4"
    body = norm(root.find("body"))
    assert body.lower().count("chondrosarcoma") == 1
    for s in [
        "one extraskeletal myxoid chondrosarcoma",
        "excluded from any analysis",
        "maximum of six cycles",
        "range 1–9",
        "less than three remissions",
        "Cmax (P=0.03)",
        "500–1000",
        "Wilcoxon signed ranks test",
        "10 patients and 20 cycles",
    ]:
        assert s in body, s
    assert "Wilcoxon sign test" in norm(root.getroot())
    tables = []
    for i, t in enumerate(root.findall(".//table-wrap"), 1):
        rows = t.findall(".//tr")
        assert [norm(r) for r in rows if norm(r)] == [
            norm(r).replace("μ M", "μM")
            for r in web("table" + str(i)).xpath("//tr")
            if norm(r)
        ]
        tables.append([[norm(cell) for cell in row] for row in rows])
    assert len(tables) == 4 and tables[0][2][1:] == ["5/6", "20/16"]
    for rows, group in zip([(6, 9), (11, 16), (18, 21), (23, 27)], categories[1:]):
        assert [
            tuple(int(c.replace("—", "0")) for c in r[1:])
            for r in tables[0][slice(*rows)]
        ] == group
    assert {
        r[0]: [int(c.replace("—", "0")) for c in r[1:]]
        for r in tables[1][2:] + tables[2][2:]
    } == toxicity
    assert [float(r[-1]) for r in tables[3][1:] if r[-1]] == pk
    assert tables[3][-3][1:] == ["177.3±117.4", "236±113", "0.02"]
    pdfs = [pymupdf.open(base / name, filetype="pdf") for name in ("pdf", "pmcpdf")]
    assert len(pdfs[0]) == len(pdfs[1]) == 6
    assert all(a.get_text() == b.get_text() for a, b in zip(*pdfs))
    assert "chondrosarcoma" in pdfs[0][2].get_text()
    assert "supplementary" not in norm(web("geis")).lower()
    for name in ("updates", "ccr"):
        assert payload(name)["message"]["total-results"] == 0
    for name in ("clinical", "ct"):
        assert payload(name)["studies"] == []
    assert len(payload("ctrial2")["studies"]) == 3
    assert (
        payload("tc")["meta"]["count"] == 1 and "18351342" in (base / "s2").read_text()
    )
    assert "phase i/ii trial of doxorubicin" in norm(web("w1")).lower()
    assert "9033" in norm(web("cited1"))
    assert "3317" in pymupdf.open(base / "cited3", filetype="pdf")[2].get_text()
    a = payload("ascooa")
    assert a["doi"].endswith(payload("ascoref")["message"]["DOI"].lower())
    abstract = " ".join(
        k
        for _, k in sorted(
            (i, k)
            for k, indices in a["abstract_inverted_index"].items()
            for i in indices
        )
    )
    for term in (
        "April'02",
        "December'03",
        "3317",
        "36 patients",
        "23 patients",
        "20 evaluable",
        "2 PR and 13 SD",
        "(1–9)",
        "93 cycles",
        "a total of 93 cycles",
        "median of 6",
        "thrombocytopenia GIV 2 (8%)",
    ):
        assert term in abstract, term
    assert "chondrosarcoma" not in abstract.lower()
    for r, ref in zip(passages, root.findall(".//ref")):
        if "pubmed." in r["source"]:
            assert (
                norm(ref.find('.//pub-id[@pub-id-type="pmid"]'))
                == r["source"].split("/")[-2]
            )
    refs = {
        norm(node.find(".//PMID")): norm(node.find(".//Abstract"))
        for node in ET.parse(base / "refs").findall(".//PubmedArticle")
    }
    for pmid, term in [
        ("2201431", "70 mg/m2"),
        ("7602342", "75 mg/m2"),
        ("11510035", "neutropenia in 16 cycles"),
        ("15117993", "osteosarcomas, angiosarcomas"),
    ]:
        assert term in refs[pmid]
    assert (
        "Siera MI" in norm(root.findall(".//ref")[13])
        and payload("prior1")["message"]["author"][1]["family"] == "Sierra"
    )
    print("Source receipts, content, tables and linked abstract verified")


if len(sys.argv) > 1:
    sources(Path(sys.argv[1]))
print("GEIS follow-up checks passed")
