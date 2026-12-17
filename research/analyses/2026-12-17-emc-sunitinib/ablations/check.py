"""Offline arithmetic and ledger, optional source replay from preserved objects."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from math import comb, erfc, exp, log, sqrt
from pathlib import Path

D = Path(__file__).resolve().parent
L = "10.5430/jst.v6n1p18"
Y = "PMID:32123617"
M = "PMID:41634171"
O = "PMID:19514086"


def rows(name):
    with (D / (name + ".csv")).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def ledger():
    s = json.loads((D / "sources.json").read_text(encoding="utf-8"))
    c = rows("checks")
    g = rows("coverage")
    assert [r["id"] for r in c] == [f"ablations-{i:02d}" for i in range(1, 72)]
    assert Counter(r["report"] for r in c) == {
        L: 20,
        Y.lower(): 24,
        M.lower(): 21,
        O.lower(): 6,
    }
    assert Counter(r["status"] for r in c) == {
        "compatible": 26,
        "unresolved": 20,
        "conditional": 19,
        "conflict_as_printed": 6,
    }
    for r in c + g:
        assert all(r.values())
    assert len(g) == 37 and {r["record"] for r in g} == {L, Y, M, O}
    for key in (L, Y, M):
        assert {r["area"] for r in g if r["record"] == key} == {
            "text",
            "tables",
            "figures",
            "supplements",
            "linked sources",
            "results",
        }
    refs = rows("references")
    for key, n in [(Y, 25), (M, 35)]:
        assert [int(r["reference"]) for r in refs if r["record"] == key] == list(
            range(1, n + 1)
        )
    leads = rows("discovery")
    assert (len(leads), len({r["record"] for r in leads})) == (195, 110)
    for r in leads + refs + rows("passages"):
        assert len(s["items"][r["receipt"]]["sha256"]) == 64
    assert len({(r["receipt"], r["row"]) for r in leads}) == len(leads)
    for k in (
        "19514086",
        "41721153",
        "41634171",
        "32123617",
        "43013146",
        "21426817",
        "22925697",
    ):
        assert s["identifiers"][k] == f"https://pubmed.ncbi.nlm.nih.gov/{k}/"
    return s["items"]


def km(n, c):
    p = 1
    g = 0
    for i in range(len(c)):
        if c[i] == "d":
            p *= 1 - 1 / n
            g += 1 / (n * (n - 1))
        n -= 1
    return tuple(
        round(100 * z, 2)
        for z in [p]
        + [exp(log(p) * exp(a * sqrt(g) / abs(log(p)))) for a in (1.95996, -1.95996)]
    )


def binary(a, n, b, m):
    t = a + b
    z = m + n
    u = comb(n, a) * comb(m, b)
    f = sum(
        v
        for i in range(max(0, t - m), min(n, t) + 1)
        if (v := comb(n, i) * comb(m, t - i)) <= u
    ) / comb(z, t)
    return tuple(
        round(x, 7)
        for x in [f]
        + [
            erfc(max(abs(m * a - n * b) - s, 0) * sqrt(z / (n * m * t * (z - t) * 2)))
            for s in (0, z / 2)
        ]
    )


# Illustrative event sequences, not patient records. c removes the person from subsequent risk sets.
def verify_survival():
    complete = "d" * 11 + "cd"
    incomplete = "d" * 21
    pooled = "d" * 32 + "cd"
    for n, x, y, early, late, risk in [
        (27, complete, "d", (55.3, 34.9, 71.7), (51.4, 31.3, 68.2), 13),
        (25, incomplete, "cd", (16, 5, 32.5), (10.7, 2.2, 27), 2),
        (52, pooled, "cdd", (36.4, 23.7, 49.3), (32.2, 20, 45), 15),
    ]:
        assert n - len(x + y) == risk
        for value, target in [(km(n, x), early), (km(n, x + y), late)]:
            assert max(abs(a - b) for a, b in zip(value, target)) <= 0.1
        print(n, "illustrative 3y and 5y OS and log-log limits", km(n, x), km(n, x + y))
    assert (
        (complete + "d").count("d") + (incomplete + "cd").count("d")
        == (pooled + "cdd").count("d")
        == 35
    )
    assert 36 + 1 + 1 == 38 and 38 + 14 == 52 and 21 + 2 == 23 and 23 + 4 == 27


BASE = [
    (14, 15, 0.588),
    (7, 7, 1),
    (6, 6, 1),
    (1, 0, 1),
    (16, 16, 0.781),
    (12, 8, 0.404),
]
MODEL = [
    (1.011, 0.9944, 1.027, 0.203),
    (1.191, 0.6248, 2.271, 0.595),
    (1.367, 0.6247, 2.992, 0.434),
    (0.867, 0.3969, 1.895, 0.721),
    (0.8394, 0.443, 1.59, 0.591),
    (1.024, 0.9848, 1.066, 0.231),
    (1.054, 0.9872, 1.126, 0.115),
    (3.714, 1.851, 7.451, 0.0002),
    (3.217, 1.603, 6.456, 0.00101),
    (1.325, 0.6773, 2.593, 0.411),
    (0.7989, 0.9626, 0.9955, 0.013),
    (0.981, 0.9639, 0.9984, 0.0325),
]


def verify_counts():
    assert round((6.8 / 4.8 - 1) * 100, 1) == 41.7
    assert 14 + 10 + 3 + 1 == 28 and 28 - 2 == 26 and 9 + 2 - 1 == 10
    assert 50000 / 1000 == 50 and round(24 / 63 * 100, 1) == 38.1
    bounds = 24 - (63 - 59), min(24, 59)
    assert bounds == (20, 24) and (75 - bounds[1], 75 - bounds[0], 209 - 59) == (
        51,
        55,
        150,
    )
    assert round(137 / 209 * 100, 2) == 65.55 and round(75 / 137 * 100, 1) == 54.7
    assert [a + b for a, b, _ in BASE] == [29, 14, 12, 1, 32, 20]
    assert [
        round((27 * a + 25 * b) / 52, 2) for a, b in [(48, 61), (28, 12), (12, 14)]
    ] == [54.25, 20.31, 12.96]
    values = [binary(a, 27, b, 25) for a, b, _ in BASE]
    assert [
        sum(round(v[j], 3) == claim for v, (_, _, claim) in zip(values, BASE))
        for j in range(3)
    ] == [6, 0, 3]
    assert binary(10, 28, 20, 235) == (0.0002709, 0.0000187, 0.0000731)
    missing = [binary(10, 28 + i, 20, 238 - i) for i in range(4)]
    assert min(missing)[0:2] == (0.0002456, 0.0000155) and max(missing)[0:2] == (
        0.0006569,
        0.0000854,
    )
    print("Fisher, Pearson, Yates", values, "Size allocations", missing)
    outside = []
    for hr, lo, hi, p in MODEL:
        mid = sqrt(lo * hi)
        approx = erfc(abs(log(mid)) * 3.92 / log(hi / lo) / sqrt(2))
        assert abs(approx - p) < 0.005
        if not lo < hr < hi:
            outside.append(hr)
        else:
            assert abs(mid - hr) < 0.001
    assert outside == [0.7989]
    assert round(sqrt(0.9626 * 0.9955), 4) == 0.9789


def plain(node):
    return " ".join("".join(node.itertext()).split())


def replay(raw, index):
    for k, v in index.items():
        if "sha256" in v:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k

    def xml(k):
        return ET.parse(raw / k)

    def js(k):
        return json.loads((raw / k).read_bytes())

    def pdf(k):
        return " ".join(
            subprocess.check_output(["pdftotext", "-raw", str(raw / k), "-"])
            .decode()
            .split()
        )

    def need(t, *args):
        for a in args:
            assert a in t, a

    l = pdf("lpdf")
    need(
        l,
        "November 23, 2015",
        "4.8 cm × 2.5 cm",
        "6.8 cm × 4.6 cm",
        "16 MF/HPF",
        "EWSR1-CRB1",
        "EWSR1-CREB1",
        "EWSR1 rearrangement studies were negative",
        "appeared uninvolved",
    )
    need(
        pdf("cpdf"), "Decreased, 45 days", "(a and b) gross appearance", "5 cm primary"
    )
    need(pdf("rfa_pdf"), "137 of 209", "0.7989")
    p = {}
    for k in ("pm0", "pm55", "pm110", "pmadd", "ribs"):
        for t in xml(k).iter("PubmedArticle"):
            p[t.findtext("MedlineCitation/PMID")] = t

    def abst(n):
        return plain(p[str(n)].find(".//Abstract"))

    need(
        abst(21496864),
        "died 45 days after diagnosis because of surgical complications",
        "Complete surgical resection",
    )
    need(abst(27747033), "tracheobronchial myxoid chondrosarcoma")
    need(abst(1935523), "arising from the left upper lobe bronchus")
    need(abst(17681099), "49-year-old woman", "2.5 years")
    need(abst(23252871), "EWSR1-CREB1")
    need(abst(19514086), "24 of 63", "9 of 20", "12.9 months", "59.2%")
    assert p["21426817"].find(".//Abstract") is None
    need(plain(p["21426817"].find(".//ArticleTitle")), "dedifferentiated")
    assert "4041" in plain(
        p["19514086"].find(".//CommentsCorrections[@RefType='ErratumIn']")
    )
    assert js("errc")["message"]["page"] == "4041-4041"
    assert js("erroa")["biblio"]["first_page"] == "4041"
    need(
        plain(xml("PMC3487864").find("body")),
        "left upper lobectomy with systemic lymph node dissection",
        "without anemia after two weeks",
        "every three month",
        "32 months after operation",
    )
    y = xml("PMC7049877")
    m = xml("PMC13017976s")
    for source, target, key in [(y, Y, "PMC7049877list"), (m, M, "PMC13017976list")]:
        assert len(source.findall(".//fig")) == 3 and not source.findall(
            ".//supplementary-material"
        )
        assert len(xml(key).findall(".//{*}Key")) == 7
        rr = source.findall(".//ref")
        assert len(rr) == len([r for r in rows("references") if r["record"] == target])
        for r in rows("references"):
            if r["record"] == target and r["target"].startswith("PMID:"):
                pid = r["target"].split(":")[1]
                assert (
                    rr[int(r["reference"]) - 1].findtext(
                        ".//pub-id[@pub-id-type='pmid']"
                    )
                    == pid
                )
                assert any(
                    a.findtext("MedlineCitation/PMID") == pid
                    for a in xml(r["receipt"]).iter("PubmedArticle")
                )
    t = y.findall(".//tbody/tr")
    assert len(t) == 24 and all(len(r) == 7 for r in t)
    assert sum(len(re.findall(r"\d+\s*/[FM]", plain(r[1]))) for r in t) == 28
    assert sum(plain(r[4]).count("Myxoid") for r in t) == 11
    assert sum(plain(r[4]).count("Myxoid/Hyaline") for r in t) == 2
    assert {q.attrib["rid"] for r in t for q in r.iter("xref")} == {
        f"ref{i}" for i in range(1, 26) if i != 3
    }
    need(
        plain(t[6]),
        "Li, 2011",
        "Severe anemia",
        "Myxoid",
        "2 weeks",
        "3 months",
        "32 months",
    )
    need(plain(t[9]), "Steurer", "49/M")
    need(
        plain(y.find("body")),
        "bronchial chondrosarcomas",
        "28 cases",
        "14 studies",
        "Ten additional",
        "(a and b) gross appearance",
    )
    need(
        plain(m.find("body")),
        "50,000/mL",
        "21 developed lung metastases",
        "137 of 209",
        "10 tumors (36%)",
        "54.7%",
        "23 patients developed new metastases",
        "18 patients with 59 sessions",
        "10.7%",
        "55.3%",
    )
    a, b, c = [
        [list(map(plain, row)) for row in table.find("tbody")]
        for table in m.iter("table")
    ]
    assert [
        (int(b[i][2]), int(b[i][3]), float(b[i][4])) for i in (2, 4, 6, 10, 12, 18)
    ] == BASE
    assert [int(a[i][2]) for i in (2, 4, 6, 10, 12, 18)] == [29, 14, 12, 1, 18, 20]
    model = []
    for row in c:
        for i, cell in enumerate(row):
            if "–" in cell:
                model.append(
                    (float(row[i - 1]), *map(float, cell.split("–")), float(row[i + 1]))
                )
    assert model == MODEL
    for k in ("ucr", "updlung", "rfa_update", "updlet", "updold", "upde"):
        assert js(k)["message"]["total-results"] == 0
    assert len(rows("passages")) == 12
    need(
        (raw / "ct3").read_text(),
        "29 cases of lung and four of bronchial origin",
        "Yasin",
        "Morgenroth",
        "Azimullah",
        "Alkotob",
    )
    q = js("semmia")["data"][0]
    assert q["citingPaper"]["externalIds"]["PubMed"] == "43013146"
    need(" ".join(q["contexts"]), "64%", "54.7%", "26]")
    assert re.search(
        'data-counter="26[.]"[^>]*>(?:(?!</li>).)*Nakamura T(?:(?!</li>).)*Long-term clinical outcome',
        (raw / "fop").read_text(),
        re.DOTALL,
    )
    print("Receipts verified", sum("sha256" in v for v in index.values()))


if __name__ == "__main__":
    index = ledger()
    verify_survival()
    verify_counts()
    if len(sys.argv) > 1:
        replay(Path(sys.argv[1]), index)
    print("71 tests, 37 coverage rows, 60 reference comparisons and 12 linked passages")
