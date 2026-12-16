"""Audit two article families and verify transcribed cells against archived sources."""

import csv
import hashlib
import json
import sys
from itertools import combinations
from math import isclose
from pathlib import Path
from xml.etree import ElementTree as E

from scipy.stats import chi2_contingency, fisher_exact

here = Path(__file__).resolve().parent


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


images = read("imaging.csv")
meta = json.loads((here / "sources.json").read_text())
assert all(
    r["report"] in {v["doi"] for v in meta["identifiers"].values()}
    for r in read("checks.csv")
)


def group(field, needle=""):
    return {
        int(r["case"])
        for r in images
        if r[field] != "/" and needle.lower() in r[field].lower()
    }


def imaging():
    age = [int(r["age"]) for r in images]
    sizes = [max(map(float, r["size_cm"].split("x"))) for r in images]
    assert len(age) == 13 and (min(age), max(age), sum(age)) == (28, 65, 597)
    assert (
        round(sum(age) / len(age), 1) == 45.9
        and sum(r["sex"] == "F" for r in images) == 7
    )
    assert (min(sizes), max(sizes)) == (1.5, 12) and isclose(sum(sizes), 74.6)
    assert round(sum(sizes) / 13, 2) == 5.74
    assert [(i, round(sum(sizes[:i]) / i, 1), max(sizes[:i])) for i in (9, 11)] == [
        (9, 5.5, 8.9),
        (11, 5.3, 8.9),
    ]
    groups = list(combinations(range(13), 9))
    matches = [g for g in groups if round(sum(age[i] for i in g) / 9, 1) == 41.9]
    assert len(groups) == 715 and len(matches) == 1
    dims = [sizes[i] for i in matches[0]]
    assert round(sum(dims) / 9, 1) == 6.6 and max(dims) == 12
    ct, mr = group("CT"), group("T1")
    assert mr == group("T2") and ct | mr == set(range(1, 14))
    assert ct & mr == {4, 9, 12, 13} and len(ct) == 13 - 10 + 4 == 7
    assert ct - group("CT_enhanced") == {9}
    assert group("CT_enhanced", "<10") == {2, 6, 10, 13}
    assert group("CT_enhanced", "Moderate") == {4, 12}
    assert group("CT", "calcification") == {4, 12}
    assert mr - group("MRI_enhanced") == {7, 13}
    assert len(group("MRI_enhanced", "septation")) == 5
    assert len(group("T2", "lobulated")) == 7 and len(group("T2", "high")) == 9
    assert group("T1", "Slight low") | group("T1", "Iso") == {1, 3, 4, 7, 8, 9, 11, 13}
    assert (
        images[9]["sex"] == "F"
        and len(group("age", "48")) == 1
        and isclose(19 - 16.2, 2.8)
    )
    assert 5 + 4 == 9 and 4 + (13 - 9) == 8 and 19 < 2 * 12 and 4 * 12 > 33
    assert round(40 / 83 * 100) == 48 and round(35 / 76 * 100) == 46
    print(
        "Zhang CT",
        sorted(ct),
        "MRI",
        sorted(mr),
        "mean age and max size",
        sum(age) / 13,
        sum(sizes) / 13,
    )


def wounds():
    assert (94 - 88, 96 - 94) == (6, 2)
    a, b = 31 / 88, 16 / 94
    assert [round(100 * q) for q in (a, b, a - b)] == [35, 17, 18]
    assert round(fisher_exact([[31, 57], [16, 78]]).pvalue, 2) == 0.01
    assert 393 - 27 == 366 and 85 - 8 == 77
    assert [
        round(100 * u / v, 1)
        for u, v in [
            (85, 366),
            (77, 366),
            (77, 85),
            (15, 109),
            (221, 366),
            (221, 393),
            (114, 257),
            (114, 221),
        ]
    ] == [23.2, 21, 90.6, 13.8, 60.4, 56.2, 44.4, 51.6]
    assert 221 + 36 == 257 and 55 + 7 == 62 and 62 + 15 == 77
    assert 366 - 114 == 252 == (257 - 114) + 109 and (62 - 36) + 15 == 41
    for n0, n1, y0, y1, p in [
        (30, 251, 10, 75, 0.778),
        (20, 261, 11, 74, 0.091),
        (28, 253, 11, 74, 0.436),
    ]:
        assert (n0 + n1, y0 + y1) == (281, 85)
        assert (
            round(chi2_contingency([[n0, n1], [y0, y1]], correction=False).pvalue, 3)
            == p
        )
    assert 77 + 30 == 107 and 212 + 47 == 259
    assert 103 + 263 == 107 + 259 == 366
    assert round(100 * 77 / 289, 1) == 26.6 and round(100 * 30 / 77, 1) == 39
    print(
        "Trial wound difference",
        a - b,
        "Klein mixed SSI",
        85 / 366,
        "90-day SSI",
        77 / 366,
    )


def clean(x):
    return " ".join("".join(x.itertext()).split())


