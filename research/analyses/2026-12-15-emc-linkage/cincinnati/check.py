"""Check exposure constraints, score direction and PDF table alignment."""

import hashlib
import json
import re
import sys
from collections import Counter
from itertools import combinations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIELDS = [
    "Pain",
    "Fatigue",
    "Physical Function",
    "Social Participation",
    "Anxiety",
    "Sleep",
    "Depression",
]
DRUG_COUNTS = [4, 2, 2, 1]
SYMBOLS = [1, 5, 5, 3, 1]


def sign(value, column):
    """1 adverse, -1 favorable, 0 within bounds, using the paper's directions."""
    direction = -1 if column in (2, 3) else 1
    return ((value > 60) - (value < 40)) * direction


def allocations():
    """Use membership, not sequence, counts. No prevalence interpretation."""
    variants = {
        name: Counter() for name in ("listed", "exclude1", "include1", "single")
    }
    for group in combinations(range(1, 6), 4):
        for p, s, a, c in product(*(combinations(group, n) for n in DRUG_COUNTS)):
            assert p == group
            count = Counter(
                [1, *p, *s, *a, *c]
            )  # participant 1 also received lorlatinib
            key = (4 in p, 4 in s)
            variants["listed"][key] += 1
            variants["include1" if 1 in p else "exclude1"][key] += 1
            if all(count[i] <= cap for i, cap in enumerate(SYMBOLS, 1)):
                variants["single"][key] += 1
    assert all((False, True) not in v for v in variants.values())
    return {
        k: [v[False, False], v[True, False], v[True, True]] for k, v in variants.items()
    }


def inspect_pdfs(raw):
    import pymupdf as pdf

    result = {}
    for k in ("mdpic", "v2", "v3"):
        with pdf.open(raw / k, filetype="pdf") as doc:
            assert len(doc) == 13
            # Unsorted, page-order text. Preserve numeric order, strip repeated whitespace.
            text = " ".join(" ".join(page.get_text() for page in doc).split())
            assert "Patient 4, with EMC, reported increased fatigue" in text
            words = doc[5].get_text("words")
            headings = [w for w in words if w[4] == "T-Score" and w[1] > 680]
            values = [
                w for w in words if 747 < w[1] < 751 and re.fullmatch(r"\d+\.\d+", w[4])
            ]
            assert len(headings) == len(values) == 7

            def centers(row):
                return [round((w[0] + w[2]) / 2, 1) for w in sorted(row)]

            result[k] = {
                "text_sha256": hashlib.sha256(text.encode()).hexdigest(),
                "length": len(text),
                "date": doc.metadata["modDate"][2:10],
                "headings": centers(headings),
                "positions": centers(values),
                "scores": [float(w[4]) for w in sorted(values)],
            }
    assert (
        (raw / "v3").read_bytes()
        == (raw / "pdf").read_bytes()
        == (raw / "mdpi_pdf").read_bytes()
    )
    return result


def inspect_tables(raw):
    from lxml import etree, html

    def norm(el):
        return " ".join(" ".join(el.itertext()).split())

    xm = etree.parse(str(raw / "PMC11816224"))
    terms = norm(xm.find(".//body"))
    for s in [
        "pazopanib (n = 4)",
        "sunitinib (n = 2)",
        "axitinib (n = 2)",
        "cabozantanib (n = 1)",
        "Four patients received multiple kinase or tyrosine kinase inhibitors",
        "switched to lorlatinib",
        "pulmonary metastatectomy",
        "patient with EHE was enrolled in a clinical trial",
        "in terms of fatigue, physical functioning",
        "three measures (pain, physical function",
        "Patient 4, with EMC, reported increased fatigue, anxiety, and depression",
    ]:
        assert s in terms, s
    assert "Enrollment in clinical trial 1 (20)" in norm(xm.xpath("//table-wrap")[0])
    assert "myxoid chondrosarcoma (Patient 4)" in norm(xm.xpath("//fig")[0])
    matrices = []
    for tree in (xm, etree.parse(str(raw / "x1")), html.parse(str(raw / "mdpi"))):
        rows = tree.xpath("//table")[1].xpath(".//tr")
        assert [norm(h) for h in rows[0].findall("th")] == [
            "",
            *[name + " T-Score" for name in FIELDS],
        ]
        matrix = []
        for i, r in enumerate(rows[1:], 1):
            cells = r.findall("td")
            assert norm(cells[0]) == "Patient " + str(i) and len(cells) == 8
            matrix.append([float(norm(c)) for c in cells[1:]])
        matrices.append(matrix)
    assert matrices[0] == matrices[1] == matrices[2]
    mismatch = []
    counts = []
    for i, (row, vals) in enumerate(
        zip(xm.xpath("//table")[1].xpath(".//tbody/tr"), matrices[0], strict=True), 1
    ):
        codes = [sign(v, j) for j, v in enumerate(vals)]
        counts.append(codes.count(1))
        for j, c in enumerate(row.findall("td")[1:]):
            color = c.get("style").split(":")[-1]
            if {"red": 1, "#92D050": -1, "solid thin": 0}[color] != codes[j]:
                mismatch.append([i, FIELDS[j], vals[j]])
    return {"row4": matrices[0][3], "adverse": counts, "discordant": mismatch}


