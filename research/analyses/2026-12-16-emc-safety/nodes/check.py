"""Reconstruct clinical tables. Raw mode adds XML, figure and PDF checks."""

import csv
import hashlib
import json
import math
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from statistics import NormalDist

here = Path(__file__).resolve().parent


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def wald(r, l, h):
    se = math.log(h / l) / (2 * NormalDist().inv_cdf(0.975))
    return math.erfc(abs(math.log(r)) / se / 2**0.5)


def validate():
    ledger = read("checks.csv")
    assert len(ledger) == len({r["id"] for r in ledger}) == 29
    assert all(len(r) == 10 and all(r.values()) for r in ledger)
    rows = read("tissue.csv")
    assert [int(r["case"]) for r in rows] == list(range(1, 14))
    a, b = rows[:7], rows[7:]
    assert [r["case"] for r in rows if r["row_label"] == "extraskeletal myxoid"] == [
        "2",
        "11",
    ]
    assert Counter(r["metastatic_site"] for r in b) == {
        "lung": 4,
        "spine": 1,
        "subcutaneous": 1,
    }
    assert all(r["node_C"] == r["node_D"] == "" for r in b)

    def positives(data, col):
        return [int(r["case"]) for r in data if r[col] == "+"]

    assert positives(a, "primary_C") == positives(a, "node_C") == [3, 5]
    assert positives(a, "primary_D") == [3, 5, 6, 7]
    assert positives(a, "node_D") == list(range(1, 8))
    assert positives(b, "primary_D") == positives(b, "primary_C") == [11]
    assert b[1]["row_label"] == "leiomyosarcoma"
    assert round(457 / 7, 1) == 65.3 and round(398 / 6, 1) == 66.3
    assert [round(100 / n, 1) for n in (6, 7)] == [16.7, 14.3]
    assert round(2800 / 1597, 2) == 1.75 and round(2900 / 242, 1) == 12.0
    t = [57, 42, 23, 19, 18, 11, 9, 9, 8, 7, 6, 6, 4, 3, 3, 2, 1, 1, 1, 1, 11]
    assert len(t) == 21 and sum(t) == 290 - 48 == 147 + 95 == 242 and 290 - 58 == 232
    assert t[8] == 8 and t[3] == 19 and t[-2] == 1
    assert t[10] + t[12] + t[14] == 13
    assert 198 + 17 + 27 == 242 and 17 + 10 == 27
    assert 155 + 86 + 83 == 242 - 2 + 76 + 4 * 2 and 120 + 54 == 174
    assert 46 + 40 == 86 and 7 + 12 == 19 and 19 + 10 == 29
    assert 29 - 12 == 17
    # Both interpretations of pair counts allow nonnegative disjoint cells.
    for subtract, union in ((4, 101), (0, 89)):
        ln, lb, nb = 10 - subtract, 5 - subtract, 5 - subtract
        parts = [60 - ln - lb - 4, 29 - ln - nb - 4, 28 - lb - nb - 4, ln, lb, nb, 4]
        assert min(parts) >= 0 and sum(parts) == union
    assert round(wald(0.4, 0.15, 1.04), 4) == 0.0636
    assert wald(5.15, 2.27, 11.67) < 0.01 and wald(3.48, 1.62, 7.49) < 0.01
    limits = [
        wald(r, l, h)
        for r in (0.395, 0.405)
        for l in (0.145, 0.155)
        for h in (1.035, 1.045)
    ]
    assert 0.055 < min(limits) < max(limits) < 0.073
    cites = read("citations.csv")
    assert len(cites) == len({(r["source_pmid"], r["citing_doi"]) for r in cites}) == 29
    assert sum(r["route"] == "PubMed" for r in cites) == 13
    return rows, t


def archive(raw, rows, t):
    import fitz
    from lxml import etree
    from PIL import Image

    for k, v in json.loads((here / "sources.json").read_text())["items"].items():
        if "sha256" in v:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k

    def plain(r):
        return " ".join("".join(r.itertext()).split())

    for suffix, source in (("", "22326461"), ("2", "25501082")):
        cites = [r for r in read("citations.csv") if r["source_pmid"] == source]
        pm = json.loads((raw / ("links" + suffix)).read_text())["linksets"][0][
            "linksetdbs"
        ][0]["links"]
        assert [r["citing_pmid"] for r in cites if r["route"] == "PubMed"] == pm
        oc = json.loads((raw / ("oc" + suffix)).read_text())
        dois = {
            w[4:].lower()
            for rec in oc
            for w in rec["citing"].split()
            if w.startswith("doi:")
        }
        prior = {r["citing_doi"] for r in cites if r["route"] == "PubMed"}
        assert {r["citing_doi"] for r in cites} == prior | dois
    doc = etree.parse(str(raw / "PMC3306458"))
    tbl = doc.findall(".//table-wrap")
    for i, table in enumerate(tbl):
        mat = [
            [plain(x) for x in r]
            for r in table.findall(".//tr")
            if plain(r[0]).isdigit()
        ]
        assert len(mat) == [7, 6][i]
        assert sum(int(r[1]) for r in mat) == [457, 398][i]
        assert sum(r[2] == "M" for r in mat) == [4, 1][i]
        assert (
            Counter(r[4] for r in mat)
            == [
                {
                    "elbow": 1,
                    "buttock": 1,
                    "back": 1,
                    "knee": 1,
                    "thigh": 2,
                    "lower leg": 1,
                },
                {"thigh": 5, "buttock": 1},
            ][i]
        )
        for row in mat:
            assert list(rows[int(row[0]) - 1].values()) == [
                row[0],
                row[3],
                row[5],
                row[6],
            ] + (row[7:] + ["node"] if i == 0 else ["", "", row[7]])
    body = plain(doc.find(".//body"))
    for q in [
        "3 male and 4 female",
        "1 of 6 primary tumors",
        "only one of seven cases",
        "1 extraskeletal myxoid chondrosarcoma",
        "1 myxoid-type extraskeletal myxoid chondrosarcoma",
    ]:
        assert q in body, q
    for p in "ef":
        assert Image.open(raw / f"nihms355105f1{p}.jpg").size == (1050, 862)
    for p in ["002", "003"]:
        Image.open(raw / f"medi-93-e225-g{p}.jpg").verify()
    follow = etree.parse(str(raw / "PMC4602787"))
    text = plain(follow.find(".//body"))
    for q in [
        "excluded 48 patients",
        "intermediate tumors (58 cases)",
        "3 or 3 locations",
        "pre-treatment (12 cases)",
        "log-rank tests",
    ]:
        assert q in text, q
    pdf = fitz.open(raw / "PMC4602787.pdf")

    def page(i):
        return " ".join(unicodedata.normalize("NFKC", pdf[i].get_text()).split())

    one = (
        page(2)
        .split("TABLE 1. The Pathological Diagnosis of the Tumors ")[1]
        .split(" Total 242")[0]
    )
    assert [int(x) for x in one.split() if x.isdigit()] == t
    assert "Extraskeletal myxoid chondrosarcoma 8" in one
    assert "Chondrosarcoma 19 0" in page(3)
    assert "Bone 83 5 0.40 (0.15–1.04) 0.60" in page(3)
    assert "1.75–12%" in plain(etree.parse(str(raw / "PMC6930751")).find(".//body"))
    assert not json.loads((raw / "updates").read_text())["message"]["total-results"]
    assert not json.loads((raw / "updatecites").read_text())["message"]["total-results"]
    print("Archived source checks passed.")


if __name__ == "__main__":
    data = validate()
    print("13 tissue rows, 21 diagnostic categories and 29 ledger rows checked.")
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]), *data)
