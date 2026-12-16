"""Validate observations and optionally rerun source checks against public receipts."""

import csv
import hashlib
import itertools
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / f"{name}.csv").open(encoding="utf-8", newline="") as f:
        data = list(csv.DictReader(f))
    assert all(None not in row and all(row.values()) for row in data)
    return data


def months(s):
    month, year = map(int, s.split("/"))
    assert 1 <= month <= 12
    return year * 12 + month


def replay(dates, ages, times, first="9/2009", pub="5/2018"):
    t = list(map(months, dates))
    assert ages == [48, 63, 65]
    assert [divmod(x, 12) for x in times] == [(4, 2), (5, 10), (10, 6)]
    assert all(12 * y <= times[-1] for y in [2, 5, 7, 10])
    assert [b - a for a, b in itertools.pairwise(t)] == [10, 12, 14, 6, 15]
    assert t[0] - months(first) == 37
    assert [t[-1] - a for a in [months(first), *t[:2]]] == [94, 57, 47]
    assert months(pub) - t[0] == 67 < 8 * 12
    assert round(14 / 603 * 100, 2) == 2.32
    assert 15 + 3 == 18
    assert 6 + 2 + 2 == 10


def normalize(s):
    return " ".join(s.split())


def body(q):
    return normalize("".join(q.itertext()))


def inspect(folder, receipts, edges):
    for k, r in receipts.items():
        if "sha256" in r:
            b = (folder / k).read_bytes()
            assert (
                len(b) == int(r["bytes"])
                and hashlib.sha256(b).hexdigest() == r["sha256"]
            ), k

    def read_json(name):
        return json.loads((folder / name).read_bytes())

    def xml(name):
        return ET.parse(folder / name)

    def pdf(name, page):
        return normalize(
            subprocess.check_output(
                [
                    "pdftotext",
                    "-f",
                    str(page),
                    "-l",
                    str(page),
                    str(folder / name),
                    "-",
                ],
                encoding="utf-8",
            )
        )

    main, early, ov = (xml(k) for k in ("PMC7492874", "PMC6065618", "PMC9732080"))
    for doc, n, listing, label in [(main, 2, "list", "M"), (early, 7, "elist", "E")]:
        assert len(doc.findall(".//fig")) == n
        assert not doc.findall(".//table-wrap") and not doc.findall(
            ".//supplementary-material"
        )
        names = [k.text for k in xml(listing).findall(".//{*}Key")]
        assert len(names) == n + 4 and sum(x.endswith(".jpg") for x in names) == n
        for number, reference in enumerate(doc.findall(".//ref"), 1):
            pid = reference.find('.//pub-id[@pub-id-type="pmid"]').text
            assert edges[label + str(number)]["cited"].endswith("/" + pid + "/")
    m = body(main.find("body"))
    e = body(early.find("body"))
    dates = [
        re.search(r"\d+/\d{4}", body(fig.find("caption"))).group()
        for fig in early.findall(".//fig")[1:]
    ]
    ages = list(map(int, re.findall(r"(\d+)-year-old male", m)))
    times = list(map(int, re.findall(r"followed for (\d+) months", m)))
    assert "September of 2009" in e and "eight years follow-up of metastatic EMC" in e
    assert "One year after resection" in body(early.getroot())
    pub = early.find(".//pub-date")
    replay(dates, ages, times, pub=pub.findtext("month") + "/" + pub.findtext("year"))
    assert m.count("No systemic treatment was received") == 3
    assert m.count("precluded consideration") == 2
    assert "shortness of breath with activity" in m and "unresectable colon cancer" in m
    assert "event-free survival" in m
    assert len(main.findall('.//xref[@rid="fig2"]')) == 2
    assert "Chest radiographs of Patient 3" in body(main.find('.//fig[@id="fig2"]'))
    assert "consistent with EMC (Figure 2)" in m
    p = pdf("pdf", 3)
    assert "Chest radiographs of Patient 3" in p and "EMC (Figure 2)" in p
    assert "indolent nature of this tumor" in e and "watchful waiting" in e
    assert "extraskeletal myxoid chondrosarcoma" in e.lower()
    assert "eight years" in pdf("epdf", 9)
    o = body(ov.find("body"))
    assert "extraskeletal mesenchymal chondrosarcoma (EMC)" in o
    assert "aggressive nature of this tumor" in o and "watchful waiting" in o
    assert "EWSR1/NR4A3" in e and "EWSR1/NR4A3" in o
    assert "30065902" in body(ov.findall(".//ref")[4])
    assert len(ov.findall('.//xref[@rid="b5-cerm-2022-05372"]')) == 4
    assert "n=9" in body(xml("PMC3235801").find(".//abstract"))
    assert (
        (folder / "ovpdf").read_bytes()
        == (folder / "ovfile").read_bytes()
        == (folder / "ovfile2").read_bytes()
    )
    for x in [o, (folder / "ovlanding").read_text(), (folder / "ovep").read_text()]:
        assert "3±5 years" in x and "6 months after initial wide local surgery" in x
    p = pdf("ovpdf", 4)
    assert "2–8 years" in p and "2 years after initial wide local surgery" in p
    assert "aggressive nature of this tumor" in p and "watchful waiting" in p
    for x in [o, pdf("ovpdf", 3)]:
        assert "2 years after the last chemotherapy session" in x
    for prefix, cross, aid in [
        ("", "cr", "pm"),
        ("e", "ecr", "epm"),
        ("ov", "crcov", "ovpm"),
    ]:
        assert read_json(prefix + "upd")["message"]["total-results"] == 0
        assert not read_json(cross)["message"].get("update-to")
        assert not xml(aid).findall(".//CommentsCorrections")
    for source, ids in [
        ("oacite", ["F1", "F2", "F3", "F4", "F5"]),
        ("eoacite", ["F6", "M9", "F7", "F8", "F9", "F10", "F11"]),
    ]:
        for w in read_json(source)["results"]:
            assert any(
                edges[k]["citing"].rstrip("/") in {w["doi"], w["ids"].get("pmid")}
                for k in ids
            )
        assert len(ids) == len(read_json(source)["results"])
    refs = {
        a.findtext(".//PMID"): body(a)
        for k in ["refs", "history2"]
        for a in xml(k).findall("PubmedArticle")
    }
    assert "100% at 5 years and 88% at 10 years" in refs["12599237"]
    assert "45% at 5 years and 36% at 10 years" in refs["12599237"]
    assert (
        "14 cases" in refs["7270148"]
        and "603 cases of soft tissue sarcomas" in refs["7270148"]
    )
    assert "q22;q11)" in refs["12754636"] and "q22;q11-12" in refs["12754636"]
    genes = read_json("geneschr")["result"]
    assert [genes[k]["maplocation"] for k in ["2130", "8013"]] == ["22q12.2", "9q31.1"]
    trial = read_json("clinical")["protocolSection"]["statusModule"]
    assert [
        trial[k]["date"]
        for k in [
            "studyFirstPostDateStruct",
            "startDateStruct",
            "primaryCompletionDateStruct",
        ]
    ] == ["2014-02-19", "2014-06", "2019-12"]
    print(
        "Verified archived source hashes, article anchors, dates, citations and format differences"
    )