def check_sources(raw):
    from lxml import html

    for name, rec in json.loads((HERE / "sources.json").read_text()).items():
        if "sha256" in rec:
            b = (raw / name).read_bytes()
            assert (
                len(b) == rec["bytes"]
                and hashlib.sha256(b).hexdigest() == rec["sha256"]
            ), name

    def obj(k):
        return json.loads((raw / k).read_text())

    assert "tyrosine kinase inhibitor lorlatinib" in obj("fercr")["message"]["abstract"]
    assert obj("doi_up")["message"]["total-results"] == 0
    assert obj("crorig")["message"]["DOI"] == "10.3390/cancers17030442"
    versions = [
        " ".join(" ".join(a.itertext()).split())
        for a in html.parse(str(raw / "mdpiv")).xpath("//tr")
    ]
    assert len([v for v in versions if "article pdf uploaded" in v]) == 3
    t = obj("pubid")["protocolSection"]
    assert t["identificationModule"]["acronym"] == "FAST-01"
    assert t["referencesModule"]["references"][0]["pmid"] == "36273324"
    assert [obj(k)["totalCount"] for k in ("cta", "ctb", "ctc", "ctsec")] == [
        10,
        1,
        2,
        2,
    ]
    assert [
        int(obj(k)["esearchresult"]["count"]) for k in ("pm", "prom", "ferpm2")
    ] == [6, 13, 3]
    assert obj("oc")["meta"]["total"] == 0


def verify(data):
    assert data["columns"] == FIELDS
    assert data["drugs"] == DRUG_COUNTS and data["marks"] == SYMBOLS
    assert (
        data["memberships"]
        == allocations()
        == {
            "listed": [144, 288, 288],
            "exclude1": [0, 72, 72],
            "include1": [144, 216, 216],
            "single": [0, 9, 14],
        }
    )
    result = data["table"]
    labels = [sign(v, j) for j, v in enumerate(result["row4"])]
    assert labels == [0, 1, 1, 1, 1, 0, 1]
    assert result["adverse"] == [0, 0, 4, 5, 1] and result["discordant"] == [
        [1, "Depression", 38.4]
    ]
    pdfs = data["pdfs"]
    assert len({p["text_sha256"] for p in pdfs.values()}) == 1
    for k, d in pdfs.items():
        assert d["scores"] == result["row4"] and d["length"] == 45166
        x = d["positions"]
        h = d["headings"]
        if k == "v3":
            assert max(abs(a - b) for a, b in zip(x, h, strict=True)) < 0.4
        else:
            assert abs(x[0] - h[2]) < 0.4 and abs(x[0] - h[0]) > 130


if __name__ == "__main__":
    data = json.loads((HERE / "extract.json").read_text())
    from cft import check_cft, read_trial

    verify(data)
    check_cft(data["treated_cft"])
    if len(sys.argv) > 1:
        folder = Path(sys.argv[1])
        check_sources(folder)
        assert read_trial(folder) == data["treated_cft"]
        assert inspect_pdfs(folder) == data["pdfs"]
        assert inspect_tables(folder) == data["table"]
    print(
        "Three versions. Five of seven adverse scores in the single EMC row. Sunitinib unassigned."
    )
