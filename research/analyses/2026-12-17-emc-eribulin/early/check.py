"""Numerical and source checks for the interim survey and C-CAT comparison."""

import csv
import hashlib
import json
import math
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from xml.etree import ElementTree as E
from zipfile import ZipFile

here = Path(__file__).resolve().parent


def read(name):
    with (here / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


def pct(n, d, k=1):
    return (Decimal(100 * n) / d).quantize(
        Decimal(1).scaleb(-k), rounding=ROUND_HALF_UP
    )


def fisher(a, b, c, d):
    # Two-sided exact conditional probability, including probability ties
    def weight(i):
        return math.comb(a + b, i) * math.comb(c + d, a + c - i)

    weights = [weight(i) for i in range(min(a + b, a + c) + 1)]
    den = math.comb(a + b + c + d, a + c)
    assert sum(weights) == den
    return sum(v for v in weights if v <= weight(a)) / den


def checks():
    items = read("checks")
    assert len({x["id"] for x in items}) == len(items)
    assert {x["report"] for x in items} == {"10.1093/jjco/hyz096", "10.1111/cas.16050"}
    assert {x["record"] for x in read("exclusions")} == {
        "PMID:28173193",
        "PMID:35444542",
    }
    assert {x["area"] for x in read("coverage") if x["record"] == "PMID:31365116"} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
    assert len({x["record"] for x in read("passages")}) == 14
    # Survey safety and clinical comparisons
    assert [math.ceil(math.log(0.05) / math.log(1 - p)) for p in (0.02, 1 / 51)] == [
        149,
        152,
    ]
    assert [round(100 * (1 - (1 - p) ** 160), 2) for p in (0.02, 1 / 51)] == [
        96.05,
        95.79,
    ]
    assert sum((100, 114, 28, 12, 1)) == sum((18, 81, 74, 45, 22, 12, 3)) == 255
    assert pct(81 + 74 + 45 + 22 + 12, 255) == Decimal("91.8")
    assert sum(pct(i, 255) for i in (74, 45, 22, 12)) == Decimal("59.9")
    assert [pct(n, 226) for n in [17, 17 + 78, 17 + 23]] == list(
        map(Decimal, ["7.5", "42.0", "17.7"])
    )
    assert [pct(n, 97) for n in [10, 10 + 21, 10 + 6]] == list(
        map(Decimal, ["10.3", "32.0", "16.5"])
    )
    assert sum((10, 21, 62, 4)) == 97 and pct(4, 11) == Decimal("36.4")
    assert all(pct(i, 11) != Decimal("34.6") for i in range(12))
    assert [pct(n, 255) for n in [211, 174, 42, 27, 55, 4]] == list(
        map(Decimal, ["82.7", "68.2", "16.5", "10.6", "21.6", "1.6"])
    )
    assert all(pct(i, 255) != Decimal("1.8") for i in range(256))
    for n in (134, 147, 32):
        assert pct(n, 255, 2).quantize(Decimal(".1"), rounding=ROUND_HALF_UP) == pct(
            n, 255
        ) + Decimal(".1")
    assert 55 * 2 < min(134, 149)
    # C-CAT
    assert 1784 - 23 == 835 + 924 + 2 == 1761
    assert [
        pct(n, d, 0) for n, d in ((1, 19), (12, 47), (14, 48), (9, 123), (17, 122))
    ] == [5, 26, 29, 7, 14]
    assert round(fisher(9, 114, 17, 105), 3) == 0.101
    assert 182 - sum([3, 18, 25, 61]) == 89 - 14 == 75
    assert [n for n in (179, 180, 181) if (n >= 180) != (n > 180)] == [180]
    q = read("pathways")
    rates = {}
    totals = {
        "Doxorubicin": (478, 141),
        "Trabectedin": (129, 26),
        "Eribulin": (245, 54),
        "Pazopanib": (219, 54),
    }
    assert len(q) == len({(v["pathway"], v["treatment"]) for v in q}) == 40
    for row in q:
        a, b, c, d = [
            int(row[k])
            for k in ("effect_with", "other_with", "effect_without", "other_without")
        ]
        assert (a + b + c + d, a + c) == totals[row["treatment"]]
        p = fisher(a, b, c, d)
        v = row["printed_p"]
        assert p < 0.001 if v == "<0.001" else abs(float(v) - p) < 0.005
        assert abs(float(row["fisher_p"]) - p) < 5.1e-10
        rates[int(row["row"])] = (p, a, b, c, d)
    assert sum(v[0] < 0.05 for v in rates.values()) == 6
    assert min(v[0] for k, v in rates.items() if k >= 15) > 0.05 / 30
    p, a, b, c, d = rates[31]
    assert (a, b, c, d) == (3, 28, 51, 137)
    assert pct(a, a + b, 2) == Decimal("9.68") and pct(c, c + d, 2) == Decimal("27.13")
    assert round(a * d / (b * c), 3) == 0.288 and round(p, 5) == 0.04228
    assert all(pct(i, a + b, 0) != 7 for i in range(a + b + 1))
    assert [round(rates[i][0], 5) for i in (19, 16, 34)] == [0.05474, 0.03806, 0.04234]


def t(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def getrows(table):
    return [[t(v) for v in r] for r in table.findall(".//tr")]


def verify(raw):
    import pymupdf
    from openpyxl import load_workbook

    def get(key):
        return json.loads((raw / key).read_text())

    def xml(key):
        return E.parse(raw / key)

    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if "sha256" in r:
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    for name in ["6886464c", "cr35444542b", "cr28173193", "cr38115234"]:
        assert get(name)["message"]["total-results"] == 0
    assert len(xml("6886464list").findall(".//{*}Key")) == 5
    survey = xml("PMC6886464")
    assert not survey.findall(".//supplementary-material")
    assert len(survey.findall(".//fig")) == 1 and len(survey.findall(".//ref")) == 48
    assert "34.6%" in t(survey.find("body")) and "1.8%" in t(survey.find("body"))
    pdf = pymupdf.open(raw / "6886464pdf", filetype="pdf")
    s = "".join("".join(p.get_text().split()) for p in pdf)
    assert len(pdf) == 9 and all(
        x in s for x in ("34.6%", "36.4", "1.8%", "52.6%", "52.5")
    )
    a, b, c, d = [getrows(table) for table in survey.findall(".//table-wrap")]

    def pair(v):
        m = re.match(r"^(\d+) \(([0-9.]+)\)$", v)
        return (int(m[1]), Decimal(m[2])) if m else None

    for r in a:
        if len(r) == 2 and pair(r[1]):
            assert pct(pair(r[1])[0], 255) == pair(r[1])[1]
    assert [int(r[1].split()[0]) for r in a[29:36]] == [18, 81, 74, 45, 22, 12, 3]
    results = {}
    for i, r in enumerate(b[2:], 2):
        ns = list(map(int, [r[1]] + r[3:10]))
        h, n, cr, pr, sd, longsd, pd, ne = ns
        assert n == cr + pr + sd + pd + ne and longsd <= sd and n <= h
        if r[2]:
            assert pct(h, 255) == Decimal(r[2].strip("()"))
        for v, u in zip(r[10:], [cr + pr, cr + pr + sd, cr + pr + longsd], strict=True):
            if 14 <= i <= 22:
                assert not v
            else:
                assert pct(u, n) == Decimal(v)
        results[i] = ns
    for total, rows in (
        (2, [23, 24]),
        (4, range(5, 10)),
        (23, [3, 4]),
        (24, range(10, 23)),
    ):
        assert results[total] == [sum(results[j][i] for j in rows) for i in range(8)]
    assert results[6] == [12, 11, 0, 2, 5, 2, 3, 1]
    assert results[24] == [112, 97, 0, 10, 21, 6, 62, 4]
    indirect = []
    for r in c[2:]:
        for v in r[1:]:
            if v:
                n, z = pair(v)
                if z != pct(n, 255):
                    indirect.append(n)
        if r[1] and r[2]:
            assert pair(r[2])[0] <= pair(r[1])[0]
    assert sorted(indirect) == [32, 147]
    for r in d[1:7]:
        n, cr, pr, sd, pd, ne, orr, dcr = map(int, r[-11:-3])
        assert (
            cr + pr + sd + pd + ne == n
            and pct(cr + pr, n, 0) == orr
            and pct(cr + pr + sd, n, 0) == dcr
        )

    def measure(key, idx):
        a = get(key)["resultsSection"]["outcomeMeasuresModule"]["outcomeMeasures"][idx]
        return [
            float(v["value"]) for v in a["classes"][0]["categories"][0]["measurements"]
        ]

    assert measure("EORTC", 0) == [46.9, 31.6, 21.1, 19.2]
    assert measure("EORTC", 2) == [3.1, 5.3, 5.3, 3.8]
    assert measure("EORTC", 3) == [59.4, 57.9, 47.4, 46.2]
    assert [measure("sarcoma3", i)[0] for i in range(3)] == [13.5, 2.6, 33.3]
    assert "One fatal cardiac failure" in t(xml("PMC5943671").find("body"))
    events = get("phase14")["resultsSection"]["adverseEventsModule"]["seriousEvents"]
    assert [
        r["stats"][0]["numAffected"] for r in events if r["term"] == "Cardiac failure"
    ] == [1]

    def drugs(k):
        return " ".join(
            v["name"].lower()
            for v in get(k)["protocolSection"]["armsInterventionsModule"][
                "interventions"
            ]
        )

    assert "atezolizumab" in drugs("NCT02609984") and "atezolizumab" not in drugs(
        "NCT02387125"
    )
    citing = get("6886464citing")["linksets"][0]["linksetdbs"][0]["links"]
    assert set(citing) == {r["record"].split(":")[1] for r in read("passages")}
    assert "5 out of 72" in t(xml("PMC9014307").find("body"))
    assert len(xml("PMC5943671_list").findall(".//{*}Key")) == 11
    assert all(len(ZipFile(raw / f"PMC5943671_{i}").namelist()) == 1 for i in (4, 5, 6))
    # C-CAT companion, from the publisher supplements and the analysis archive
    cg = xml("PMC10859616")
    a, b, c, d = map(getrows, cg.findall(".//table-wrap"))
    for g, expect in zip((a, b, c), [(19, 1), (47, 12), (48, 14)], strict=True):
        r = next(v for v in g if v[0] == "Other sarcoma")
        assert (int(r[1]), sum(map(int, r[2:5]))) == expect
    assert next(v for v in d if v[0] == "Other sarcoma")[1:] == [
        "◎ (DCR 26%)",
        "",
        "◎ (DCR 29%)",
    ]
    assert [int(r[2]) + int(r[3]) for r in b[-3:-1]] == [9, 17]
    assert [int(i) for i in c[-2][1:7]] == [182, 3, 18, 25, 74, 61]
    marker = next(r for r in d if "MDM2" in r[0])
    assert "2.1" in marker[3] and "Not recommended" in marker[2]
    results = next(
        t(p)
        for p in cg.findall(".//body//p")
        if t(p).startswith("For pazopanib, the DCR was highest")
    )
    assert all(q in results for q in ("PIK3CA", "cluster (#2)", "2.1", "7%", "0.04"))
    assert "180 days" in t(cg.find("body"))
    assert "grade 3" in t(survey.find("body"))
    assert "occurrence of heart failure has not been reported" in t(survey.find("body"))
    assert "attributed to prior doxorubicin" in t(xml("PMC5943671").find("body"))
    assert not xml("PMC9014307").findall(".//supplementary-material")
    assert "chondrosarcoma" in t(xml("PMC9014307").find("body"))
    assert "chondrosarcoma" in t(xml("PMC5943671").find("body"))
    assert len(xml("PMC9014307_list").findall(".//{*}Key")) == 5
    doc = pymupdf.open(raw / "cgpdf", filetype="pdf")
    assert "MDM2" in doc[10].get_text() and "2.1" in doc[10].get_text()

    def sheet(k):
        with (raw / k).open("rb") as f:
            return list(load_workbook(f, data_only=True).active.values)

    s = sheet("PMC10859616_9")
    assert s[19] == ("Extraskeletal myxoid chondrosarcoma", 4)
    assert len(s[3:57]) == 54 and sum(v[1] for v in s[3:57]) == s[57][1] == 1761
    for r, q in zip(sheet("PMC10859616_10")[4:44], read("pathways"), strict=True):
        assert list(map(str, r[:6])) + [str(r[7])] == list(q.values())[1:8]
    tree = get("code")
    assert (
        not tree["truncated"]
        and tree["sha"] == "9e5488ab06fdf68f6e32f22f13223b1df85e10d3"
    )
    assert get("commit")["sha"] == tree["sha"]
    assert tree["tree"][1]["path"] == "ccat_survival_20230828.Rmd"
    code = (raw / "repo1").read_text().splitlines()
    assert "Docetaxel" in code[162] and "LongSD_days = 180" in code[303]
    assert (
        "duration > LongSD_days" in code[5942]
        and "Drug_length > LongSD_days" in code[27815]
    )
    assert "Other_sarcoma" in code[2939]
    print(
        "Verified interim XML tables, registry outcomes, linked reports, C-CAT supplements and public code."
    )


if __name__ == "__main__":
    checks()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    print(
        "Survey and C-CAT arithmetic verified. Independent human verification pending."
    )
