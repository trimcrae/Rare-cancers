"""Run the numerical checks and optionally verify the cached public sources."""

import csv
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = json.loads((BASE / "sources.json").read_text())
# SAMBA 102 Table 2, in the order of the multiple-case column
COUNTS = [12, 9, 9, 9, 8, 6, 5, 4, 4, 3, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2]
EMC = "Extraskeletal myxoid chondrosarcoma"


def offline():
    with (BASE / "checks.csv").open() as f:
        checks = list(csv.DictReader(f))
    assert [x["id"] for x in checks] == [f"samba-{i:02}" for i in range(1, 12)]
    assert all(x["report"] in {d["doi"] for d in DATA["reports"]} for x in checks)
    assert {x["id"] for x in checks if x["status"] == "conflict_as_printed"} == {
        "samba-01",
        "samba-07",
    }
    # The abstract uses the same integers for patients as the cited taxonomy.
    assert 56 + 21 == 77 != 79 + 27
    assert sum(COUNTS) == 93 and COUNTS[11] == 3
    assert len(COUNTS) + 13 == 34 and 7 + 24 == 31
    assert sum(COUNTS) + 13 == 79 + 27 == 587 - 481 == 33 + 73 == 106
    assert [round(n / 106 * 100, 1) for n in (79, 27)] == [74.5, 25.5]
    assert 8 + 6 == 13 + 1 == 14
    assert round(100 * 14 / 106, 1) == 13.2
    assert round(100 * 8 / 33) == 24 and round(100 * 6 / 73, 1) == 8.2
    assert round(100 * 12 / 33, 1) == 36.4 and round(100 * 19 / 73, 1) == 26.0
    # CTOS label counts. The second expression tests a grouping assumption only.
    assert 16 + 6 == 22 and 16 + 6 != 21
    assert 46 + 13 - 1 - 2 == 56
    # SAMBA 102 Table 1, supplement S1, Results versus SAMBA 101 totals.
    assert 386 + 79 == 405 + 60 and 95 + 27 == 122
    assert 94 + 417 == 511 and 33 + 188 == 221 and 14 + 33 == 29 + 18
    print(
        "106 ultrarare patients, 34 histology labels, 3 EMC. 14/106 pooled responses."
    )


def text(x):
    return " ".join(" ".join(x.itertext()).split())


def labels(table, col):
    items = []
    for tr in list(table.iter("tr"))[1:]:
        td = tr[col]
        for br in td.iter("break"):
            br.text = "|"
        items.extend(
            " ".join(s.split()) for s in "".join(td.itertext()).split("|") if s.strip()
        )
    return items


