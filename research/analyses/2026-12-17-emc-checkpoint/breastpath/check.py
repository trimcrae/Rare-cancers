"""Recompute counts and, when available, verify the external public receipts."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

D = Path(__file__).resolve().parent


def read(k):
    with (D / (k + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def counts(rows, k):
    return Counter(r[k] for r in rows)


def deci(rows, k):
    vals = [r[k] for r in rows if r[k] not in ("NA", "ND")]
    return len(vals), sum(round(float(v) * 10) for v in vals)


def stage(cm, g):
    if g == "?":
        return None
    if g.startswith("1"):
        return "IA" if cm <= 5 else "IB"
    if cm <= 5:
        return "II"
    if cm <= 10:
        return "IIIA"
    return "IIIB"


a, b = read("rows"), read("spanish")
c, h = read("checks"), read("coverage")
sources = json.loads((D / "sources.json").read_text())


def canon(r):
    return r.replace("PMID:", "pmid:").removeprefix("DOI:")


assert len(c) == 49 and [r["id"] for r in c] == [
    f"breastpath-{i:02}" for i in range(1, 50)
]
assert len(set(counts(c, "report"))) == 6
assert set(counts(c, "report")) == set(map(canon, counts(h, "record")))
for v in counts(h, "record"):
    assert {r["area"] for r in h if r["record"] == v} == {
        "text",
        "figures",
        "tables",
        "supplements",
        "results",
        "linked sources",
    }
assert len(read("passages")) == 15
assert len(a) == 21 and len(b) == 22
assert sorted(int(r["sharma_b"]) for r in a) == list(range(1, 22))
assert [int(r["sharma_b"]) for r in a[-4:]] == [21, 18, 19, 20]
assert sorted(int(r["cong"]) for r in a if r["cong"]) == list(range(1, 19))
assert counts(a, "sex") == {"Female": 19, "Male": 2} and counts(a, "side") == {
    "Right": 12,
    "Left": 8,
    "NA": 1,
}
assert deci(a, "age") == (21, 10990) and deci(a, "cm") == (20, 1968)
assert 1968 - (50 + 150) + (55 + 250) == 2073
assert counts(a, "imaging")["True"] == counts(a, "followup")["True"] == 13
assert counts(a, "operation")["mastectomy"] == 19
assert counts(a, "chemo")["yes"] == 5 and counts(a, "rt")["yes"] == 6
assert sum(t["chemo"] == t["rt"] == "yes" for t in a) == 2
assert a[9]["rt"] == "NA" and b[9]["RT"] == "yes"
assert (deci(b, "age"), deci(b, "cm"), deci(b, "months")) == (
    (22, 12230),
    (22, 2188),
    (16, 2020),
)
assert counts(b, "stage") == {"IB": 4, "II": 5, "IIIA": 5, "IIIB": 7, "IV": 1}
assert counts(b, "side") == {"Derecha": 12, "Izquierda": 9, "ND": 1}
assert counts(b[:-1], "RT")["yes"] == 6
assert sum(r["RT"] == "yes" and r["follow_months"] == "ND" for r in b) == 3
disagreements = {}
for r in b:
    g = stage(float(r["cm"]), r["grade"])
    if r["sharma_a"]:
        assert r["age"] == a[int(r["sharma_a"]) - 1]["age"]
    if r["stage"] != "IV" and g and g != r["stage"]:
        disagreements[int(r["table1"])] = g
assert disagreements == {6: "II", 10: "IIIB", 13: "IIIA", 14: "IB"}
print(
    "Six readings,",
    len(c),
    "checks, 21 and 22 table entries. Conditional N0 M0 differences",
    disagreements,
)


def receipts(root):
    from lxml import etree, html

    def xml(k):
        return etree.parse(str(root / k))

    def norm(t):
        return " ".join("".join(t.itertext()).split())

    def web(k):
        return norm(html.fromstring((root / k).read_bytes()))

    def pdf(k):
        return " ".join(
            subprocess.check_output(["pdftotext", "-layout", str(root / k), "-"])
            .decode()
            .split()
        )

    def js(k):
        return json.loads((root / k).read_bytes())

    n = 0
    for k, v in sources["items"].items():
        if v.get("sha256"):
            assert hashlib.sha256((root / k).read_bytes()).hexdigest() == v["sha256"], k
            n += 1
    for k in ("up35775709", "up28402910", "fup2", "supd", "spupd"):
        assert js(k)["message"]["total-results"] == 0
    for k, num in (("PMC9248243", 5), ("PMC5389100", 4), ("PMC5137636", 6)):
        assert len(xml(k).findall(".//fig")) == num and not xml(k).findall(
            ".//supplementary-material"
        )
    rows = [[norm(t) for t in row] for row in xml("PMC9248243").findall(".//body//tr")]
    left, right = rows[2:23], rows[25:]
    assert len(left) == len(right) == 21
    assert [
        sum(q in r[8].lower() for r in left) for q in ("core", "fnac", "incisional")
    ] == [7, 8, 5]
    assert [r[0] for r in right if r[3] == "Pathologically positive"] == ["13"]
    assert "p53(80%)/Ki67(40%)" in left[1][9]
    for r, t in zip(a, left, strict=True):
        z = right[int(r["sharma_b"]) - 1]
        assert [
            r[k] for k in ("sharma_a", "case", "age", "sex", "side", "cm", "months")
        ] == t[:4] + [t[4].split()[0]] + t[5:7]
        assert (t[7] != "NA") == (r["imaging"] == "True")
        assert ("mastectomy" in z[2].lower()) == (r["operation"] == "mastectomy")
        assert (z[6] != "NA") == (r["followup"] == "True")
        for key, i in (("chemo", 4), ("rt", 5)):
            assert (z[i] if z[i] in ("NA", "No") else "yes") == r[key]
    assert (
        "Rao" in left[17][1]
        and "Rao" in right[20][1]
        and "Beltaos" in right[17][1]
        and "Lung" in right[17][6]
    )
    assert "24 months" in right[2][6] and "12th month" in norm(
        xml("PMC5389100").getroot()
    )
    assert "15 months" in norm(xml("PMC5137636").getroot())
    assert "two and half years" in norm(xml("PMC4315059").getroot())
    assert "subsequent local radiotherapy" in web("hPMC3477404")
    assert "further plan of chemotherapy" in norm(xml("PMC3042019").getroot())
    assert "chest wall" in norm(xml("pm").getroot())
    assert "censored at the time of surgery" in norm(xml("PMC3879193").getroot())
    g = pdf("ec0")
    for token in [
        "PFS was 8 (range 2-10) months [32]",
        "(PR) = 4 (40%)",
        "5 × 5 × 5.5",
        "15 × 20 × 25",
        "P53 (+80%), Ki67 (+40%)",
    ]:
        assert token in g, token
    assert "compatibles con metástasis pulmonares y óseas" in web("sen")
    assert (
        "mucin (19, 20)" in web("fbar")
        and js("fbart")["message"]["reference"][18]["author"] == "Cong"
    )
    assert not js("sso")["data"] and not js("soc") and not js("spanupd")
    q = (
        web("scieloh")
        .split("Kennedy et al. (11) 1967", 1)[1]
        .split("table_chartTabla 2", 1)[0]
    )
    assert [
        q.count(x)
        for x in (
            "Mastografía",
            "Mastografía y USG",
            "BAG",
            "BAAF",
            "Incisional",
            "BAV",
            "Vimentina+",
            "S100+",
            "RE/RP/Her2",
        )
    ] == [14, 7, 8, 5, 5, 1, 10, 8, 8]
    t = re.findall(
        r"(Femenino|Masculino)\s+(\d+)\s+(Derecha|Izquierda|ND)\s+(ND|\d+)\s+([\d\.]+)",
        pdf("scielop"),
    )
    assert t == [tuple(r[k] for k in ("sex", "age", "side", "months", "cm")) for r in b]
    s = re.findall(
        r"(ND|[123]\*?) (I B|II|III A|III B|IV) (?:Mastectomía|Cirugía|Cuadrantectomía)",
        q,
    )
    assert [(x.replace("ND", "?"), y.replace(" ", "")) for x, y in s] == [
        (r["grade"], r["stage"]) for r in b
    ]
    pdq = web("pdq")
    assert (
        "Tumor ≤5 cm" in pdq
        and ">5 cm and ≤10 cm" in pdq
        and ">10 cm and ≤15 cm" in pdq
        and "Any T Any N M1 Any G" in pdq
    )
    print(n, "receipts, source tables, reference and event anchors verified")


if len(sys.argv) > 1:
    receipts(Path(sys.argv[1]))
