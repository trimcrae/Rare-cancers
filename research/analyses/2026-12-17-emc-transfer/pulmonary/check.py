import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as E

here = Path(__file__).resolve().parent


def norm(e):
    return " ".join("".join(e.itertext()).split()) if e is not None else ""


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def verify(raw):
    book = json.loads((here / "sources.json").read_text())
    for key, r in book["items"].items():
        if r.get("sha256"):
            assert (
                hashlib.sha256((raw / key).read_bytes()).hexdigest() == r["sha256"]
            ), key
    return book


def extract(d):
    table = d.findall(".//table-wrap")[1]
    tr = table.findall(".//tr")[1:]
    for j, r in enumerate(tr, 1):
        name, age, sym, size, tx, end = map(norm, r)
        if name:
            ref = int(name.split()[-1])
        cm = [
            float(i.replace(",", "."))
            for i in re.findall(r"\d+(?:[,.]\d+)?", size.split("Recurrence")[0])
        ]
        yield {
            "row": j,
            "ref": ref,
            "male": int(age.endswith("/M")),
            "weight_loss": int("weight loss" in sym.lower()),
            "no_symptoms": int(sym.lower() == "no symptoms"),
            "resp_only": int("no respiratory" in sym.lower()),
            "lul_initial": int(size.startswith("LUL")),
            "lul_any": int("LUL" in size),
            "first_cm": cm[0] if cm else "",
            "largest_cm": max(cm) if cm else "",
            "operation": int("Operation" in tx),
            "operation_only": int(tx == "Operation"),
            "tx_unknown": int(tx == "No data"),
            "outcome_missing": int(end.lower() in ["no data", "no follow-up"]),
            "recurrence": int("recurrence" in (size + tx + end).lower()),
            "outcome_recurrence": int("recurrence" in end.lower()),
            "metastasis": int("metasta" in end.lower()),
            "death": int("death" in end.lower()),
        }


r = read("rows.csv")


def ids(k):
    return {int(e["row"]) for e in r if int(e[k])}


assert len(r) == 46 and len({e["ref"] for e in r}) == 45
assert [
    len(ids(k))
    for k in [
        "male",
        "weight_loss",
        "no_symptoms",
        "resp_only",
        "lul_initial",
        "lul_any",
        "operation",
        "operation_only",
    ]
] == [25, 4, 11, 1, 13, 16, 37, 33]
assert ids("tx_unknown") == {9, 40}
assert 40 not in ids("male") and 13 not in ids("weight_loss")
assert round(100 * (len(ids("male")) + 1) / 46, 1) == 56.5
assert round(100 * (len(ids("weight_loss")) + 1) / 46, 1) == 10.9
for k, mu in [("first_cm", 7.006), ("largest_cm", 7.3)]:
    z = [float(e[k]) for e in r if e[k]]
    assert len(z) == 35 and round(sum(z) / len(z), 3) == mu
