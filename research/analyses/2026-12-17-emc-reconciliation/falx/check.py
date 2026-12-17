"""Run without arguments or pass the directory of downloaded sources."""

import csv
import hashlib
import json
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

here = Path(__file__).resolve().parent


def rows(name):
    with (here / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


cs, cv, ps = map(rows, ["checks", "coverage", "passages"])
assert len(cs) == 65 and len(cv) == 78 and len(ps) == 8
assert [c["id"] for c in cs] == [f"falx-{n:02}" for n in range(1, 66)]
assert all(all(c.values()) for c in cs + cv + ps)
assert {c["status"] for c in cs} == {
    "compatible",
    "conditional",
    "conflict_as_printed",
    "unresolved",
}
assert {v["record"] for v in cv} == {c["report"].replace("pmid:", "PMID:") for c in cs}
for k in [
    "PMID:37361584",
    "PMID:42621976",
    "PMID:33560624",
    "10.5455/ajrms.281691",
    "10.11648/j.rs.20230801.13",
]:
    assert {v["area"] for v in cv if v["record"] == k} == {
        "tables",
        "figures",
        "text",
        "results",
        "supplements",
        "linked sources",
    }
s = json.loads((here / "sources.json").read_text())
assert all(c["report"].removeprefix("pmid:") in s["identifiers"] for c in cs)
it = s["items"]
assert all(e["url"].startswith(("http://", "https://")) for e in it.values())
assert it["rs2corig"]["sha256"] == it["rscorig"]["sha256"]
assert len([k for k in it if k.startswith("PMC10288519f")]) == 3
assert len([k for k in it if k.startswith("PMC13489216f")]) == 8

# Cai Tables 2,4,5. Each tuple is gross vs subtotal, survival months, died, grade.
data = {
    2: (1, 12, 0, 1),
    3: (1, 4, 0, 2),
    4: (0, 15, 1, 3),
    5: (0, 13, 1, 3),
    7: (1, 3, 1, 3),
    9: (0, 7, 0, 2),
    10: (1, 5, 0, 1),
    11: (1, 9, 0, 1),
    12: (0, 24, 0, 1),
    13: (1, 38, 0, 1),
    14: (1, 29, 0, 1),
}


def survival(group, month):
    times = [(m, d) for g, m, d, _ in data.values() if g == group]
    p = Fraction(1)
    for event in sorted({m for m, d in times if d and m <= month}):
        risk = sum(m >= event for m, d in times)
        p *= 1 - Fraction(times.count((event, 1)), risk)
    return p


assert set(range(1, 15)) - set(data) == {1, 6, 8}
assert all((grade == 3) == bool(dead) for g, m, dead, grade in data.values())
assert [survival(1, m) for m in (12, 15)] == [Fraction(6, 7)] * 2
assert [survival(0, m) for m in (12, 15)] == [1, Fraction(1, 3)]
assert 560 - 161 - 325 - 46 == 28 and 44 - 19 == 25
assert 33 not in {round(100 * n / 8) for n in range(9)}
assert 44 + 16 == 60 and 6 * 5 == 30
assert 23 * 2 == 46 and 72 * 15 == 1080 and round(500 / 72, 2) == 6.94
assert 254 > 10 * 25
assert 22.0 not in {round(n * 100 / 9, 1) for n in range(10)}
assert round(2 * 100 / 9, 1) == 22.2
print(
    len(cs),
    "checks,",
    len(cv),
    "coverage entries,",
    len(ps),
    "citation contexts. Mixed sarcoma time sensitivity verified.",
)


def verify(raw):
    from lxml import etree, html

    def norm(elem):
        return " ".join("".join(elem.itertext()).split())

    def xml(k):
        return etree.parse(str(raw / k))

    def web(k):
        return html.fromstring((raw / k).read_text(encoding="utf8"))

    def pdf(k):
        return " ".join(
            subprocess.check_output(["pdftotext", "-layout", str(raw / k), "-"])
            .decode()
            .split()
        )

    def js(k):
        return json.loads((raw / k).read_bytes())

    for k, v in it.items():
        if v.get("sha256"):
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
    assert [len(js("oc" + str(i))) for i in range(8)] == [0, 0, 54, 6, 0, 5, 0, 0]
    for k in ("up4", "up5", "up6", "msDOI", "upms2", "mdnotice", "uone", "utwo"):
        assert js(k)["message"]["total-results"] == 0
    r1, r2 = [js(k)["message"] for k in ("crossms", "crossms2")]

    def signature(r):
        return r["title"], [a["family"].lower() for a in r["author"]]

    assert signature(r1) == signature(r2) and len(r1["author"]) == 4
    r = pdf("real2")
    assert "Published 22 October 2017" in r and "44 Gy" in r and "16 Gy" in r
    assert any(
        "Rashed" in norm(t) and "60 Gy in 30 fractions" in norm(t)
        for t in xml("PMC8426030").iter("tr")
    )
    assert "100% of the chordomas stained positively for cytokeratin, vimentin" in norm(
        xml("pmra0").getroot()
    )
    lu = pdf("rs2corig")
    assert (
        "six-week exercise" in lu
        and "four-week intervention" in lu
        and "22.2" in lu
        and "22.0" in lu
    )
    assert "Fatigue" in pdf("qsc")
    ru = web("md")
    table = [
        [norm(c) for c in tr.xpath("./td|./th")] for tr in ru.xpath("//table//tr")
    ][1:]
    assert (
        len(table) == 26 and sum(int(row[2]) for row in table if row[2].isdigit()) == 26
    )
    assert [row[1] for row in table if row[6] == "Миксоидная"] == [table[1][1]]
    assert "Salcman" in table[1][1] and table[1][5] == table[1][-1] == "Нет данных"
    assert "только лучевое лечение" in norm(ru) and "44% по сравнению с 9%" in norm(ru)
    assert "при типичном подтипе ХС составили 86" in norm(ru)
    ref = xml("rrp0").xpath('//PubmedArticle[MedlineCitation/PMID="29783007"]')[0]
    assert "Mesenchymal" in norm(
        ref.find(".//ArticleTitle")
    ) and "86%, 53%, and 42%" in norm(ref.find(".//Abstract"))
    recurrence = norm(web("blo1"))
    for text in [
        "44% versus 9%",
        "19% versus 44%",
        "19% versus 9%",
        "46 patients underwent radiation therapy alone",
        "eight patients had a grade III",
    ]:
        assert text in recurrence, text
    assert "25% versus [vs.] 9%" in norm(xml("PMC3795514").find(".//body"))
    guat = norm(xml("PMC13489216").find(".//body"))
    for text in [
        "500 mg per dose (at 72 kg weight, 15 mg per kg per dose)",
        "254 µg/dL",
        "23 sessions of 2 Gy",
        "Pre-operative T1-weighted image of the same patient after surgery",
        "45 × 40 mm",
        "conventional chondrosarcoma",
    ]:
        assert text in guat, text
    assert "500 mg per dose (at 72 kg weight, 15 mg per kg per dose)" in pdf(
        "PMC13489216pdf"
    )
    cai = xml("PMC10288519")
    assert "deletions of SMARCB1 were found in case 3" in norm(cai.find(".//body"))
    assert "BLMT" in pdf("PMC10288519pdf")
    t1, t2, t3, t4, t5 = [
        {
            int(row[0]): row
            for row in ([norm(c) for c in tr] for tr in list(t.iter("tr"))[1:])
        }
        for t in cai.iter("table-wrap")
    ]
    assert all(len(t) == 14 for t in [t1, t2, t3, t4]) and len(t5) == 11
    for symptom, count in [("headache", 7), ("dizziness", 4)]:
        assert sum(symptom in r[4].lower() for r in t1.values()) == count
    assert t2[2][-2] == "20" and t2[3][-2] == "25" and "PBRM1" in t2[10][-1]
    assert sorted(i for i, r in t4.items() if "fish-meat" in r[3].lower()) == [4, 7, 8]
    assert Counter(r[5] for r in t3.values()) == {
        "NA": 4,
        "Garland-like enhancement": 1,
        "inhomogeneous enhancement": 7,
        "non-enhanced": 2,
    }
    for i in [2, 3, 4]:
        assert sorted(Counter(r[i] for r in t3.values()).values()) == [1, 3, 4, 6]
    for i, r in t5.items():
        state, m = r[-1].split(",")
        assert data[i] == (
            int("gross" in t4[i][2]),
            int(m),
            int(state == "Dead"),
            int(t2[i][2][-1]),
        ), (i, data[i], r, t2[i])
    for p in ps:
        x = xml(p["source"])
        rid = p["ref_id"]
        assert "1195467" in norm(x.xpath("//ref[@id=$rid]", rid=rid)[0])
        assert len(x.xpath("//body//xref[@rid=$rid]", rid=rid)) == int(p["body_links"])
    print("Source checks and hashes passed.")


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