def archive(raw):
    import fitz

    for k, r in meta["items"].items():
        if "sha256" not in r:
            continue
        f = raw / k
        assert (
            f.stat().st_size == int(r["bytes"])
            and hashlib.sha256(f.read_bytes()).hexdigest() == r["sha256"]
        ), k
    for k in ["notices", "zu", "extra", "edupdates"]:
        assert json.loads((raw / k).read_text())["message"]["total-results"] == 0

    def xml(k):
        return E.parse(raw / k)

    def body(k):
        return clean(xml(k).find(".//body"))

    case = xml("PMC13049615")
    a, b = [clean(case.find(f'.//sec[@id="sec1.{u}"]')) for u in (5, 6)]
    events = [
        "extraskeletal myxoid chondrosarcoma",
        "nRT",
        "At 1 month",
        "massive external iliac artery bleeding",
        "prosthesis was later replaced",
        "three Viabahn",
        "within 3 weeks",
        "two distal stents",
        "Recurrent hemorrhage",
        "definitive extra-anatomic",
        "600 mL",
        "6 weeks",
        "12 months",
    ]
    order = [a.index(s) for s in events]
    assert order == sorted(order)
    assert "0.95" in a and "pulmonary" not in a
    assert all(
        v in b
        for v in [
            "leiomyosarcoma",
            "right pulmonary nodules",
            "excluded distant metastases",
            "900 mL",
            "40 cm/s",
        ]
    )
    assert "dehiscence in 35%" in body("PMC13049615")
    assert "multicenter analysis" in body("PMC13049615")
    assert len(case.findall(".//fig")) == 8
    assert "monocentric" in clean(xml("klein").find(".//abstract"))
    table = xml("klein").find('.//table-wrap[@id="T1"]')
    rows = [[clean(q) for q in r] for r in table.findall(".//tr")]
    for field, counts in [
        ("Diabetes mellitus", [[40, 30, 10], [326, 251, 75]]),
        ("Arteriosclerosis", [[31, 20, 11], [335, 261, 74]]),
        ("Active smoker", [[39, 28, 11], [327, 253, 74]]),
        ("Neoadjuvant Radiotherapy", [[103, 77, 30], [263, 212, 47]]),
        ("Perioperative Prophylaxis", [[257, 195, 62], [109, 94, 15]]),
    ]:
        i = next(j for j, r in enumerate(rows) if r[0] == field)
        assert [
            [int(q.split()[0]) for q in r[1:4]] for r in rows[i + 1 : i + 3]
        ] == counts
    trial = xml("pm").find('.//PMID[.="12103287"]/..')
    assert (
        "31 (35%) of 88" in clean(trial)
        and "16 (17%) of 94" in clean(trial)
        and "within 120 days" in clean(trial)
    )
    assert "seroma aspiration" in body("t1") and "readmission for wound care" in body(
        "t3"
    )
    assert "10.1016/j.jvscit.2026.102209" in clean(xml("edxml").find(".//ref"))
    assert "23.2%" not in body("edxml") and "35%" not in body("edxml")
    from lxml import html

    z = xml("PMC6011095")
    assert (
        "Tumor calcification, additionally, had not been reported in the literature"
        in clean(z.find(".//body"))
    )
    neck = " ".join(
        html.parse(str(raw / "neckpub")).xpath("//article")[0].text_content().split()
    )
    for phrase in [
        "prominent calcifications were detected in CT scans and ultrasonography",
        "consistent with the diagnosis of extraskeletal myxoid chondrosarcoma",
        "multiple calcifications (long arrows)",
        "confirmed the calcifications in the mass",
    ]:
        assert phrase in neck, phrase
    assert xml("pcalc").findtext(".//PMID") == "23230139"
    assert "EMC has a male preference" in body("PMC6011095")
    assert "28164050" in clean(z.find('.//ref[@id="B5"]')) and "27655120" in clean(
        z.find('.//ref[@id="B6"]')
    )
    assert "EMC displays a female preference" in body("shoulder")
    assert all(
        "mesenchymal chondrosarcoma" in clean(r).lower()
        for r in xml("shoulder").findall(".//ref")[5:7]
    )
    assert "middle-aged men" in clean(xml("zref").find('.//PMID[.="27655120"]/..'))

    assert [[clean(q) for q in r] for r in z.findall(".//table-wrap//tr")[1:]] == [
        list(r.values()) for r in images
    ]
    assert "Among six patients" in clean(z.find(".//abstract"))
    for q in [
        "performed in 7 cases",
        "9 out of 13 cases",
        "48-year-old man",
        "cases 2 and 13",
        "within 5-19 months",
        "one patient had another recurrence",
        "One patient died due to lung metastases",
        "study group had local recurrences within 2-4 years",
    ]:
        assert q in clean(z.getroot()), q
    assert "13 EMC patients, 3 of whom showed calcification" in body("PMC10756670")
    assert "9684268" in clean(xml("PMC10756670").find('.//ref[@id="B12"]'))
    with fitz.open(raw / "zpdf") as pages:
        assert (
            "5-19" in pages[3].get_text()
            and "2-4" in pages[5].get_text()
            and "41.9" in pages[1].get_text()
        )
    print(
        "Original files, denominators, trial endpoint and conflicting windows verified"
    )


if __name__ == "__main__":
    imaging()
    wounds()
    if len(sys.argv) > 1:
        archive(Path(sys.argv[1]))