def archive(raw):
    for r in DATA["routes"]:
        if "sha256" in r:
            data = (raw / r["name"]).read_bytes()
            assert (
                len(data) == r["bytes"]
                and hashlib.sha256(data).hexdigest() == r["sha256"]
            ), r["name"]
    roots = []
    for d in DATA["reports"]:
        root = ET.parse(raw / d["file"])
        roots.append(root)
        for key in ("doi", "pmid", "pmcid-ver"):
            assert (
                root.findtext(f'.//article-id[@pub-id-type="{key}"]')
                == d[key.split("-")[0]]
            )
    ct, sa, kin, later = roots
    refs = sa.find('.//ref[@id="bib5"]')
    assert refs.findtext('.//pub-id[@pub-id-type="doi"]') == DATA["reports"][0]["doi"]
    for i, name in enumerate(("ctos", "samba")):
        pub = ET.parse(raw / (name + "-efetch"))
        assert pub.findtext(".//PMID") == DATA["reports"][i]["pmid"]
        assert not list(pub.iter("CommentsCorrections"))
        assert "document-status--current" in (raw / (name + "-crossmark")).read_text()
        j = json.loads((raw / (name + "-crossref")).read_text())["message"]
        assert not j.get("update-to") and not j.get("updated-by")
        for version in (
            text(pub.find(".//Abstract")),
            text(roots[i].find(".//abstract")),
            j["abstract"],
        ):
            assert (
                "56 patients with soft tissue, and 21"
                if i
                else "56 soft tissue sarcoma types and 21 bone"
            ) in version
    for pid, sym in (("P6", "≤"), ("P22", "≥"), ("P26", "≥")):
        assert sym + "1 per 1,000,000" in text(ct.find(f'.//p[@id="{pid}"]'))
    t1, t2 = ct.iter("table-wrap")
    left, right = (labels(t1, i) for i in range(2))
    assert (len(left), len(right), len(set(left + right))) == (46, 13, 58)
    assert set(left) & set(right) == {"Interdigitating dendritic cell sarcoma"}
    assert left.count(EMC) == 1 and EMC not in right
    bones = [labels(t2, i) for i in range(2)]
    assert list(map(len, bones)) == [16, 6] and len(set(bones[0] + bones[1])) == 22
    a, b, c, d = [list(t.iter("tr")) for t in sa.iter("table-wrap")]
    assert "74.5% (79)" in text(a[3]) and "25.5% ( 27 )" in text(a[4])
    assert [int(text(r[1])) for r in b[1:]] == COUNTS
    assert [text(r[1]) for r in b[1:] if text(r[0]) == EMC] == ["3"]
    assert len({text(r[2]) for r in b[1:] if len(r) > 2 and text(r[2])}) == 13
    assert [int(text(r)) for r in c[1][1:3]] == [33, 73]
    assert [
        [int(re.search(r"\(\s*(\d+)\s*\)", text(v))[1]) for v in r[1:3]] for r in c[2:]
    ] == [[8, 6], [12, 19]]
    outcomes = " ".join(text(row[1]) for row in d[2:])
    assert [outcomes.count(e) for e in ("PR", "CR", "SD")] == [7, 1, 4]
    assert all(EMC not in text(r) for r in d)
    kintext = text(kin.find(".//body"))
    assert all(
        v in kintext
        for v in ("29/221", "18/366", "May 2006", "July 2021", "863 inclusions")
    )
    context = text(sa.find(".//body"))
    assert all(
        v in context
        for v in ("417/481", "94/106", "188/481", "January 2013", "June 2021")
    )
    assert "106 patients classified" in text(later.find('.//sec[@id="S8"]'))
    assert "8/33" in text(later.find('.//sec[@id="S8"]'))

    def pdf(filename):
        return subprocess.check_output(
            ["pdftotext", "-layout", str(raw / filename), "-"], encoding="utf-8"
        ).split("\f")

    publisher, manuscript = pdf("ctos-pdf-2"), pdf("ctos-italy")
    assert all("≤1" in publisher[i] for i in (2, 3, 6))
    assert "22 different" in publisher[3] and "21 BS" in publisher[6]
    assert publisher[4].count("Interdigitating dendritic cell sarcoma") == 2
    assert sum(p.count("≥1 per 1,000,000") for p in manuscript) == 2
    main = pdf("samba.pdf")
    assert "56 patients" in main[0] and "7 bone URS and 24 soft tissue" in main[1]
    assert "74.5% (79)" in main[2] and "25.5% (27)" in main[2]
    assert re.search(EMC + r"\s+3\b", main[3])
    supp = pdf("samba1.pdf")
    assert not re.search(r"myxoid chond|\bEMCs?\b", " ".join(supp), re.IGNORECASE)
    assert re.search(r"NR4A3\s+1\b", supp[2])
    assert re.search(r"Soft Tissue Sarcomas\s+386", supp[1])
    assert re.search(r"Bone Sarcomas\s+95", supp[1])
    n = re.findall(r"\s(\d+)\s+(PR|SD)\b", supp[5])
    assert [sum(int(v) for v, k in n if k == e) for e in ("PR", "SD")] == [4, 10]
    for label in ("22488492", "30705774"):
        f = json.loads((raw / ("samba-figshare-" + label)).read_text())["files"][0]
        assert (
            f["computed_md5"]
            == hashlib.md5((raw / "samba1.pdf").read_bytes()).hexdigest()
        )
    print(
        "Archive digests, source rows, version differences and supplement checks passed."
    )


if __name__ == "__main__":
    offline()
    if len(sys.argv) == 2:
        archive(Path(sys.argv[1]))
