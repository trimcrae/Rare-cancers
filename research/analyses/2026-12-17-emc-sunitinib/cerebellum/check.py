"""Offline checks. Optional first argument is a directory of public source bytes."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
Z, E, P, H, S, I, A = REPORTS = (
    "29381948",
    "29390404",
    "23115670",
    "34725988",
    "34567242",
    "12692436",
    "29492125",
)
PMC = dict(
    zip(
        REPORTS,
        [
            "PMC5708947",
            "PMC5815816",
            "PMC3483328",
            "PMC8561226",
            "PMC8426030",
            "PMC3055022",
            "PMC5820899",
        ],
        strict=True,
    )
)
BOOK = json.loads((HERE / "sources.json").read_text(encoding="utf8"))
IDS = BOOK["identifiers"]
RAW = BOOK["items"]


def rows(name):
    with (HERE / (name + ".csv")).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def exact_one(n):
    # Equal-tailed Clopper-Pearson interval in percent for exactly one event.
    lo, hi = 0.0, 1.0
    for _ in range(75):
        p = (lo + hi) / 2
        if (1 - p) ** n + n * p * (1 - p) ** (n - 1) > 0.025:
            lo = p
        else:
            hi = p
    return round(100 * (1 - 0.975 ** (1 / n)), 1), round(100 * hi, 1)


def offline():
    checks = rows("checks")
    assert [r["id"] for r in checks] == [f"cerebellum-{n:02}" for n in range(1, 61)]
    assert {r["report"] for r in checks} == {"pmid:" + p for p in REPORTS}
    assert {r["report"] for r in checks if r["status"] == "publicly_corrected"} == {
        "pmid:" + E
    }
    coverage = rows("coverage")
    assert len(coverage) == 54
    assert {r["outcome"] for r in coverage} == {
        "Checked",
        "Unresolved",
        "Not applicable",
    }
    for p in REPORTS:
        areas = {r["area"] for r in coverage if r["record"] == "PMID:" + p}
        assert areas == {
            "text",
            "tables",
            "figures",
            "supplements",
            "results",
            "linked sources",
        }
    assert all(all(r.values()) for r in coverage + checks)
    cases = rows("cases")
    assert len({r["source"] for r in cases}) == len(cases) == 19
    for col, n in zip(
        ("Im_2", "Park_1", "Zhang_1", "Hong_1", "Selvaraj_1"),
        (5, 8, 13, 14, 18),
        strict=True,
    ):
        assert sorted(int(t[col]) for t in cases if t[col]) == list(range(1, n + 1))
    # Selection by author, table position and age/site. No patient linkage beyond reports.
    assert sum(bool(t["Park_1"]) and bool(t["Zhang_1"]) for t in cases) == 8
    assert all(t["source"] in IDS for t in cases)
    assert 150 * 5 + 200 * 5 * 5 == 5750
    assert 56 / 28 == 50 / 25 == 54 / 27 == 2 and 54 / 30 == 5940 / 100 / 33 == 1.8
    assert round(30.67 + 36.30, 2) == 66.97 and round(39.91 - 33.05, 2) == 6.86
    assert (round(100 / 30, 2), round(100 / 31, 2)) == (3.33, 3.23)
    assert exact_one(30) == (0.1, 17.2) and exact_one(31) == (0.1, 16.7)
    assert round(700 / 45, 2) == 15.56 and 200 / 25 == 8 and round(200 / 39) == 5
    # Im Tables 1–2, grouped rows. Order follows printed cases.
    cranial = (
        ["none", "partial-death", "partial-alive", "total-clear"]
        + ["partial-alive"] * 5
        + ["total-relapse"]
    )
    intracranial = [
        "partial-death",
        "total-clear",
        "total-relapse",
        "partial-death",
        "total-clear",
    ]
    assert Counter(cranial + intracranial) == {
        "none": 1,
        "partial-death": 3,
        "partial-alive": 6,
        "total-clear": 3,
        "total-relapse": 2,
    }
    assert (8 + 3) / 2 == 5.5 and round((8 + 5 * 3) / 6, 2) == 3.83
    # Park Table 1. Sorimachi completed resection on the second operation.
    ct = ["none", "iso-", "enhances", "unspecified", "unspecified", "iso+", "mixed+"]
    assert sum(x.startswith("iso") for x in ct) == 2
    operations = [
        "subtotal",
        "total",
        "partial",
        "total",
        "total",
        "total",
        "partial-total",
        "total",
    ]
    assert (
        operations.count("total") == 5
        and sum("total" in x for x in operations if x != "subtotal") == 6
    )
    passages = rows("passages")
    ep = [r for r in passages if r["index"].startswith("cit")]
    assert len(ep) == 59 and len({r["citing"] for r in ep}) == 34
    assert (
        len(passages) == 69 and sum(r["locator"] != "PubMed record" for r in ep) == 44
    )
    assert all(r["index"] in RAW and r["source"] in RAW for r in passages)
    assert all(r["url"].startswith(("http://", "https://")) for r in RAW.values())
    assert all(
        re.fullmatch("[0-9a-f]{64}", r["sha256"])
        for r in RAW.values()
        if r.get("sha256")
    )
    print(
        "7 report versions, 60 checks, 54 coverage entries, 19 histories, 59 Europe PMC links and 10 notice leads"
    )


def content(node):
    return " ".join("".join(node.itertext()).split())


def table(root, key):
    tab = root.find(".//table-wrap[@id='" + key + "']")
    return [[content(c) for c in t] for t in tab.iter("tr")]


def verify(folder):
    def tree(key):
        return ET.parse(folder / key)

    def data(key):
        return json.loads((folder / key).read_text(encoding="utf8"))

    for k, r in RAW.items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((folder / k).read_bytes()).hexdigest() == r["sha256"]
            ), k
    arts = {}
    for k in {r["file"] for r in IDS.values() if r.get("file")}:
        for r in tree(k).iter("PubmedArticle"):
            arts[r.findtext("./MedlineCitation/PMID")] = r

    def abstract(p):
        return content(arts[p].find(".//Abstract"))

    docs = {p: tree(k) for p, k in PMC.items()}
    refs = [31, 1, 17, 22, 37, 0, 17]
    figs = [3, 0, 2, 4, 3, 0, 3]
    tabs = [2, 0, 1, 2, 1, 0, 0]
    for i, p in enumerate(REPORTS):
        doc = docs[p]
        assert doc.findtext(".//article-id[@pub-id-type='pmid']") == p
        assert (
            data("cro" + p)["message"]["DOI"].lower()
            == doc.findtext(".//article-id[@pub-id-type='doi']").lower()
        )
        assert (
            data(("upd" if RAW.get("upd" + p, {}).get("sha256") else "up2") + p)[
                "message"
            ]["total-results"]
            == 0
        )
        assert [len(list(doc.iter(t))) for t in ("ref", "fig", "table-wrap")] == [
            refs[i],
            figs[i],
            tabs[i],
        ]
        assert not list(doc.iter("supplementary-material"))
        files = {r.text.split("/")[-1] for r in tree("list" + p).findall(".//{*}Key")}
        assert PMC[p] + ".1.pdf" in files and not any(
            "supp" in k.lower() for k in files
        )
        assert (folder / (PMC[p] + ".1.pdf")).read_bytes().startswith(b"%PDF")
        links = [
            x.findtext("PMID")
            for x in arts[p].iter("CommentsCorrections")
            if x.get("RefType", "").startswith("Erratum")
        ]
        assert links == {E: [Z], Z: [E]}.get(p, [])
    assert "430022" in content(docs[E].find(".//body"))
    assert "Qin" == docs[Z].findtext(".//contrib-group/contrib/name/surname")
    assert "synaptophysin S-100 (17%)" in content(docs[Z].find(".//body"))
    assert "synaptophysin S-100 (17%)" in content(tree("PMC11226283").find(".//body"))
    assert "synaptophysin (72%)" in abstract("10955458")
    for p, parts in {
        "16134177": [
            "45 eligible",
            "7 partial responses",
            "15.5%",
            "2.2 months",
            "8.1 months",
        ],
        "10448291": [
            "31 patients",
            "one partial",
            "3.33%",
            "0.1-17.2%",
            "8 weeks",
            "27 weeks",
        ],
        "14584078": [
            "Twenty-five of 26",
            "progression-free",
            "1.7-2.3",
            "4.7-31.1",
            "leiomyosarcoma",
        ],
        "14669291": [
            "41 of whom",
            "39 evaluable",
            "1 complete",
            "1 partial",
            "3.3 months",
        ],
        "25434952": ["39.91%", "100% and 80%"],
        "12181708": ["16 and 19 months", "second local recurrence"],
        "29924341": ["EWSR1-CREB1", "None of the cases"],
    }.items():
        assert all(t in abstract(p) for t in parts), p
    assert "16 and 19 months" in (folder / "gonzales").read_text(encoding="utf8")
    assert "33.05%" in content(docs[A].find(".//body"))
    assert "9 months after the first surgery" in content(docs[A].find(".//body"))
    hong = table(docs[H], "T1")
    full = [
        i
        for i, r in enumerate(hong)
        if "total removal" in r[4].lower().replace("subtotal removal", "")
    ]
    assert full == [2, 3, 5, 6, 7, 8, 11, 12, 14]
    assert [i for i in full if hong[i][6].startswith("Recur")] == [3, 5, 6, 12]
    ihc = table(docs[H], "T2")
    assert [sum(bool(r[i]) for r in ihc[1:]) for i in range(1, 9)] == [
        7,
        7,
        8,
        9,
        6,
        2,
        2,
        2,
    ]
    assert [sum("+" in r[i] for r in ihc[1:]) for i in range(1, 9)] == [
        0,
        1,
        2,
        5,
        6,
        0,
        0,
        0,
    ]
    wang = table(tree("PMC12750061"), "tII-ol-31-2-15437")
    assert ihc[0][1:] == wang[0][1:-1]
    assert "Park" in ihc[8][0] and "Park" in wang[8][0]
    assert ihc[8][2:6] == ["", "(+), focal strong", "(−)", "(+)"]
    assert wang[8][2:6] == ["(+), focal strong", "(+)", "(+)", ""]
    assert "negative for S-100 protein" in content(docs[P].find(".//body"))
    assert "cytokeratin" in content(docs[P].find(".//body"))
    assert "choroid plexus of the left lateral ventricle" in content(
        docs[P].find(".//body")
    )
    sel = table(docs[S], "table1")
    assert Counter(r[3] for r in sel[1:18]) == {"CR": 10, "STR": 7}
    assert sel[11][2] == sel[14][2] == "Right thalamus"
    assert "20 months, no recurrence" in sel[6][-1]
    assert "9 months from previous treatment" in sel[17][-1]
    assert "30.67" in sel[14][4] and "36.30" in sel[14][4]
    for r in rows("passages"):
        if r["index"].startswith("cit"):
            assert r["citing"] in {
                d["id"] for d in data(r["index"])["citationList"]["citation"]
            }
            if r["source"].startswith("PMC"):
                ref = tree(r["source"]).find(".//ref[@id='" + r["locator"] + "']")
                assert (
                    r["cited"] in content(ref)
                    or IDS[r["cited"]]["doi"].split("org/")[-1] in content(ref).lower()
                )
            if r["source"].startswith("html"):
                assert r["locator"] in (folder / r["source"]).read_text(encoding="utf8")
    print(
        "Source hashes, package inventories, clinical anchors, links and executable row comparisons passed"
    )


if __name__ == "__main__":
    offline()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
