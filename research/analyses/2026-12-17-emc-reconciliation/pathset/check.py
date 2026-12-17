"""Replay reported-count arithmetic and optionally bind to source documents."""

import csv
import hashlib
import json
import re
import statistics
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
registry, rmh, malik, model, classifier = [
    "21212061",
    "28141799",
    "39636306",
    "36316541",
    "37921028",
]
papers = [registry, rmh, malik, model, classifier]
manifest = json.loads((ROOT / "sources.json").read_text())


def read(name):
    with (ROOT / (name + ".csv")).open() as fh:
        return list(csv.DictReader(fh))


checks = read("checks")
coverage = read("coverage")
passages = read("passages")
rates = read("incidence")
tests = read("concordance")
partners = read("transcripts")
keys = manifest["identifiers"]
assert {r["report"] for r in checks} == {
    keys[k]["doi"].split("doi.org/")[1] for k in papers
}
assert all(
    r["id"] == f"pathset-{i:02d}"
    and all(r.values())
    and r["status"]
    in {"compatible", "conflict_as_printed", "unresolved", "conditional"}
    for i, r in enumerate(checks, 1)
)
for n in papers:
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + n} == {
        "text",
        "results",
        "figures",
        "tables",
        "supplements",
        "linked sources",
    }
assert all(
    all(r.values()) and r["outcome"] in {"Not applicable", "Checked", "Unresolved"}
    for r in coverage
)
assert len({(r["source"], r["citing"]) for r in passages}) == 145
assert Counter(r["scope"] for r in passages) == {
    "Index only": 76,
    "Linked paragraph screened": 65,
    "No exact paragraph join": 4,
}


def registry_test():
    assert [int(x["cases"]) for x in rates] == [1185, 1236, 214, 138, 59, 61]
    assert sum(int(x["cases"]) for x in rates) == 2893
    excludes = []
    for x in rates:
        # A single unrounded reference rate must work for BOTH ratios.
        w = float(x["white"])
        low, high = w - 0.05, w + 0.05
        for k in ["black", "other"]:
            rate = float(x[k])
            rr, l, u = map(float, re.findall(r"\d+(?:\.\d+)?", x["rr_" + k]))
            assert l < rr < u
            excludes.append(l > 1 or u < 1)
            low = max(low, (rate - 0.05) / rr)
            high = min(high, (rate + 0.05) / rr)
        assert low < high
    assert excludes == [True, True, False, True] + [False] * 6 + [True, False]
    assert round(15 / 18 * 100) == 83


def margins():
    diffs = []
    for i, x in enumerate(tests):
        n = int(x["suspected"])
        cells = x["fish_then_pcr"].split()
        assert sum(map(int, cells[1:4])) == int(cells[0])
        if i == 2:
            assert cells[4:] == ["NA"] * 4 and x["grid"].split() == ["NA"] * 8
            continue
        a = list(map(int, cells))
        b = list(map(int, x["grid"].split()))
        assert a[0] == n and a[4] == sum(a[5:])
        assert a[1] == sum(b[:4]) and a[2] == sum(b[4:])
        residual = [t - b[j] - b[j + 4] for j, t in enumerate(a[5:] + [n - a[4]])]
        assert min(residual) >= 0 and sum(residual) == a[3]
        if i == 3:
            assert residual == [0, 0, 0, 1]
            assert [b[j] for j in [0, 1, 4, 5]] == [14, 7, 0, 11]
            assert round(100 * a[7] / a[4], 1) == 5.9
        for which, counts, dens, pct in [
            ("a", a, [n] + [a[0]] * 3 + [n] + [a[4]] * 3, x["percents"]),
            ("b", b, [n] * 8, x["grid_percents"]),
        ]:
            for j, (c, d, printed) in enumerate(
                zip(counts, dens, map(float, pct.split()), strict=True)
            ):
                if abs(c / d * 100 - printed) > 0.05 + 1e-9:
                    diffs.append((i, which, j))
    assert diffs == [
        (1, "a", 1),
        (3, "a", 7),
        (5, "a", 5),
        (5, "b", 7),
        (8, "a", 2),
        (8, "a", 4),
    ], diffs
    assert [int(r["reported"].split()[0]) for r in partners] == [
        46,
        4,
        11,
        13,
        3,
        3,
        10,
        16,
        1,
        2,
        3,
        1,
    ]
    assert [round(100 * 111 / d, 1) for d in (772, 445)] == [14.4, 24.9]
    assert 753 + 445 - 772 == 426 and 210 + 524 + 19 == 753
    assert sum([43, 36, 36, 11, 7, 12, 23]) == 168


