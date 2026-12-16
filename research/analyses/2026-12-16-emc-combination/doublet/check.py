"""Check the compact ledgers, and optionally the raw source files."""

import csv
import hashlib
import html
import json
import math
import re
import struct
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
DOI = "10.1007/s00280-015-2705-z"
PMID = "25791363"


def ledger(name):
    with (HERE / (name + ".csv")).open(encoding="utf8") as inp:
        rows = list(csv.DictReader(inp))
    assert all(None not in r and all(r.values()) for r in rows)
    return rows


def cell(value, default):
    if value == "NA":
        return None, 0
    notes = {"a": 8, "b": 2, "c": 12, "d": 3}
    return float(value.rstrip("abcd")), notes.get(value[-1], default)


def pixel(x, y):
    # Axis calibration from the labeled ticks, zero-based pixels.
    return (x - 63) / 40, 10 ** ((189 - y) / 84)


def offline():
    checks = ledger("checks")
    coverage = ledger("coverage")
    use = ledger("passages")
    pk = ledger("pk")
    assert [x["id"] for x in checks] == [f"doublet-{n:02}" for n in range(1, 25)]
    assert all(
        r["report"] == DOI
        and r["stream"] == "mixed_context"
        and r["root"].startswith("doublet-")
        for r in checks
    )
    assert [r["id"] for r in checks if r["status"] == "conflict_as_printed"] == [
        "doublet-05"
    ]
    assert len(coverage) == 17 and all(r["record"] == "PMID:" + PMID for r in coverage)
    assert {r["area"] for r in coverage} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert len(use) == 5 and len({r["source"] for r in use}) == 5
    assert len(pk) == 9
    fig = sorted(pk, key=lambda r: int(r["figure_order"]))
    assert [r["cohort"] for r in fig] == [
        "0.4/60",
        "0.6/60",
        "0.75/60",
        "0.9/60",
        "1.1/60",
        "1.1/60",
        "1.3/60",
        "1.3/60",
        "1.3/75",
    ]
    assert [int(r["figure_n"]) for r in fig] == [6, 12, 3, 3, 3, 6, 8, 2, 6]
    assert len({(r["cohort"], r["figure_n"]) for r in pk}) == 9
    assert [sum(int(r[k]) for r in pk) for k in ("figure_n", "header_n")] == [49, 43]
    assert [i for i, r in enumerate(pk) if r["figure_n"] != r["header_n"]] == [
        1,
        5,
        6,
        7,
    ]
    params = list(pk[0])[5:]
    vals = {}
    ns = []
    for k in params:
        arr = [cell(r[k], int(r["header_n"])) for r in pk]
        assert all(n <= int(r["figure_n"]) for (_, n), r in zip(arr, pk))
        vals[k] = [v for v, n in arr if n]
        ns.append(sum(n for _, n in arr))
    assert ns == [32, 32, 32, 30, 30, 30, 48]
    assert [i for i, r in enumerate(pk) if all(r[k] == "NA" for k in params[:-1])] == [
        2,
        8,
    ]
    t, c, auc, inf, cl, v, h = vals.values()
    assert (min(t), max(t)) == (1.61, 2.84)
    assert c[:3] == [1.54, 2.4, 10.3] and c[3:] == [3.46, 5.78, 5.66, 8.91]
    assert math.isclose(c[4] - c[5], 0.12)
    assert all(x < y for x, y in zip(auc, inf))
    assert auc[3:] == [23.1, 31.5, 32.7, 49.4] and inf[3:] == [34.7, 41.2, 39, 62.6]
    assert cl[:3] == sorted(cl[:3], reverse=True) and v[:3] == sorted(v[:3])
    assert cl[3:] == [41.7, 40, 54.3, 40.8] and v[3:] == [5737, 1741, 4011, 2805]
    assert (min(h), min(h[1:]), max(h[1:])) == (14.7, 62.6, 160)
    lower, upper = (1717, 2695)
    assert lower < 2218 < upper
    assert [n * 3 for n in [1, 4, 38]] == [3, 12, 114]
    assert math.ceil(5.5 / 1.1) == 5 and math.ceil(20.7 / 1.3) == 16
    assert [max(i for i in range(n) if i * 3 < n) for n in (6, 8)] == [1, 2]
    assert [round(100 * x / 49) for x in (20, 8, 19, 6, 18)] == [41, 16, 39, 12, 37]
    assert [
        [i for i in range(50) if round(i * 100 / 49) == p] for p in (65, 63, 53, 45)
    ] == [[32], [31], [26], [22]]
    assert pixel(63, 21) == (0, 100) and pixel(543, 357) == (12, 0.01)
    t1, c1 = pixel(176, 176)
    t2, c2 = pixel(503, 289)
    assert t1 == 2.825 and t2 == 11 and 1.4 < c1 < 1.5 and 0.064 < c2 < 0.065
    print(
        "24 checks, 17 coverage entries, 5 incoming links. Legend 49, headers 43. Row totals",
        ns,
    )
    print("Approximate low-dose plotted points", t1, c1, t2, c2)
    return pk


def clean(s):
    return re.sub(r"\s+", "", s)


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def tables(page):
    # Compare only populated cells, preserving the original row and column order.
    def entries(tag, x):
        return re.findall(
            r"<" + tag + r"\b[^>]*>(.*?)</" + tag + ">",
            x,
            flags=re.DOTALL | re.IGNORECASE,
        )

    return [
        [
            [
                clean(strip_tags(v))
                for v in entries("t[hd]", row)
                if clean(strip_tags(v))
            ]
            for row in entries("tr", tab)
        ]
        for tab in entries("table", page)
    ]


def txt(v):
    return "".join(v.itertext())


