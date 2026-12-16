"""Replay printed arithmetic and optionally verify public source snapshots.

Use python -B check.py [raw-directory]. Poppler pdftotext is required only
for the optional raw audit. All point locations are visual readings.
"""

import csv
import hashlib
import json
import re
import statistics
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET

BASE = Path(__file__).resolve().parent


def rows(name):
    with open(BASE / (name + ".csv"), encoding="utf8") as f:
        data = list(csv.DictReader(f))
        assert all(None not in d and all(d.values()) for d in data)
        return data


def exact_one(n):
    # Invert binomial tails at 2.5 percent for one positive observation.
    a, b = 0.0, 1.0
    for _ in range(100):
        x = (a + b) / 2
        if (1 - x) ** n + n * x * (1 - x) ** (n - 1) > 0.025:
            a = x
        else:
            b = x
    return 1 - 0.975 ** (1 / n), b


def fold(delta=0, span=135):
    # y=362..497 spans six log2 units. Worst direction for ±2 pixel center error.
    return 4 / sum(
        2 ** ((386 + 2 * delta - y) * 6 / span) for y in [450, 456, 463, 479]
    )


def printed():
    data = rows("checks")
    assert [r["id"] for r in data] == [f"kit-{i:02}" for i in range(1, len(data) + 1)]
    assert Counter(d["report"] for d in data) == Counter(
        {
            "10.3390/ijms19071855": 16,
            "10.1200/po.22.00039": 26,
            "10.3892/ol.2025.15437": 1,
            "10.1186/s13000-022-01222-7": 2,
            "10.1136/bcr-2021-242039": 2,
        }
    )
    assert len(rows("passages")) == 25
    c = rows("coverage")
    for r in ("PMID:29937513", "PMID:36103645"):
        assert {d["area"] for d in c if d["record"] == r} == {
            "figures",
            "tables",
            "text",
            "supplements",
            "linked sources",
            "results",
        }
    assert len(c) == 43
    assert 1 + 4 + 15 == 20 and 9 + 2 + 7 + 2 == 20 and 3 + 1 + 1 == 5
    lo, hi = exact_one(20)
    assert round(lo * 100, 2) == 0.13 and round(hi * 100, 2) == 24.87
    assert 6 + 2 + 2 == 10
    assert [
        round(100 * i / j)
        for i, j in [(16, 26), (7, 26), (23, 34), (40, 83), (35, 76), (4, 22)]
    ] == [62, 27, 68, 48, 46, 18]
    assert [round(100 * i / 127, 1) for i in (112, 6)] == [88.2, 4.7]
    assert 1 + 3 == 4 and 4 + 2 == 6
    assert fold(2, 137) < 9.8 < fold(-2, 133)
    print(
        "KIT linear CPM fold estimate and sensitivity",
        *(round(f, 2) for f in (fold(), fold(2, 137), fold(-2, 133))),
    )
    assert [(2**i) for i in (4, 2, 0, -2)] == [16, 4, 1, 0.25]
    assert 0.625 / (2 ** (-4)) == 10 and 2 ** (-4) == 0.0625
    full_domains = 597 + 626
    assert full_domains == 1223 and full_domains > 942
    assert (date(2017, 1, 1) - date(2016, 11, 30)).days == 32
    assert (date(2017, 1, 31) - date(2016, 11, 1)).days == 91
    assert (2021 - 2016) * 12 + 5 - 11 == 54
    assert (2022 - 2016) * 12 + 1 - 11 == 62
    baseline_mm, target_min_mm = 7, 10
    assert baseline_mm < target_min_mm
    print("Checks", Counter(r["status"] for r in data), "Coverage", len(c))


def norm(node):
    return " ".join("".join(node.itertext()).split())


def pdf(p):
    return subprocess.check_output(
        ["pdftotext", "-layout", str(p), "-"], encoding="utf8"
    )


