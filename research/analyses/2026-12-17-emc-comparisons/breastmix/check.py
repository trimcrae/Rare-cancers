"""Reconcile series, measurement sensitivity and optional original article receipts."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path
from statistics import median

D = Path(__file__).resolve().parent


def read(k):
    with (D / (k + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


c = read("checks")
v = read("coverage")
s = read("series")
p = read("passages")
e = read("exclusions")
receipts = json.loads((D / "sources.json").read_text(encoding="utf-8"))
items = receipts["items"]
ids = receipts["identifiers"]
full = {"25663866": "PMC4315059", "26219853": "PMC4518869", "39744503": "PMC11685164"}
partial = {"433839", "11917595", "23084962"}
assert [r["id"] for r in c] == [f"breastmix-{i:02}" for i in range(1, 40)]
assert Counter(r["status"] for r in c) == {
    "conflict_as_printed": 6,
    "conditional": 14,
    "unresolved": 10,
    "compatible": 9,
}
assert all(all(r.values()) for data in (c, v, p, e, s) for r in data)
assert {r["report"] for r in c} == {"pmid:" + m for m in set(full) | partial}
assert {r["record"] for r in v} == {r["report"].upper() for r in c}
for m in set(full) | partial:
    areas = {r["area"] for r in v if r["record"] == "PMID:" + m}
    assert areas == (
        {"text", "results", "tables", "figures", "linked sources", "supplements"}
        if m in full
        else {"text"}
    )
assert len({r["record"] for r in e}) == 9 and not {r["record"] for r in e} & {
    r["record"] for r in v
}
assert all(items[r["version"]]["url"] == r["source"] for r in e)
assert len(p) == 140 and sum(r["evidence"] == "linked" for r in p) == 32
for r in p:
    for k in ["source", "target"]:
        t = r[k]
        if t.startswith(("PMID:", "DOI:")):
            assert t.split(":", 1)[1] in ids
for q in items.values():
    assert q["url"].startswith(("https://", "http://")) and q["checked"]
    assert q.get("error") or len(q["sha256"]) == 64


def os_at_5(rows):
    # Conditional on printed years as times, no delayed entry, deaths before ties.
    survival = Fraction(1)
    for t in sorted({int(r["years"]) for r in rows if int(r["years"]) <= 5}):
        nrisk = sum(int(r["years"]) >= t for r in rows)
        events = sum(int(r["years"]) == t and r["status"] == "deceased" for r in rows)
        survival *= Fraction(nrisk - events, nrisk)
    return survival


assert [int(x["row"]) for x in s] == list(range(1, 11))
a = [int(x["age"]) for x in s]
d = [int(x["diameter_mm"]) for x in s]
assert (sum(a), median(a), sum(t < 40 for t in a), sum(t < 60 for t in a)) == (
    528,
    48.5,
    1,
    6,
)
assert (sum(d), median(d), min(d), max(d)) == (1065, 125, 15, 160)
assert Counter(x["side"] for x in s) == {"left": 2, "right": 7, "?": 1}
assert sum(x["atypia"] == "yes" for x in s) == 7
assert sum(x["adjuvant"] == "chemo + radio" for x in s) == 6
assert sum(x["sex"] == "M" for x in s) == 1
assert [r["row"] for r in s if r["status"] == "deceased"] == ["1", "4"]
assert [r["diagnosis"] for r in s if r["status"] == "metastases"] == [
    "Sarcoma in phylloides tumor"
]
assert s[7]["diagnosis"] == "Chondrosarcoma" and (s[7]["years"], s[7]["status"]) == (
    "5",
    "yes",
)
assert [r["procedure"] for r in s] == ["Mastectomy"] * 5 + ["Quadrantectomy"] * 5
assert (os_at_5(s), os_at_5(s[:5]), os_at_5(s[5:])) == (
    Fraction(9, 10),
    Fraction(4, 5),
    1,
)
# Sharma Ia sizes in mm, rounded from the printed cm values only.
sizes = [
    60,
    33,
    30,
    65,
    104,
    190,
    100,
    15,
    210,
    200,
    56,
    130,
    70,
    180,
    50,
    30,
    120,
    None,
    50,
    150,
    125,
]
assert sum(t is not None for t in sizes) == 20
s0 = sum(t for t in sizes if t is not None)
s1 = s0 - sizes[3] + 30
s2 = s1 + 55 - sizes[18] + 250 - sizes[19]
assert (s0, s1, s2) == (1968, 1933, 2038)
assert tuple(n / 200 for n in (s0, s1, s2)) == (9.84, 9.665, 10.19)
assert s0 - s1 == sizes[3] - 30
assert sizes[3] - (s0 - s1) <= 50 < sizes[3] <= 100
print(
    "39 checks. Series medians",
    median(a),
    "years and",
    median(d),
    "mm. Sharma single-change mean",
    s1 / 200,
    "cm.",
)

if len(sys.argv) > 1:
    from lxml import etree, html

    raw = Path(sys.argv[1])

    def xml(k):
        return etree.parse(str(raw / k))

    def norm(x):
        return " ".join("".join(x.itertext()).split()) if x is not None else ""

    def body(k):
        return norm(xml(k).find(".//body"))

    def web(k):
        return " ".join(html.fromstring((raw / k).read_bytes()).text_content().split())

    def js(k):
        return json.loads((raw / k).read_bytes())

    def pdf(k):
        return " ".join(
            subprocess.check_output(
                ["pdftotext", "-layout", str(raw / k), "-"], text=True
            ).split()
        )

    def tab(k, num=0):
        return [
            [norm(t) for t in r]
            for r in xml(k).findall(".//table")[num].findall(".//tr")[1:]
        ]

    n = 0
    for k, q in items.items():
        if "sha256" in q:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == q["sha256"], k
            n += 1
    for m, key in full.items():
        files = {z.text.split("/")[-1] for z in xml("l" + m).iter("{*}Key")}
        figs = {
            z.get("{http://www.w3.org/1999/xlink}href")
            for z in xml(key).findall(".//graphic")
        }
        assert files == figs | {
            key + ".1." + ext for ext in ["json", "pdf", "xml", "txt"]
        }
        assert figs <= set(items)
        assert not xml(key).findall(".//supplementary-material")
    for k in [
        "cr25663866",
        "cr26219853",
        "u39744503",
        "cr23084962",
        "update11917595",
        "cr433839",
        "crSlim",
        "cr2kennedy",
        "cr29159207",
        "u33113154",
        "u21347193",
        "cr20847886",
        "u24082599",
        "update23964821",
    ]:
        assert js(k)["message"]["total-results"] == 0
    for k in ["rplus", "srplus"]:
        assert not xml(k).findall(".//CommentsCorrections")
    for m in (
        list(full)
        + sorted(partial)
        + ["25821574", "21347193", "23964821", "24082599", "20847886"]
    ):
        page = js("c" + m)
        incoming = {
            "PMID:" + r["id"] for r in page.get("citationList", {}).get("citation", [])
        }
        assert len(incoming) == page["hitCount"]
        assert incoming <= {r["target"] for r in p if r["source"] == "PMID:" + m}
    ref = "PMC4315059"
    txt = body(ref)
    for z in [
        "section, 6.5×4.5×5 cm",
        "maximum diameter of 3 cm",
        "maximum diameter of ~3 cm",
        "two and half years",
        "2,950 mg per cycle",
    ]:
        assert z in txt, z
    assert "6.5x4.5x5 cm" in pdf(ref + "pdf")
    pt = tab(ref)
    assert len(pt) == 11 and all("Mastectomy" in r[5] for r in pt)
    assert Counter(r[1] for r in pt) == {"Male": 1, "Female": 10}
    assert sum("lymphadenectomy" in r[5] for r in pt) == 4
    assert sum("neoadjuvant" in r[5] for r in pt) == 1
    assert Counter(r[6] for r in pt) == {"Yes": 3, "NR": 7, "": 1}
    assert [r[2:4] for r in pt if "Gupta" in r[0]] == [["46", "Left"]] * 2
    assert [r[2] for r in pt if "2013" in r[0]] == ["24", "40"]
    assert "three months" in body("PMC4360354") and "lost follow-up" in body(
        "PMC4360354"
    )
    assert "local radiotherapy" in web("hPMC3477404")
    assert "further plan of chemotherapy" in norm(xml("PMC3042019").getroot())
    assert "Pasta V et al, Female 63 6.5 × 4.5 × 5" in pdf("ec0")
    assert re.search(
        "Pasta et al.*?2015 Italia Femenino 63 Derecha ND 6.5", pdf("scielop")
    )
    assert "II T1 N0 M0 G2, G3 IIIA T2 N0 M0 G2, G3" in web("pdq")
    st = tab("PMC9248243")
    assert "Maximum dimension" in st[0][5]
    assert [round(float(r[5]) * 10) if r[5] != "NA" else None for r in st[1:]] == sizes
    at = tab("PMC11685164")
    assert len(at) == 14 and at[11][4] == "6.5×4.5×5" and "Pasta" in at[11][0]
    assert sum("Neg" in r[6] for r in at) == 5
    assert at[10][-1] == "Lost to follow-up after 3 months"
    assert at[-1][-1] == "3months, NEM" and "lost to follow-up" in body("PMC11685164")
    sr = "PMC4518869"
    t1, t2, t3 = [tab(sr, i) for i in range(3)]
    assert len(t1) == len(t2) == len(t3) == 10
    for row, r1, r2, r3 in zip(s, t1, t2, t3):
        assert r1[3] == r3[1] and r1[4] == r3[2] and r1[0] == r3[0]
        assert list(row.values()) == r1 + [
            r2[1],
            "right" if "right" in r2[2] else "left" if "left" in r2[2] else "?",
            r2[3],
            r2[4],
            r3[3].split()[0],
            r3[4],
        ]
    for z in ["52.8", "101.6", "Chondrosarcoma 60", "3–5 cycles", "1.2014."]:
        assert z in pdf(sr + "pdf"), z
    assert "27283169" in norm(xml(sr).findall(".//ref")[23])
    assert "25663866" in norm(xml(sr).findall(".//ref")[26])
    ab = {
        norm(z.find(".//PMID")): norm(z.find(".//Abstract"))
        for k in ["rplus", "mixedpub"]
        for z in xml(k).iter("PubmedArticle")
    }
    for i, z in [
        ("10506627", "87%"),
        ("18023492", "55%"),
        ("18723152", "67%"),
        ("12829679", "62%"),
        ("11917595", "frozen section"),
        ("433839", "5.5 and 25 cm"),
        ("23084962", "21%"),
    ]:
        assert z in ab[i], i
    assert "Version 2.2016" in norm(xml("mixedpub").getroot())
    assert "21% showed nodal metastasis" in web("rakrepo")
    slim = pdf("fullslim")
    assert "Primary Chondrosarcoma Of The Breast: A Case Report" in slim
    assert (
        "WMC00553" in slim
        and "07-Sep-2010" in slim
        and "development of lung metastasis" in slim
    )
    assert "article_view/553" in js("regSlim")["message"]["resource"]["primary"]["URL"]
    assert "MC00553" in norm(xml("PMC5389100").getroot())
    print(n, "hashed receipts and source anchors passed")