def validate(path, entry):
    data = path.read_bytes()
    assert (
        len(data) == int(entry["bytes"])
        and hashlib.sha256(data).hexdigest() == entry["sha256"]
    ), path


def verify(root, pk, earlier=None):
    def string(k):
        return (root / k).read_text()

    def data(k):
        return json.loads(string(k))

    def same(a, b):
        assert len(a) == len(b), (len(a), len(b))
        for i, (left, right) in enumerate(zip(a, b)):
            assert left == right, (i, left, right)

    receipt = json.loads((HERE / "sources.json").read_text())["items"]
    good = 0
    for f, v in receipt.items():
        if "error" not in v:
            validate(root / f, v)
            good += 1
    print(good, "successful receipts verified")
    assert "html" in string("complete")[:150].lower()
    assert "Access this article" in string("pub")
    xml = ET.parse(root / "PMC4978949")
    assert xml.findtext('.//article-id[@pub-id-type="doi"]') == DOI
    assert not xml.findall(".//supplementary-material")
    assert len(ET.parse(root / "list").findall(".//{*}Key")) == 3
    allrows = [
        [[clean(txt(v)) for v in row if clean(txt(v))] for row in el.findall(".//tr")]
        for el in xml.findall(".//table-wrap")
    ]
    nlm = tables(string("nlm"))
    assert len(nlm) == len(allrows) == 4
    for i, (a, b) in enumerate(zip(allrows, nlm), 1):
        same(a, b)
        print("PMC Table", i, sum(len(r) for r in a), "populated cells")
    for i in (2, 3):
        same(allrows[i - 1], tables(string("table" + str(i)))[0])
    if earlier:
        meta = json.loads((earlier / "../packet/sources.json").read_text())
        for i, f in [(1, "t1.html"), (4, "springer.html")]:
            validate(earlier / f, meta[f])
            same(allrows[i - 1], tables((earlier / f).read_text())[0])
        print("Earlier publisher copies of Tables 1 and 4 passed")
    tab1, tab2, tab3, tab4 = allrows
    assert len(tab3) == 10
    assert [r[0] for r in tab3[3:]] == [
        "Tmax(h)",
        "Cmax(ng/mL)",
        "AUClast(ngh/mL)",
        "AUC∞(ngh/mL)",
        "CL(L/h)",
        "Vss(L)",
        "t1/2(h)",
    ]
    assert "an=8,bn=2,cn=12,dn=3" in clean(
        txt(xml.find('.//table-wrap[@id="T3"]/table-wrap-foot'))
    )
    for j, r in enumerate(pk):
        assert tab1[2][j] == r["cohort"] + "(n=" + r["figure_n"] + ")"
        assert tab3[2][j] == r["cohort"] + "(n=" + r["header_n"] + ")"
        assert [t[j + 1] for t in tab3[3:]] == list(r.values())[5:]
    assert [tab1[4][j] for j in [3, 7]] == ["49–70", "41–43"]
    tox = {row[0]: row[1:] for row in tab2[3:]}
    assert all(
        tox[k][5] == "1(33)"
        for k in (
            "Alldrug-relatedgrade3and4adverseevents",
            "Hemorrhage",
            "Gastriculcer",
        )
    )
    assert tox["Duodenalulcer"] == []
    assert [tab4[-1][i] for i in (1, 3, 6, 7)] == ["2a", "0", "1b", "0"]
    p = {v.get("id"): txt(v) for v in xml.findall(".//p")}
    for n, terms in {
        11: ["500/μL", "25,000/μL", "grade ≤1 nonosseous"],
        12: ["500 μL", "25 000 μL", "less than one-third"],
        16: ["12.1 weeks", "1–38", "2–18", "10–75", "5.5", "20.7", "230", "275"],
        20: ["65 %", "63 %", "53 %", "45 %", "7–13", "6–86"],
        21: ["49-year-old", "1.1/60", "osteogenic", "day 38", "day 39", "not related"],
        22: ["41 %", "16 %", "39 %", "12 %", "37 %", "6–12 days"],
        23: ["1.5–3 h", "62.6 to 160 h", "unreliable"],
        24: ["23.1 to 34.7 h", "1717 to 2695", "2218", "34.8 to 59.9"],
    }.items():
        for term in terms:
            assert term in p["P" + str(n)], (n, term)
    im = (root / "image").read_bytes()
    assert im.startswith(b"\x89PNG") and struct.unpack(">II", im[16:24]) == (600, 405)
    assert "280_2015_2705_Fig1_HTML" in string("fig")
    pub = {e.findtext(".//PMID"): e for e in ET.parse(root / "pm").getroot()}
    assert pub[PMID].findtext(".//Volume") == "75"
    article = data("cr")["message"]
    assert (article["volume"], article["issue"], article["page"]) == (
        "75",
        "5",
        "1047-1055",
    )
    ref = next(
        x for x in data("cr4")["message"]["reference"] if x["key"] == "371_CR234"
    )
    assert ref["DOI"] == DOI
    cite = string("citing4").split('id="ref-CR234"')[1].split("</p>")[0]
    assert DOI in cite
    assert all("Pharmacol 5(5):1047–1055" in t for t in (cite, ref["unstructured"]))
    ids = {r["source"][5:] for r in ledger("passages")}
    assert {str(n) for n in data("icite")["data"][0]["cited_by"]} == ids
    assert {
        r["citingPaper"]["externalIds"]["PubMed"] for r in data("s2")["data"]
    } == ids
    assert {re.search(r"pmid:(\d+)", r["citing"])[1] for r in data("oc")} == ids
    assert data("updates")["message"]["total-results"] == 0
    print(
        "Archive comparison complete. Legend transcription and pixel selection are visual checks."
    )


if __name__ == "__main__":
    pk = offline()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]), pk, Path(sys.argv[2]) if len(sys.argv) > 2 else None)
