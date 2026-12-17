"""Run directly for ledger and arithmetic checks. Pass a source directory for source validation."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent


def ledger(f):
    with (BASE / f).open(encoding="utf-8") as h:
        rows = list(csv.DictReader(h))
    assert all(None not in r and None not in r.values() for r in rows)
    return rows


checks = ledger("checks.csv")
cover = ledger("coverage.csv")
edges = ledger("passages.csv")
ae = ledger("aigner-links.csv")
book = json.loads((BASE / "sources.json").read_text())
assert [q["id"] for q in checks] == [f"LENZD-{j:02}" for j in range(1, 21)]
assert Counter(q["report"] for q in checks) == {
    book["identifiers"][k]["doi"].lower(): v
    for k, v in [("36563884", 7), ("35312984", 9), ("14657948", 4)]
}
assert [q["id"] for q in checks if q["status"] == "conflict_as_printed"] == [
    "LENZD-17",
    "LENZD-18",
]
for k in ("36563884", "35312984", "14657948"):
    assert {q["area"] for q in cover if q["record"] == "PMID:" + k} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
assert len({r["record"] for r in edges}) == len(edges) == 83
assert len({r["record"] for r in ae}) == len(ae) == 23
assert sum(bool(int(x["linked_blocks"])) for x in edges) == 27
assert sum(int(x["linked_blocks"]) for x in edges) == 37
assert sum(r["status"] == "range" for r in edges) == 3
assert all(r["metadata"] in book["items"] for r in ae + edges)


def pct(k, n):
    return (200 * k + n) // (2 * n)


for n, a, b in [
    (16, [7, 2, 2, 2], [44, 13, 13, 13]),
    (16, [5, 2, 6, 3], [31, 13, 38, 19]),
    (12, [8, 2, 1, 1], [67, 17, 8, 8]),
    (16, [13, 3], [81, 19]),
]:
    assert [pct(x, n) for x in a] == b
assert [k for k in range(17) if pct(k, 16) == 31] == [5]
assert {16 - j for j in range(18) if j <= min(16, 12) and 16 + 12 - j <= 17} == {4, 5}
for k, expected in [(3, (0, 3)), (8, (4, 8))]:
    vals = [j for j in range(14) if j <= k and 13 - j <= 17 - k]
    assert (min(vals), max(vals)) == expected
# Conditional two-way split under the later extent bins and a single intensity per case.
cells = [(x, 6 - x, 8 - x, 7 - (8 - x)) for x in range(7) if pct(x, 16) == 31]
assert cells == [(5, 1, 3, 4)]
assert 15 + 3 == 18 and 13 + 3 == 16
assert 187 - 176 == 11 and pct(15, 29) == 52 and pct(28, 31) == 90
col2 = [0, 0, 0, 0, (0, 3), 0, 0, 0, 0, 0, 2, 0, 0, 0]
s100 = [
    "f2",
    "f2",
    "f3",
    "0",
    "f2/3",
    "f2",
    "f3",
    "ff2",
    "0",
    "0",
    "f2",
    "0",
    "ff2",
    "ff1",
]
assert [j for j, x in enumerate(col2, 1) if x] == [5, 11]
assert [j for j, x in enumerate(s100, 1) if x == "0"] == [4, 9, 10, 12]
assert sum(x.startswith("ff") for x in s100) == 3
assert sum(x.startswith("f") and not x.startswith("ff") for x in s100) == 7
assert 4 + 3 == 7 and sum("/" in x for x in s100) == 1
print(
    "20 checks, 3 coverage records, 83 index candidates and 23 additional Aigner edges. Arithmetic passed."
)

if len(sys.argv) == 1:
    sys.exit()
from lxml import etree, html

raw = Path(sys.argv[1])
for k, x in book["items"].items():
    if "sha256" in x:
        b = (raw / k).read_bytes()
        assert len(b) == x["bytes"] and hashlib.sha256(b).hexdigest() == x["sha256"], k


def text(n):
    return " ".join("".join(n.itertext()).split())


def xml(k):
    return etree.parse(str(raw / k))


def pdf(k):
    return subprocess.check_output(["pdftotext", "-layout", str(raw / k), "-"]).decode()


def get(k):
    return json.loads((raw / k).read_text())


for k in ["noticeL2", "noticeH", "noticeA"]:
    assert get(k)["message"]["total-results"] == 0
assert set(get("aC")["linksets"][0]["linksetdbs"][0]["links"]) == {
    x["record"][5:] for x in ae
}
for k in ["citeL", "citeH2"]:
    assert set(get(k)["linksets"][0]["linksetdbs"][0]["links"]) == {
        x["record"][5:] for x in edges if k in x["index"].split()
    }
for k, n in [("seL", 9), ("semH", 58), ("ocL", 10), ("ocH", 51)]:
    assert len(get(k)["citations"] if k in ["seL", "semH"] else get(k)) == n
pub = {
    x.findtext(".//PMID"): x
    for k in ["ref", "lens", "base", "cmp"]
    for x in xml(k).iter("PubmedArticle")
}
for k, md in [("36563884", "1220"), ("35312984", "0321")]:
    assert text(pub[k].find(".//ArticleDate")) == "2022" + md
    assert not pub[k].findall(".//CommentsCorrections")
a = text(pub["36563884"].find(".//Abstract"))
for s in [
    "Sixteen of 17",
    "at least 5%",
    "any staining intensity",
    "12/17",
    "13 INSM1-positive",
    "1+ in 7",
    "2+ in 2",
    "3+ in 2",
    "4+ in 2",
    "weak in 5",
    "moderate in 2",
    "strong in 6",
    "8 EWSR1",
    "2 TAF15",
    "1 TCF12",
    "more than 25%",
    "only 31%",
]:
    assert s in a, s
for k, v in [("n4", "CHN"), ("ew", "EWS"), ("taf", "RBP56")]:
    assert v in xml(k).xpath('//arr[@name="alias_symbol"]/str/text()')
assert "Fifteen cases had an EWS/CHN" in text(pub["12378528"])
assert "three had an RBP56/CHN" in text(pub["12378528"])
head = html.parse(str(raw / "head"))
tabs = head.xpath("//article//table")
assert [len(x.xpath(".//tr")) for x in tabs] == [40, 16, 4]
assert [
    [text(v) for v in x.iter("td")]
    for x in tabs[0].iter("tr")
    if "Extraskeletal" in text(x)
] == [["Extraskeletal myxoid chondrosarcoma", "EWSR1-NR4A3", ""]]
assert [x.get("id") for x in head.xpath("//article//figure")] == [
    f"Fig{i}" for i in range(1, 9)
]
(p,) = [
    x for x in head.xpath("//article//p") if "myxoid chondrosarcoma" in text(x).lower()
]
assert (
    "20%" in text(p)
    and "80%" in text(p)
    and [x.get("href") for x in p.iter("a")] == ["#CR98", "#CR99"]
)
for k in ["98", "99"]:
    assert ("Panagopoulos" if k == "98" else "Yoshida") in text(
        head.xpath(f'//*[@id="CR{k}"]')[0]
    )
y = pdf("yoshpdf")
for s in [
    "176 out of 187",
    "15 of",
    "29 tumors (52%)",
    "at least 5%",
    "28 (90%)",
    "8 of 25 (32%)",
]:
    assert s in y
z = pdf("fonp").split("\f")[2]
t = z.split("HE-chondroid")[1].split("Agg, aggrecan")[0]
rows = [
    x.split() for x in t.splitlines() if x.strip() and "5a" not in x and "GAGs" not in x
]
assert len(rows) == 15
assert [x[-1] for x in rows] == " ".join(s100).replace("/", " ").split()
assert [int(x[-5]) for x in rows] == col2[:4] + [0, 3] + col2[5:]
assert all(x[-2] == "0" for x in rows)
assert "and specimen 12" in z and "not at all (5/14)" in z and "(9/14)" in z
for r in edges:
    if not int(r["linked_blocks"]):
        continue
    f = r["body"]
    web = f.startswith("ht")
    t = html.parse(str(raw / f)) if web else xml(f)
    links = r["ref"].split()
    pars = [
        text(x)
        for x in t.xpath(
            "//article//p | //article//tr" if web else "//body//p | //body//tr"
        )
        if any(
            set(y.get("href" if web else "rid", "").lstrip("#").split()) & set(links)
            for y in x.iter("a" if web else "xref")
        )
    ]
    assert len(pars) == int(r["linked_blocks"])
    if r["source"] == "PMID:35312984":
        assert not re.search(
            r"insm|extraskeletal|\bEMC\b|NR4A3", " ".join(pars), re.IGNORECASE
        )
    if f == "PMC12865729":
        assert "more than 5%" in pars[0] and "same criteria" in pars[0]
    if f == "PMC12504171":
        assert "INSM1 (Agaram" in pars[0] and "(Goh" in pars[0]
for s in [text(xml("agaram").getroot()), text(pub["11737310"].find(".//Abstract"))]:
    assert not re.search(r"insm[- ]?1|insulinoma.associated|\bIA-1\b", s, re.IGNORECASE)
print("Hash, article, citation, Table 2 and figure inventory checks passed.")
