"""Recheck the pulmonary audit. A local raw directory enables source checks."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from statistics import median

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())


def read(name):
    with (here / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


checks = read("checks.csv")
coverage = read("coverage.csv")
passages = read("passages.csv")
pmids = ["28722216", "33564355", "38961422", "40242429", "41676176", "34012614"]
keys = {p: sources["identifiers"][p]["doi"] or "pmid:" + p for p in pmids}
assert len(checks) == 56 and len(coverage) == 51 and len(passages) == 11
assert [row["id"] for row in checks] == [f"lungsites-{i:02d}" for i in range(1, 57)]
assert set(keys.values()) == {row["report"] for row in checks}
assert all(all(r.values()) and None not in r for r in checks + coverage + passages)
assert {r["status"] for r in checks} == {
    "compatible",
    "conflict_as_printed",
    "conditional",
    "unresolved",
}
for p in pmids:
    assert {r["area"] for r in coverage if r["record"] == "PMID:" + p} == {
        "text",
        "tables",
        "figures",
        "results",
        "supplements",
        "linked sources",
    }
for q in passages:
    for key in ("origin", "citing"):
        assert q[key].split(":")[1] in sources["identifiers"]
for entry in sources["items"].values():
    assert entry["url"].startswith(("http://", "https://")) and entry["checked"]
    if "sha256" in entry:
        assert re.fullmatch("[0-9a-f]{64}", entry["sha256"])
# Recompute from group counts without needing private working copies.
assert 19 + 18 == 28 + 4 + 5 == 29 + 5 + 3 == 18 + 6 + 13 == 37
assert round(100 * (22 + 1) / 37) == 62 and round(100 * 29 / 34) == 85
assert 18 + 17 + 1 == 11 + 9 + 16 == 20 + 11 + 1 + 4 == 25 + 5 + 3 + 3 == 36
assert round(18 / 17, 2) == 1.06 and [round(100 * 25 / d, 1) for d in [36, 33, 28]] == [
    69.4,
    75.8,
    89.3,
]
assert 33 + 1 + 1 + 1 == 24 + 5 + 2 + 3 + 1 + 1 == 36
assert 68 - 12 == 56
assert 25 - 17 == 8
assert (
    sum([239, 199, 164, 62, 86, 49, 29, 176])
    == sum([56, 130, 34, 46, 29, 539, 93, 77])
    == 1004
)
assert 19 + 15 + 15 + 4 + 2 == 55 < 36 + 20 == 56 and 55 + 19 + 56 == 130
assert [round(37 * 100 / d, 1) for d in (48, 56, 45)] == [77.1, 66.1, 82.2]
assert round((20 + 6 + 5) * 100 / 48) == 65 and round(1.3 * 12) == 16
assert 227 - 60 == 167 and round(100 * 60 / 227) == 26 and round(100 * 31 / 228) == 14
print(
    "Six reports,",
    len(checks),
    "checks,",
    len(coverage),
    "coverage rows,",
    len(passages),
    "citation comparisons. Offline arithmetic passed.",
)


def live(raw):
    from lxml import etree, html

    def doc(k):
        return etree.parse(str(raw / k))

    def norm(z):
        return " ".join("".join(z.itertext()).split())

    def rows(z):
        return [
            list(map(norm, r))
            for r in z.iter("tr")
            if r.find("td") is not None and len(r) > 1
        ]

    def pdf(k):
        return " ".join(
            subprocess.check_output(["pdftotext", str(raw / k), "-"]).decode().split()
        )

    for k, v in sources["items"].items():
        if "sha256" in v:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
    for p in pmids:
        article = doc("more70" if p == "40242429" else "pm").xpath(
            f'//PubmedArticle[MedlineCitation/PMID="{p}"]'
        )
        assert len(article) == 1 and not article[0].xpath(".//CommentsCorrections")
        assert json.loads((raw / ("ep" + p)).read_text())["hitCount"] >= 0
        if p != "33564355":
            cr = json.loads(
                (
                    raw / ("cr" + p + ("b" if p in ["40242429", "28722216"] else ""))
                ).read_text()
            )["message"]
            assert (
                cr["DOI"].lower() == keys[p]
                and not cr.get("updated-by")
                and not cr.get("update-to")
            )
    wu = html.fromstring((raw / "amj2").read_bytes())
    w = [
        list(map(norm, r))
        for r in wu.xpath("//article//tr")
        if len(r) == 10 and re.match("^[0-9]", norm(r))
    ]
    xu = doc("PMC11223313")
    x = rows(xu)
    ha = doc("PMC11999799")
    h = rows(ha)
    assert (len(w), len(x), len(h)) == (37, 36, 36)
    for table, ix, summary in [
        (w, 1, (23, 44, 80, 19, 18)),
        (x, 2, (12, 42, 80, 18, 17)),
        (h, 1, (20, 44.5, 80, 19, 17)),
    ]:
        ages = [int(r[1].split("/")[0]) for r in table]
        counts = Counter(r[ix].split("/")[-1] for r in table)
        assert (min(ages), median(ages), max(ages), counts["F"], counts["M"]) == summary
    assert "right upper lobectomy" in norm(wu) and w[36][4] == "LUL/2.0"
    assert sum(r[4].startswith("R") for r in w) == 22 and all(
        r[8] == "Surgery" for r in w
    )
    assert Counter(r[5] for r in w) == {"+": 29, "-": 5, "NR": 3}
    assert Counter(r[7] for r in w) == {"EWSR1-CREB1 fusion": 18, "NR": 13, "Neg": 6}
    assert sum(r[9].startswith("NED") for r in w) == 28 and w[24][4].endswith(">14")
    assert (
        w[36][7:] == ["NR", "Surgery", "NED/1"]
        and h[32][2:4] == ["LUL", "2.0"]
        and h[32][5:] == ["Neg", "Surgery", "NED (68)"]
    )
    assert Counter(r[6] for r in h) == {
        "Surgery": 33,
        "Endoscopic resection": 1,
        "CT → RT": 1,
        "ND": 1,
    }
    assert "ruled out" in norm(ha.getroot()) and "S100 was negative" in norm(
        ha.getroot()
    )
    assert h[33][7].startswith("Died after open biopsy")
    assert Counter(r[3] for r in x) == {
        "NR": 16,
        "Never": 11,
        "Current": 8,
        "20 years": 1,
    }
    assert Counter(r[6] for r in x) == {
        "EWSR1-CREB1 fusion": 25,
        "EWSR1translocation": 5,
        "Neg": 3,
        "NR": 3,
    }
    assert [
        sum(word in r[4].lower() for r in x)
        for word in ["cough", "fever", "weight loss", "no symptom"]
    ] == [10, 4, 2, 8]
    assert [sum(r[4] == z for r in x) for z in ["NS", "NR"]] == [1, 10]
    sizes = [float(r[5].split("/")[-1]) for r in x if re.search("/[0-9.]+$", r[5])]
    assert (len(sizes), min(sizes), median(sizes), max(sizes)) == (27, 1.5, 2.8, 15)
    assert [sum(r[7] == a for r in x) for a in ["NED", "NR", "NDE"]] == [20, 11, 1]
    assert [i for i, r in enumerate(x, 1) if "metasta" in r[7]] == [4, 7, 12, 24]
    for text in [norm(xu.getroot()), pdf("pdf38961422")]:
        assert "all patients succumbed" in text and "only 1 death" in text
    assert "23 months" in pdf("thway") and "biopsy" in pdf("thway")
    for key, terms in [
        ("PMC5582455", ["17 months", "break"]),
        ("PMC12885817", ["6-month", "NR4A3"]),
        ("PMC8107546", ["4.9 years", "5.3 years", "no decrease in tumor size"]),
    ]:
        assert all(a in norm(doc(key).getroot()) for a in terms)
    one, two, three, four = [rows(v) for v in doc("PMC8107546").iter("table-wrap")]
    assert sum(int(r[1]) for r in one[:8]) == sum(int(r[2]) for r in two) == 1004
    assert sum("DFI" in r[1] for r in three) == 6 and four[0][4] == "37 (82%)"
    for key, p, phrase in [
        ("more0", "24618336", "60 [26%] of 227"),
        ("pmv", "11737310", "S100 (50%)"),
        ("pmv", "22569967", "40 % of cEMC"),
    ]:
        item = doc(key).xpath(f'//PubmedArticle[MedlineCitation/PMID="{p}"]//Abstract')[
            0
        ]
        assert phrase in norm(item)
    print(
        "Public receipts, source tables, PDF comparisons, correction fields and primary abstracts passed."
    )


if len(sys.argv) > 1:
    live(Path(sys.argv[1]))
