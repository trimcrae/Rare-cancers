"""Reconcile extracted counts. Optional receipt directory enables article checks."""

import csv
import hashlib
import json
import re
import statistics as st
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
SOURCES = json.loads((BASE / "sources.json").read_text())
PM = SOURCES["identifiers"]
V, L, S, A, B = ["29924341", "32997853", "32646614", "34715942", "31049020"]


def read(name):
    with (BASE / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def verify():
    checks = read("checks")
    coverage = read("coverage")
    assert len(checks) == 62
    assert [c["id"] for c in checks] == [f"velz-{i:02}" for i in range(1, 63)]
    assert {c["status"] for c in checks} == {
        "compatible",
        "conditional",
        "unresolved",
        "conflict_as_printed",
    }
    assert {c["stream"] for c in checks} == {
        "primary",
        "secondary",
        "downstream",
        "mixed_context",
    }
    papers = [V, L, S, A, B]
    assert {c["report"] for c in checks} == {PM[m]["doi"] for m in papers}
    assert {c["record"] for c in coverage} == {"PMID:" + m for m in papers}
    for m in papers:
        assert {c["area"] for c in coverage if c["record"] == "PMID:" + m} == {
            "text",
            "results",
            "figures",
            "tables",
            "supplements",
            "linked sources",
        }
    assert {c["outcome"] for c in coverage} == {
        "Checked",
        "Unresolved",
        "Not applicable",
    }
    assert all(all(r.values()) and None not in r for r in checks + coverage)
    for row in read("passages") + read("boundaries"):
        assert row.get("citing", row.get("record")).split(":")[1] in PM
    prior = read("history")
    assert len({r["linked"] for r in prior}) == len(prior) == 13
    assert sum(bool(r["shi"] and r["wang"]) for r in prior) == 12
    assert [r["linked"] for r in prior if int(r["reference"]) in (28, 29)] == [
        "PMID:1513440",
        "PMID:8310804",
    ]
    assert all(r["source"] == PM[r["linked"][5:]]["pubmed_url"] for r in prior)
    assert len(read("passages")) == 23
    assert all(
        v["url"].startswith("https://") and v["checked"]
        for v in SOURCES["items"].values()
    )
    assert tuple(round(100 * n / d) for n, d in [(4, 24), (28, 31), (11, 23)]) == (
        17,
        90,
        48,
    )
    assert 184 == 15 * 12 + 4 and 4.5 + 6 == 10.5
    assert 5940 / 180 == 33 and 1200 / 400 == 3
    assert 16 + 7 + 1 + 2 == 26


def counts():
    def data(m, i):
        return [r for r in read("counts") if r["pmid"] == m and r["table"] == str(i)]

    cases, review = data(L, 1), data(L, 2)
    assert st.median(int(r["age"]) for r in cases) == 17
    assert st.median(int(r["months"]) for r in cases if r["months"].isdigit()) == 29.5
    assert Counter(r["outcome"] for r in cases) == {"NED": 2, "AWD": 2, "Unknown": 1}
    totals = Counter()
    for r in review:
        totals[r["partner"]] += int(r["n"])
    assert (
        totals == {"CREB1": 53, "CREM": 24, "PLAGL1": 2, "PATZ1": 30, "WT1": 14}
        and sum(totals.values()) == 123
    )
    assert sum("present study" in r["key"] for r in review) == 5
    cre = [r for r in review if r["partner"] in ["CREB1", "CREM"]]
    brain = [r for r in cre if r["site"] == "CNS"]
    assert Counter(r["outcome"] for r in brain) == {"N/A": 5, "NED": 5, "AWD": 4}
    assert Counter(r["outcome"] for r in brain if "present study" not in r["key"]) == {
        "N/A": 5,
        "NED": 4,
        "AWD": 3,
    }
    assert {
        (r["key"], r["months"], r["outcome"]) for r in brain if r["age"] == "17"
    } == {("(82)", "36", "AWD"), ("Case 1, present study", "2", "NED")}

    def outcomes(extra):
        total = Counter()
        for r in cre:
            if not (r["site"].startswith("Soft tissue") or r["site"] in extra):
                continue
            if int(r["n"]) > 1:
                assert (
                    r["outcome"] == "15 NED 2 AWD 14 unknown"
                    and int(r["n"]) == 15 + 2 + 14
                )
                total.update({"NED": 15, "AWD": 2})
            elif r["outcome"] != "N/A":
                total[r["outcome"]] += 1
        return total

    assert outcomes([]) == {"NED": 22, "AWD": 3, "DOD": 1}
    assert outcomes(["Mediastinum", "Pulmonary artery", "Pleural cavity"]) == {
        "NED": 24,
        "AWD": 4,
        "DOD": 1,
    }
    lit = data(B, 1)
    assert sum(int(r["n"]) for r in lit) == 32
    clinical = lit[:18]
    assert Counter(r["sex"] for r in clinical) == {"M": 13, "F": 4, "ND": 1}
    ages = [float(r["age"]) for r in clinical if r["age"] != "ND"]
    assert (sum(ages), st.mean(ages), st.median(ages), sum(a < 18 for a in ages)) == (
        535.5,
        31.5,
        30,
        3,
    )
    assert sum(r["site"].startswith("Femur") for r in clinical) == 7
    times = [int(r["months"]) for r in clinical if r["months"]]
    assert (len(times), sum(times), min(times), max(times), round(st.mean(times))) == (
        9,
        467,
        8,
        132,
        52,
    )
    assert sum(r["outcome"] == "ANED" and bool(r["months"]) for r in clinical) == 8
    assert [r["age"] for r in data(B, 3)] == ["15", "33.3", "49", "43.3", "12"]


def norm(n):
    return " ".join("".join(n.itertext()).split())


def expand(tab):
    matrix = {}
    for i, row in enumerate(tab.findall(".//tr")):
        j = 0
        for cell in row:
            while (i, j) in matrix:
                j += 1
            for a in range(int(cell.get("rowspan", 1))):
                for b in range(int(cell.get("colspan", 1))):
                    matrix[i + a, j + b] = norm(cell)
    return [
        [matrix[i, c] for c in range(1 + max(j for x, j in matrix if x == i))]
        for i in range(1 + max(x for x, _ in matrix))
    ]


def replay(raw):
    items = SOURCES["items"]
    for k, v in items.items():
        if "sha256" in v:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k

    def js(k):
        return json.loads((raw / k).read_bytes())

    def xml(k):
        return ET.parse(raw / k)

    for m in [V, L, S, A, B]:
        assert js("up" + m)["message"]["total-results"] == 0
    assert {q["id"] for q in js("ep" + V)["citationList"]["citation"]} == {
        q["citing"][5:] for q in read("passages")
    }
    assert {q.text for q in xml("citedvelz").findall(".//Link/Id")} == {
        q["citing"][5:] for q in read("passages") if "PubMed" in q["index"]
    }
    pdf = subprocess.check_output(
        ["pdftotext", "-layout", str(raw / "velzpdf"), "-"]
    ).decode()
    for token in [
        "Salcman (1992) (28)",
        "Sato (1993) (29)",
        "Dulou (2012) (10)",
        "70/m",
        "14/M",
        "22q11",
        "ESWR1-NR4AR",
        "63 Gy",
        "28. Matsukuma",
        "29. Agaimy",
    ]:
        assert token in pdf, token
    assert pdf.count("ESWR1-CREB1") == 4
    assert len(re.findall("Loss +Monosomy +Negative +Negative +Negative", pdf)) == 2
    assert re.search("Nuclear +Disomy +Positive +Negative +EWSR1-CREB1", pdf)
    for n, m in [(28, "23252871"), (29, "29363919")]:
        v = js("cr29924341")["message"]["reference"][n - 1]
        assert (
            v["DOI"].lower() == PM[m]["doi"]
            and "pulmonary myxoid" in v["article-title"].lower()
        )
    tables = {}
    for m, k, nf, nt, ns in [
        (L, "PMC8018079", 3, 2, 6),
        (B, "PMC6458862", 4, 3, 0),
        (A, "PMC8555238", 3, 0, 0),
        (S, "PMC7993547", 5, 2, 0),
    ]:
        article = xml(k)
        assert (
            article.findtext('.//article-id[@pub-id-type="doi"]').lower()
            == PM[m]["doi"]
        )
        assert [
            len(article.findall(".//" + tag))
            for tag in ["fig", "table-wrap", "supplementary-material"]
        ] == [nf, nt, ns]
        if m in [L, B]:
            for i, t in enumerate(article.findall(".//table-wrap"), 1):
                tables[m, str(i)] = expand(t)
    for r in read("counts"):
        m, i = r["pmid"], r["table"]
        x = tables[m, i][int(r["body_row"])]
        if m == L:
            if i == "1":
                assert x[1:4] == [r["sex"], r["age"], r["site"]] and x[7:] == [
                    r["months"],
                    r["outcome"],
                ]
            else:
                assert x[0].split()[0] == r["partner"] and [x[1], x[3], x[4], x[8]] == [
                    r["site"],
                    r["age"],
                    r["sex"],
                    r["key"],
                ]
                if r["n"] == "31":
                    assert re.findall(r"\d+", x[7]) == ["15", "2", "14"]
                else:
                    assert x[7] == r["outcome"] + (
                        " (" + r["months"] + ")" if r["months"] else ""
                    )
        else:
            assert [x[0], x[2], x[3], x[4]] == [r["key"], r["age"], r["sex"], r["site"]]
            if r["months"]:
                a, u = re.findall(r"(\d+(?:\.\d+)?) (mo|y)\b", x[6])[-1]
                assert float(a) * (12 if u == "y" else 1) == int(r["months"])
    assert "Extraskeletal myxoid chondrosarcoma" in tables[L, "2"][7]
    assert (
        "10.5 y lung" in tables[B, "1"][19][6] and "8.5 y-lung" in tables[B, "2"][1][6]
    )
    assert "all eight" in norm(
        xml("PMC8018079").getroot()
    ) and "14 males and 4 females" in norm(xml("PMC6458862").getroot())
    assert "184 months" in norm(xml("PMC8555238").getroot())
    assert all(
        k in (raw / "hgncTAF15").read_text() for k in ["TAF2N", "RBP56", "TAF15"]
    )
    assert "22q12.2" in (raw / "hgnc").read_text()
    kao = expand(xml("PMC5350023").find(".//table-wrap"))[-1]
    assert kao[1] == "12/M" and kao[-3:] == ["D+", "-", "EWSR1-ATF1"]
    bale = " ".join(re.sub("<[^>]+>", " ", (raw / "balehtml").read_text()).split())
    assert "2 14 F Headache" in bale
    with zipfile.ZipFile(raw / "aux1") as f:
        text = norm(ET.fromstring(f.read("word/document.xml")))
        assert all(k in text for k in ["PATZ1", "Negative", "21 base pair"])
    print("Verified receipt hashes, source assertions and table extraction.")


if __name__ == "__main__":
    verify()
    counts()
    if len(sys.argv) == 2:
        replay(Path(sys.argv[1]))
    print(
        "62 checks, five reports, 13 historical links and 23 forward citations checked."
    )