def other():
    assert sum((17, 23)) == 40
    assert round(5.09 - 5.01, 2) == 0.08
    assert sum([9, 2, 1, 6, 7, 7]) == 32 and round(3200 / 614, 1) == 5.2
    assert [round(i / 26 * 100) for i in [3 + 3, 5, 3 + 2 + 3 + 6]] == [23, 19, 54]
    assert [round(i / 18 * 100) for i in [11 + 2, 11 + 3 + 2]] == [72, 89]
    assert statistics.median([10, 49, 33, 8, 61]) == 33


def source(raw):
    import openpyxl
    from docx import Document
    from lxml import etree as et

    def xml(key):
        return et.parse(raw / key)

    def text(x):
        return " ".join("".join(x.itertext()).split())

    def whole(key):
        return text(xml(key).getroot())

    def tables(k):
        return [
            [[text(c) for c in tr if c.tag in ("th", "td")] for tr in t.iter("tr")]
            for t in xml(k).iter("table")
        ]

    def pdf(key):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(raw / key), "-"], text=True
        )

    def all_json(key):
        return json.loads((raw / key).read_text())

    for k, x in manifest["items"].items():
        if x.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == x["sha256"], k
    assert not xml("meta").xpath("//CommentsCorrections")
    for k in ["notice21212061", "updates28141799", "upmalik", "notice36316541", "upr"]:
        assert all_json(k)["message"]["total-results"] == 0
    for k in papers:
        assert k in whole(k)
        assert {
            r["citing"].split(":")[-1] for r in passages if r["source"] == "PMID:" + k
        } == {q["id"] for q in all_json("cite" + k)["citationList"]["citation"]}
    for r in passages:
        if not r["body"]:
            continue
        d = xml(r["body"])
        n = r["source"][5:]
        doi = keys[n]["doi"].split("doi.org/")[1]
        ids = [
            v.get("id", "")
            for v in d.iter("ref")
            if n in text(v) or doi in text(v).lower()
        ]
        assert r["ref"] == " ".join(ids)
        pars = [
            z
            for z in d.xpath("//body//p")
            if any(set(e.get("rid", "").split()) & set(ids) for e in z.iter("xref"))
        ]
        assert len(pars) == int(r["paragraphs"])
        if r["citing"] == "PMID:37686615":
            assert any("associated with lung metastasis" in text(z) for z in pars)
    t1, t2 = tables(registry)
    for u, v, r in zip(t1[1:], t2[2:], rates, strict=True):
        assert u == [r["group"], r["overall"]] and v[3:] == [
            r[c] for c in ("white", "black", "other", "rr_black", "rr_other")
        ]
    assert "Fifteen cases had an EWS/CHN fusion transcript" in whole("pubrefs")
    assert "9231/3 Myxoid chondrosarcoma" in " ".join(pdf("icd3a").split())
    assert [j for j, t in enumerate(pdf("seer").split("\f"), 1) if "9231/3" in t] == [
        174,
        179,
        184,
    ]
    a, b, c, d, e = tables(rmh)
    for u, v, r in zip(a[3:], b[2:], tests, strict=True):
        assert u[:2] == [r["group"], r["suspected"]] and u[1] == v[1]
        assert [" ".join(k) for k in [u[2::2], u[3::2], v[2::2], v[3::2]]] == list(
            r.values()
        )[2:]
    assert c[1:] == [list(r.values()) for r in partners]
    assert (
        len(d) == 5
        and len(e) == 14
        and statistics.median([int(row[1].split("/")[0]) for row in e[1:]]) == 54
    )
    a, b, c = Document(raw / "bjc20174x1.docx").tables
    assert len(b.rows) == 41
    assert [j for j, r in enumerate(b.rows) if r.cells[2].text.strip() == "EMC"] == [
        1,
        5,
        9,
        10,
        12,
        32,
    ]
    assert [
        j
        for j, r in enumerate(b.rows)
        if "small cell carcinoma" in " ".join(r.cells[1].text.lower().split())
    ] == [7, 8, 29, 35, 39]
    assert sum(int(r.cells[1].text) for r in c.rows[1:]) == 168
    genes = all_json("genes")["result"]
    assert {genes[k]["name"]: genes[k]["chromosome"] for k in genes["uids"]} == {
        "MDM4": "1",
        "MYB": "6",
        "MET": "7",
        "EGFR": "7",
        "MYC": "8",
    }
    assert all(
        v in whole(model)
        for v in [
            "NR4R3",
            "chromosome 8 amplification",
            "EGFR and MET",
            "at passage 5",
            "at p6",
            "5.09 days",
        ]
    )
    assert all(v in pdf("pdf" + model) for v in ("5.01", "5.09"))
    s = pdf("13577_2022_818_MOESM1_ESM.pdf")
    assert s.count("short-variant") == 12 and "1.36 Muts/Mb" in s and "1.7 Muts/Mb" in s
    calls = [
        l.split()
        for l in pdf("13577_2022_818_MOESM2_ESM.pdf").splitlines()
        if re.search(r"Amelogenin|Chr\d+", l)
    ]
    assert len(calls) == 32 and all(r[2] == r[3] for r in calls)
    w1, w2 = openpyxl.load_workbook(raw / "428_2024_3977_MOESM2_ESM.xlsx").worksheets

    def values(j, start=3, stop=18):
        return [str(w1.cell(i, j).value).strip() for i in range(start, stop)]

    assert Counter(values(5, 3, 33)) == {"Biopsy": 15, "Excision": 15}
    for i, row in enumerate(tables(malik)[0][2:], 3):
        for j, call in enumerate(row[1:8], 10):
            val = str(w1.cell(i, j).value).strip().lower()
            assert ("+" in call) == val.startswith("pos") and ("N/A" in call) == (
                val == "n/a"
            )
        if i < 18:
            for j, k in enumerate([1, 2, 3, 4, 21, 22], 1):
                assert (
                    str(w1.cell(i, k).value).strip() == str(w2.cell(i, j).value).strip()
                )
    assert [sum(t.startswith("Pos") for t in values(j, 13)) for j in range(12, 17)] == [
        4,
        5,
        3,
        2,
        3,
    ]
    assert [k for k, v in enumerate(values(22, 3, 7), 1) if "-22q" in v] == [1, 2, 3]
    assert "H3:H4" in str(w2.merged_cells)
    labels = [str(w2.cell(i, 8).value) for i in range(3, 18) if i != 4]
    assert [
        sum(s in v for v in labels)
        for s in ("Lost", "No evidece", "Lung metastases", "died")
    ] == [9, 2, 3, 1]
    assert "SOX10 (four of five)" in whole(malik)
    assert tables(classifier)[1][28][1:3] == ["19", "54"]
    assert "three with a high and two with low score" in whole(classifier)
    assert "Three cases had a high and six had a low match" in whole(classifier)


if __name__ == "__main__":
    registry_test()
    margins()
    other()
    if len(sys.argv) > 1:
        source(Path(sys.argv[1]))
    print(
        len(checks),
        "checks,",
        len(passages),
        "citation edges. Source replay",
        "passed" if len(sys.argv) > 1 else "optional",
    )
