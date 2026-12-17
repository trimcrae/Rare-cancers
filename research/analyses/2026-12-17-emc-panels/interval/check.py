"""Replay within-paper arithmetic and linked source checks."""

import csv
import hashlib
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path

base = Path(__file__).resolve().parent
sources = json.loads((base / "sources.json").read_text())["items"]


def read(name):
    with (base / name).open() as file:
        return list(csv.DictReader(file))


def decline(before, after):
    return [round(100 * (1 - b / a), 1) for a, b in zip(before, after, strict=True)]


assert decline([9.5, 12.9, 21], [5.2, 6.6, 14]) == [45.3, 48.8, 33.3]
assert decline([35, 15], [16, 6]) == [54.3, 60]
assert 7000 / 35 == 200 and 4400 / 200 == 22 and 5000 / 200 == 25
assert [round(n / 42 * 100, 2) for n in [19, 20, 2]] == [45.24, 47.62, 4.76]
ages = [49, 32, 26, 10, 48, 88, 67, 35, 40, 63, 22, 67, 71, 48, 17, 44, 37]
assert (sum(ages), sum(ages[:-1]), min(ages), max(ages)) == (764, 727, 10, 88)
assert [round(100 * n / 23) for n in [16, 14, 8]] == [70, 61, 35]
# Conditional sensitivity only, from compare/check.py coordinates. Tick first at x=412.
xs = [252, 260, 305, 315, 325, 349, 370, 412, 501, 697]
ticks = [234, 398, 412, 557, 688, 786, 894, 938, 1048]
timeline = sorted([(x, 1) for x in xs] + [(x, 0) for x in ticks])


def half(exclude=()):
    risk = len(timeline) - len(exclude)
    s = Fraction(1)
    for i, (x, event) in enumerate(timeline):
        if i in exclude:
            continue
        if event:
            s *= Fraction(risk - 1, risk)
            if s <= Fraction(1, 2):
                return round((x - 183) * 48 / 1003, 2)
        risk -= 1
    return None


assert half() == 15.22
scenarios = Counter(half(skip) for skip in combinations(range(19), 4))
print("Figure 1D hypothetical crossings in months", scenarios)
assert scenarios == {15.22: 1443, 24.6: 1023, 10.96: 960, 8.95: 330, None: 120}
assert sum(scenarios.values()) == 3876 and 19 - 11 == 8 and 9 - 8 == 1
assert round((0.17 - 0.03) * 100) == 14
checks = read("checks.csv")
coverage = read("coverage.csv")
links = read("passages.csv")
assert [r["id"] for r in checks] == [
    f"interval-{i:02}" for i in range(1, len(checks) + 1)
]
for m in [26848421, 33308312, 31909032, 20658218]:
    assert {r["area"] for r in coverage if r["record"] == f"PMID:{m}"} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
for rows in (checks, coverage, links):
    assert all(all(r.values()) for r in rows)
for k in ["PMC4727951up", "oxoaUP", "PMC6933961up", "kapup", "oxup", "updates0"]:
    assert "updates:" in sources[k]["url"]
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    for key, receipt in sources.items():
        if receipt.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest()
                == receipt["sha256"]
            ), key

    def txt(k):
        return (raw / k).read_text()

    def data(k):
        return json.loads(txt(k))

    def doc(k):
        return ET.parse(raw / k).getroot()

    def norm(p):
        return " ".join("".join(p.itertext()).split())

    def plain(s):
        return html.unescape(re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", s))).strip()

    for k in ["PMC4727951up", "oxoaUP", "PMC6933961up", "kapup", "oxup", "updates0"]:
        assert data(k)["message"]["total-results"] == 0
    for k, count, refs in [
        ("PMC4727951", 5, 10),
        ("PMC7731621", 6, 28),
        ("PMC6933961", 3, 46),
    ]:
        art = doc(k)
        assert len(list(art.iter("fig"))) == count
        assert len(list(art.iter("ref"))) == refs
        assert len(list(art.iter("supplementary-material"))) == 0
        files = [p.text for p in doc(k + "list").iter() if p.tag.endswith("Key")]
        assert sum(v.endswith(".jpg") for v in files) == count
    neck = norm(doc("PMC4727951").find("body")).lower()
    assert all(
        x in neck
        for x in [
            "7000",
            "4400",
            "21 cm",
            "14 cm",
            "grade 3 mucositis",
            "grade 3 radiation dermatitis",
            "doxorubicin",
            "complete clinical response",
        ]
    )
    assert "ifosfamide" not in neck and "lung" not in neck
    shoulder = norm(doc("PMC7731621").find("body"))
    assert all(
        x in shoulder
        for x in [
            "35 × 15",
            "16 × 6",
            "23.5 × 10 × 3.5",
            "more than half of all patients",
        ]
    )
    assert "26848421" in norm(doc("PMC7731621").find(".//ref[@id='CR3']"))
    abstracts = {
        a.findtext(".//PMID"): norm(a.find(".//Abstract"))
        for k in ["refs", "parot", "kapedge", "oxpm", "kaprefs"]
        for a in doc(k).iter("PubmedArticle")
        if a.find(".//Abstract") is not None
    }
    assert "all patients but one" in abstracts["1451062"]
    assert "49-year-old man" in abstracts["19711588"]
    table = [[norm(q) for q in p][-5:] for p in doc("PMC6933961").iter("tr")][1:]
    assert len(table) == 42
    assert table[30][0] == "94/male" and table[0] == table[13]
    assert Counter(r[0].split("/")[-1] for r in table) == {
        "male": 25,
        "female": 15,
        "UV": 2,
    }
    assert sum(36 <= int(r[0].split("/")[0]) <= 66 for r in table if "/" in r[0]) == 19
    assert sum(r[2].startswith("Surg") for r in table) == 30
    assert sum(r[4].startswith("Yes") for r in table) == 8
    assert "56-year-old female" in norm(doc("PMC6933961"))
    text = txt("pagePMC2923303")
    krows = [plain(s) for s in re.findall(r"<tr\b.*?</tr>", text, re.DOTALL)][1:]
    obs = [re.search(r"([MF]),\s*(\d+)", row).groups() for row in krows]
    assert [int(y) for x, y in obs] == ages and sum(x == "M" for x, y in obs) == 9
    assert sum(bool(re.search(r"AWD|FOD|Multiple rec", r)) for r in krows) == 8
    assert "Kotil" in krows[8] and "T12" in abstracts["16283441"]
    assert "70 cGy" in plain(text) and "the remaining less than 2/10 HPF" in plain(text)
    assert "Eight tumors had more than two mitotic figures" in plain(txt("oliveira"))
    assert "49" in krows[0]
    assert "0.17" in abstracts["23110811"] and "0.03" in abstracts["23110811"]
    assert "within 3 months" in norm(doc("PMC13158947"))
    assert data("arfig") == [] and data("ardatac")["data"] == []
    assert "Zaki" in data("childrefs")["message"]["reference"][21]["author"]
    assert any(
        "ifosfamide" in str(s["contexts"])
        and s["citingPaper"]["externalIds"].get("PubMed") == "30776935"
        for s in data("PMC4727951sem")["data"]
    )
print("Verified", len(checks), "comparisons and", len(coverage), "coverage rows.")
