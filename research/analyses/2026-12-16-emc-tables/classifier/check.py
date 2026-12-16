"""Arithmetic checks for one archived report. Only the optional second mode needs raw files."""

import csv
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOI = "10.1097/PAS.0000000000002138"
LABEL = "extraskeletal myxoid chondrosarcoma"
KEY = "PMC10842611.319"


def clean(el):
    return " ".join("".join(el.itertext()).split())


def extract(path):
    article = ET.parse(path)
    assert clean(article.find('.//article-id[@pub-id-type="doi"]')) == DOI
    tables = {e.get("id"): e for e in article.iter("table-wrap")}
    first, second, third = (tables[k].findall(".//tr") for k in ["T1", "T2", "T3"])
    assert [clean(c).lower() for c in first[28]] == [LABEL, "emcs"]
    assert sum(not clean(tr[0]).startswith("control") for tr in first[1:]) == 62
    assert LABEL in clean(second[14][0]).lower()
    assert [
        tables[k].get("id") for k in tables if LABEL in clean(tables[k]).lower()
    ] == ["T1", "T2"]
    assert [
        int(x) for x in re.findall(r"\b\d+\b", clean(article.find('.//p[@id="P10"]')))
    ] == [619, 399, 2, 142, 74, 4]
    assert re.findall(r"\d+", clean(article.find('.//p[@id="P55"]'))) == ["390"]
    assert len(tables["T2"].findall(".//thead//underline")) == 2
    assert clean(article.find('.//p[@id="P508"]/underline')) == ">"
    for j, tr in enumerate(second[1:], 2):
        name = clean(tr[0])
        n = int(re.search(r"(\d+)\)", name)[1])  # r10 lacks an opening parenthesis.
        vals = [re.findall(r"\d+", clean(c)) for c in tr[1:]]
        assert all(len(x) <= 1 for x in vals)
        yield ["2", j, n, name.count("&"), *(x[0] if x else "" for x in vals)]
    for j, tr in enumerate(third[1:], 2):
        yield ["3", j, clean(tr[1]), "", "", "", "", "", clean(tr[2]), clean(tr[3])]


def serialized(path):
    for row in extract(path):
        yield [str(x) for x in row] + [""] * (10 - len(row))


def rounded(num, den, reported):
    # Allow either direction at a half-point.
    return den > 0 and abs(200 * num - 2 * reported * den) <= den


def possible(n, pct):
    return [x for x in range(n + 1) if rounded(x, n, pct)]


def predicted(tp, pct, bound):
    return [m for m in range(max(tp, 1), bound + 1) if rounded(tp, m, pct)]


def verify_sources(directory, data, sources):
    for src in sources["routes"]:
        if src["file"]:
            content = (directory / src["file"]).read_bytes()
            assert hashlib.sha256(content).hexdigest() == src["sha256"], src["file"]
    assert data == list(serialized(directory / KEY))
    pmid = ET.parse(directory / "pubmedlinks.xml")
    assert pmid.findtext(".//MedlineCitation/PMID") == "37921028"
    assert not pmid.findall(".//CommentsCorrections")
    assert not json.loads((directory / "cross_up.json").read_text())["message"]["items"]
    citing = ET.parse(directory / "PMC11577672.xml")
    assert "37921028" in clean(citing.find('.//ref[@id="CR38"]'))
    assert citing.findall('.//xref[@rid="CR38"]')
    assert not json.loads((directory / "pmcmeta.json").read_text())["is_retracted"]
    assert json.loads((directory / "title.json").read_text())["hitCount"] == 1


def main():
    with (HERE / "inputs.csv").open() as f:
        data = list(csv.reader(f))[1:]
    sources = json.loads((HERE / "sources.json").read_text())
    if len(sys.argv) == 2:
        verify_sources(Path(sys.argv[1]), data, sources)
    else:
        assert len(sys.argv) == 1
    with (HERE / "checks.csv").open() as f:
        ledger = list(csv.DictReader(f))
    assert len(ledger) == len({x["id"] for x in ledger}) > 0
    for check in ledger:
        assert check["id"].startswith("classifier-") and check["report"] in {
            w["doi"] for w in sources["works"]
        }
        assert all(check.values())
    t2 = {
        int(r[1]): [int(v) if v else None for v in r[2:8]] for r in data if r[0] == "2"
    }
    t3 = {int(r[1]): [int(v) for v in r[8:]] for r in data if r[0] == "3"}
    assert list(t2) == list(range(2, 45)) and list(t3) == list(range(2, 39))
    total = sum(x[0] for x in t2.values())
    marks = sum(x[1] for x in t2.values())
    assert (total, marks) == (390, 10) and 399 + 142 + 74 + 4 == 619
    assert total + 142 + 74 + 4 == 610 and total + marks != 399
    assert t2[15] == [6, 0, 83, 83, 100, 100]
    for sens, ppv in zip(t2[15][2:4], t2[15][4:6]):
        assert possible(6, sens) == [5] and predicted(5, ppv, 619) == [5]
    assert not predicted(0, 100, 619)
    print("T2 rows", total, "Results", 399, "gap", 399 - total)
    print("EMC implied 5/6 at each threshold, PPV 5/5. No observed TN count.")
    no_sens, no_ppv = [], []
    for i, (n, _, h, a, p, q) in t2.items():
        for label, sens, ppv in [("H", h, p), ("A", a, q)]:
            hits = possible(n, sens)
            if not hits:
                no_sens.append((i, label))
            elif i not in (24, 25) and not any(predicted(k, ppv, 619) for k in hits):
                no_ppv.append((i, label))
    print("Infeasible sensitivities", no_sens)
    print("Infeasible PPV conditional on feasible sensitivity", no_ppv)
    assert no_sens == [(22, "A"), (23, "A"), (25, "A")]
    assert no_ppv == [
        (9, "H"),
        (9, "A"),
        (27, "A"),
        (29, "A"),
        (31, "H"),
        (31, "A"),
        (40, "H"),
        (42, "H"),
        (42, "A"),
    ]
    assert possible(8, 13) == [1] and possible(8, 65) == []
    assert possible(9, 67) == [6] and possible(9, 63) == []
    assert t2[23][2] > t2[23][3]
    assert t2[30][3:] == [22, 0, 0] and possible(9, 22) == [2]
    assert min(predicted(2, 0, 619)) == 400
    assert (
        sum(min(possible(row[0], row[3]) or [0]) for i, row in t2.items() if i != 30)
        == 249
    )
    assert 249 + 400 > 619
    assert sum(t3[i][0] for i in range(4, 38)) == t3[38][0] == 76
    assert sum(t3[i][1] for i in range(4, 38)) == 33 and t3[38][1] == 34
    assert t2[43][2:] == [55, 75, 59, 45]
    assert possible(55, 55) == [30] and possible(55, 75) == [41] and t3[2] == [41, 30]
    assert predicted(30, 59, 619) == [51] and predicted(41, 45, 619) == [91, 92]
    print("T3 predicted positives under alternative row groupings")
    for include_unclassified in [True, False]:
        for include_superficial in [True, False]:
            selected = [
                i
                for i in range(2, 38)
                if (include_unclassified or i != 37) and (include_superficial or i != 3)
            ]
            any_n, high_n = [sum(t3[i][j] for i in selected) for j in range(2)]
            print(include_unclassified, include_superficial, any_n, high_n)
            assert not rounded(30, high_n, 59) and not rounded(41, any_n, 45)
    print("Verified", len(ledger), "checks")


if __name__ == "__main__":
    main()