def sources(raw):
    def root(name):
        return ET.parse(raw / name).getroot()

    def obj(name):
        return json.loads((raw / name).read_text())

    m = json.loads((BASE / "sources.json").read_text())["items"]
    for key, row in m.items():
        assert row["url"].startswith("https://") and row["checked"]
        if "sha256" in row:
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == row["sha256"]
            ), key
        else:
            assert row.get("error")
    for name, pmc, nref, ntab in [
        ("K", "PMC6073125", 18, 0),
        ("P", "PMC9489176", 34, 1),
    ]:
        r = root(pmc)
        assert (
            len(r.findall(".//fig")) == 2
            and len(r.findall(".//ref")) == nref
            and len(r.findall(".//table-wrap")) == ntab
        )
        assert len(r.findall(".//supplementary-material")) == (name == "K")
        assert not root(name + "pm").findall(".//CommentsCorrections")
        assert obj(name + "updates")["message"]["total-results"] == 0
        assert obj(name + "cr")["message"]["DOI"].lower() in [
            norm(e).lower() for e in r.findall(".//article-id")
        ]
    assert "never received imatinib" in norm(root("PMC6073125"))
    assert "9.8-fold" in norm(root("PMC6073125"))
    assert "7 mm" in norm(root("PMC9489176"))
    assert "GREB1" in norm(root("PMC9489176"))
    t = pdf(raw / "Ppdf")
    assert re.search(r"-4\s+0\.625", t)
    assert "942" in t and "597" in t and "933" in t
    assert re.search(r"Outlier gene expression\s+NR4A3, PGR, ESR1", t)
    assert "10 mm by CT scan" in pdf(raw / "recist")
    s = pdf(raw / "ijms-19-01855-s001.pdf")
    studies = [line.split() for line in s.splitlines() if line.strip().startswith("#")]
    assert len(studies) == 20
    assert [int(row[0][1:]) for row in studies if "*" in row] == list(range(6, 21))
    assert all("Y" in row[:3] for row in studies)
    a = [row[2:] if "*" in row else row[1:] for row in studies]
    assert all(row[0] == "Y" for row in a)
    assert Counter(row[1] for row in a) == {"M": 16, "F": 4}
    ages = sorted(int(row[2]) for row in a)
    assert (min(ages), max(ages), statistics.median(ages)) == (35, 77, 55.5)
    print("Age range and median", min(ages), max(ages), statistics.median(ages))
    locations = Counter(
        " ".join(
            row[3 : next(i for i in range(4, len(row)) if row[i] in ("N", "Y", "UKN"))]
        )
        for row in a
    )
    print("Primary sites", locations)
    assert locations == {
        "thigh": 9,
        "leg": 6,
        "groin": 3,
        "thoracic wall": 1,
        "lumbar region": 1,
    }
    assert sum("lung" in " ".join(row) for row in a) == 9
    assert sum("LN" in " ".join(row) for row in a) == 2
    assert "abdomen" in " ".join(a[0])
    assert Counter(r[-1] for r in a if r[-1] in ("UKN", "N")) == {"N": 7, "UKN": 2}
    assert re.findall(r"^\s*Exon (\d+)", s, re.MULTILINE) == [
        "8",
        "9",
        "11",
        "13",
        "14",
        "17",
        "12",
        "14",
        "18",
    ]
    k = root("kitref").find("GBSeq")
    assert k.findtext("GBSeq_accession-version") == "NM_000222.3"
    assert (
        k.findtext('.//GBFeature[GBFeature_key="CDS"]/GBFeature_location') == "59..2989"
    )
    coding = k.findtext("GBSeq_sequence")[58:].upper()
    assert coding[1734:1737] == "GAT" and 1734 // 3 + 1 == 579
    assert coding[:1734] + coding[1737:] == coding[:1732] + coding[1735:]
    assert coding[1668:1671] == "TGG" and 1668 // 3 + 1 == 557
    assert "Asp579del" in obj("clin409725")["result"]["409725"]["title"]
    for key, n in [("P06401", 933), ("Q92570", 626)]:
        assert obj(key)["sequence"]["length"] == n
    assert {
        (a["location"]["start"]["value"], a["location"]["end"]["value"])
        for a in obj("P06401")["features"]
        if a["type"] in ("Domain", "DNA binding")
    } == {(567, 639), (679, 913)}
    for key, start, end, exon in [
        ("NM_000926.4", 744, 3545, "2381..2532"),
        ("nmbatch", 700, 2580, "524..697"),
    ]:
        tr = root(key).find("GBSeq")
        assert tr.findtext("GBSeq_accession-version") in ["NM_000926.4", "NM_006981.4"]
        assert (
            tr.findtext('.//GBFeature[GBFeature_key="CDS"]/GBFeature_location')
            == f"{start}..{end}"
        )
        assert (
            tr.findall('.//GBFeature[GBFeature_key="exon"]')[1].findtext(
                "GBFeature_location"
            )
            == exon
        )
    assert (2532 - 744 + 1) // 3 == 596 and (699 - 524 + 1) == 176
    for key, id_, symbol in [
        ("g1", "8013", "NR4A3"),
        ("g1", "1277", "COL1A1"),
        ("g2", "9687", "GREB1"),
        ("g3", "9049", "AIP"),
    ]:
        assert obj(key)["result"][id_]["name"] == symbol
    assert "no IHC staining results were conducted" in norm(root("PMC9052449"))
    assert "10.3390/ijms19071855" in norm(root("PMC9052449").find('.//ref[@id="CR20"]'))
    assert (
        len(root("PMC12750061").findall('.//body//xref[@rid="b38-ol-31-2-15437"]')) == 3
    )
    assert "10.1200/PO.22.00039" in norm(
        root("PMC12750061").find('.//ref[@id="b38-ol-31-2-15437"]')
    )
    assert norm(root("PMC8395296").find(".//body")).count("NRA3") == 2
    assert "Fletcher CDM, Unni KK, Mertens F" in (raw / "who2002").read_text()
    assert "4th Edition, Volume 5" in (raw / "who2013").read_text()
    assert (
        obj("pazCT")["protocolSection"]["designModule"]["enrollmentInfo"]["count"] == 96
    )
    print("Verified public hashes", sum("sha256" in r for r in m.values()))


if __name__ == "__main__":
    printed()
    if len(sys.argv) == 2:
        sources(Path(sys.argv[1]))