def main():
    receipts = json.loads((ROOT / "sources.json").read_bytes())["items"]
    assert all(
        "url" in r and "checked" in r and ("sha256" in r or "error" in r)
        for r in receipts.values()
    )
    checks = read("checks")
    assert [a["id"] for a in checks] == [f"growth-{i:02}" for i in range(1, 45)]
    assert Counter(a["report"] for a in checks) == {
        "10.1155/2020/2684746": 21,
        "10.7759/cureus.2709": 15,
        "10.5653/cerm.2022.05372": 8,
    }
    assert [
        int(a["id"][-2:]) for a in checks if a["status"] == "conflict_as_printed"
    ] == [10, 37, 39, 43, 44]
    assert checks[36]["root"] == checks[38]["root"]
    assert checks[42]["root"] == checks[43]["root"]
    cov = read("coverage")
    for r in ["PMID:32963861", "PMID:30065902"]:
        assert {a["area"] for a in cov if a["record"] == r} == {
            "text",
            "figures",
            "tables",
            "supplements",
            "results",
            "linked sources",
        }
    assert len(cov) == 35
    edges = {row["id"]: row for row in read("passages")}
    assert len(edges) == 36
    replay(
        ["10/2012", "8/2013", "8/2014", "10/2015", "4/2016", "7/2017"],
        [48, 63, 65],
        [50, 70, 126],
    )
    print(
        "44 checks, 35 coverage entries, 36 reference links. Month intervals and counts agree"
    )
    if len(sys.argv) > 1:
        inspect(Path(sys.argv[1]), receipts, edges)


if __name__ == "__main__":
    main()