a = ids("operation")
b = a - ids("outcome_missing")
u = ids("recurrence") | ids("metastasis")
assert len(b) == 26 and len(a) == 37 and ids("death") & a == {13}
assert ids("recurrence") == {10, 16, 23, 24}
assert ids("metastasis") == {13, 17, 24, 35, 37, 42}
assert u <= a and len(u) == 9 and len(b & u) == 8
assert ids("outcome_recurrence") == {23}
assert [
    round(100 * i / j, 1)
    for i, j in [(37, 46), (37, 44), (7, 37), (9, 37), (8, 26), (8, 37)]
] == [80.4, 84.1, 18.9, 24.3, 30.8, 21.6]
assert round((28 + 11 + 4.5 * 12 + 21 + 8 + 6 * 7 * 12 / 365.25) / 6, 2) == 20.56
cs = read("checks.csv")
assert len(cs) > 20 and [x["id"] for x in cs] == [
    f"pulmonary-{j:02d}" for j in range(1, len(cs) + 1)
]
assert all(x["report"] == "10.1177/17534666251406045" and all(x.values()) for x in cs)
assert {x["area"] for x in read("coverage.csv")} == {
    "text",
    "tables",
    "figures",
    "linked sources",
    "supplements",
    "results",
}
assert [int(x["ref"]) for x in read("passages.csv")] == list(range(1, 58))
if len(sys.argv) > 1:
    raw = Path(sys.argv[1])
    verify(raw)

    def xml(k):
        return E.parse(raw / k).getroot()

    def body(k):
        return norm(xml(k))

    d = xml("PMC12722692")
    assert r == [{k: str(v) for k, v in row.items()} for row in extract(d)]
    assert len(d.findall(".//table-wrap")) == 2 and len(d.findall(".//fig")) == 5
    assert len(d.findall(".//ref-list/ref")) == 57
    assert "21 months" in norm(d)
    cells = [
        [norm(v) for v in tr] for tr in d.findall(".//table-wrap")[1].findall(".//tr")
    ]
    for j, token in {
        13: "Death 8 Months",
        17: "28 Months",
        23: "11 Months",
        24: "4.5 Years",
        34: "3 Years disease-free",
        35: "21 Months",
        37: "8 Months",
        41: "8 Months stable disease",
        42: "6 Weeks",
        46: "No data",
    }.items():
        assert token in cells[j][-1]
    assert cells[40][1].endswith("/W") and "no data" in cells[39][3]
    assert "41-year-old man" in body("PMC8384390")
    assert "6 weeks after resection" in body(
        "PMC11551805"
    ) and "Biopsy of this lesion showed metastatic MC" in body("PMC11551805")
    assert "0.94 (95% CI 0.86 to 0.97)" in body(
        "PMC7310032"
    ) and "0.89 (95% CI 0.82 to 0.93)" in body("PMC7310032")
    assert "1. Hyaline2. Myxoid3. Myxoid4. Hyaline" in body("PMC7049877")
    assert "left main bronchus" in (raw / "text34").read_text()
    ab = {
        norm(e.find(".//PMID")): norm(e.find(".//Abstract"))
        for e in xml("meta").findall("PubmedArticle")
    }
    for key, term in [
        ("2635354", "weight loss"),
        ("17681099", "After chemotherapy"),
        ("6478685", "two cases"),
        ("1636438", "Three years"),
        ("21496864", "45 days"),
    ]:
        assert term in ab[key]
    assert "23.1%" in body("trialnew") and "NCT02073994" in body("trialnew")
    assert (
        json.loads((raw / "registry").read_text())["protocolSection"][
            "identificationModule"
        ]["nctId"]
        == "NCT02073994"
    )
    assert "t(9;17)" in body("genetics2")
    for k in ["updateR", "updates25"]:
        assert json.loads((raw / k).read_text())["message"]["total-results"] == 0
    assert json.loads((raw / "pmreader").read_text())["message"]["total-results"] == 7
    assert all(
        "is-review-of" in x["relation"]
        for x in json.loads((raw / "pmreader").read_text())["message"]["items"]
    )
    wen = xml("PMC10198077")
    outcome = norm(wen.find('.//sec[title="OUTCOME AND FOLLOW-UP"]'))
    assert (
        outcome.index("stable condition")
        < outcome.index("progressive disease")
        < outcome.index("temozolomide")
        < outcome.index("condition was stable")
    )
    assert "April to July 2022" in norm(wen.find('.//sec[title="TREATMENT"]'))
    assert "three years and is alive" in norm(
        xml("PMC4114614").find('.//sec[title="Case 1"]')
    )
    assert "Resected 5 cm" in norm(xml("PMC7049877").findall(".//fig")[2])
    assert round(3 * 100 / 13, 1) == 23.1 and "7.4 months" in body("trialnew")
    assert all(
        json.loads((raw / k).read_text())["message"]["total-results"] == 0
        for k in ["updates3", "updates34", "updates49", "wenupd"]
    )
    assert all((raw / x["file"]).is_file() for x in read("passages.csv"))
    assert (raw / "wen3").read_bytes().startswith(bytes.fromhex("ffd8"))
    if "--pdf" in sys.argv[2:]:
        import fitz

        def page(key, i):
            with fitz.open(raw / key) as doc:
                return " ".join(doc[i - 1].get_text().split())

        assert "followed-up for three years" in page(
            "pdf37", 2
        ) and "recurrence-free" in page("pdf37", 2)
        assert "21 months after the first operation" in page(
            "pdf24", 2
        ) and "no local recurrence" in page("pdf24", 3)
        assert "Eleven months after" in page("alt47", 1) and "46 months" in page(
            "alt47", 1
        )
        assert "CARE Checklist" in page("reviewsupp", 1)
    print("Source receipts, printed counts and linked checks verified")
print(len(cs), "checks, 46 case rows, 57 linked references")
