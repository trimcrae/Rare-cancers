"""Test attribution of a lung endpoint against two public article formats and a primary table."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
sources = json.loads((root / "sources.json").read_text())


def read(f):
    with (root / f).open() as h:
        return list(csv.DictReader(h))


rows = read("matches.csv")
sites = read("sites.csv")
assert sources["rempub"]["sha256"] == sources["rempdf"]["sha256"]
assert [(r["lead_reference"], r["position_28"], r["position_31"]) for r in rows] == [
    ("CR96", "qiu", "2014"),
    ("CR118", "takagawa", "2022"),
]
assert (
    len(
        {
            (r["lung_response_label"], r["benchmark_months"], r["following_reference"])
            for r in rows
        }
    )
    == 1
)
assert len(sites) == len({r["site"] for r in sites}) == 3
assert all(
    r["local_control"] == "Yes" and "lung" not in r["site"].lower() for r in sites
)
assert sorted(int(r["follow_up_months"]) for r in sites) == [36, 36, 41]
print(
    "Two different references for the lung passage. Three treated sites in Takagawa, all outside the lung."
)
if len(sys.argv) == 1:
    raise SystemExit
import pymupdf
from lxml import etree, html

cache = Path(sys.argv[1])
for k, v in sources.items():
    if "sha256" in v:
        assert hashlib.sha256((cache / k).read_bytes()).hexdigest() == v["sha256"], k


def norm(s):
    return " ".join(s.split())


def text(e):
    return norm("".join(e.itertext()))


def tokens(s):
    return re.findall(r"\w+", s.lower())


def compare(doc, html_version):
    parts = [p for p in doc.xpath("//p") if "adductor magnus" in text(p)]
    first, second = [text(p).split(" Moreover,")[0] for p in parts]
    # Editorial changes to the author, year, and dash glyphs suffice.
    assert first.replace("Qiu", "Takagawa").replace("2014", "2022").replace(
        "–", "-"
    ) == second.replace("–", "-")
    assert [
        n
        for n, (a, b) in enumerate(zip(tokens(first), tokens(second), strict=True), 1)
        if a != b
    ] == [28, 31]
    for r, p in zip(rows, parts, strict=True):
        x = text(p).split(" Moreover,")[0]
        assert len(tokens(x.split(" Similarly")[0])) == int(r["first_part_tokens"])
        assert len(tokens(x)) == int(r["through_second_case"])
        assert tokens(x)[27] == r["position_28"] and tokens(x)[30] == r["position_31"]
        assert (
            "Lung M1" in x
            and r["lung_response_label"] + " response" in x
            and r["benchmark_months"] + " months" in x
        )
        ids = (
            [a.get("href", "").split("#ref-")[-1] for a in p.xpath(".//a")]
            if html_version
            else [a.get("rid") for a in p.xpath(".//xref")]
        )
        assert ids[:2] == [r["lead_reference"], r["following_reference"]]
        if p is parts[1]:
            assert ids[2] == "CR118" and "popliteal fossa" in text(p)
    return tokens(first), tokens(second)


rev = etree.parse(str(cache / "review"))
assert compare(rev, False) == compare(html.parse(str(cache / "reviewpage")), True)
for key, k in [("CR96", "qiudoi"), ("CR118", "takdoi")]:
    doi = json.loads((cache / k).read_text())["message"]["DOI"]
    assert doi.lower() in text(rev.xpath(f'//ref[@id="{key}"]')[0]).lower()
q = json.loads((cache / "qiudoi").read_text())["message"]
assert "10-year history" in q["abstract"] and "ten courses" in q["abstract"]
tak = etree.parse(str(cache / "PMC9044308"))
tr = [[text(t) for t in row] for row in tak.xpath("//table//tr")]
for tag, field in [
    ("Tumor site", "site"),
    ("Local control", "local_control"),
    ("Follow-up time (month)", "follow_up_months"),
]:
    assert next(x[1:] for x in tr if x[0] == tag) == [r[field] for r in sites]
case = text(tak.xpath('//body//sec[title="Case presentation"]')[0])
for part in [
    "right ankle joint",
    "solitary lung metastasis",
    "NR4A3",
    "16 months after surgery",
    "12-cm lymph node metastasis",
    "multiple lung metastasis",
    "41 months",
]:
    assert part in case
assert "partial radiographic response" not in case


def pages(k):
    with pymupdf.open(cache / k, filetype="pdf") as pdf:
        return [norm(p.get_text().replace("\xad", "")) for p in pdf]


review = pages("rempub")
for r in rows:
    p = review[int(r["page"]) - 1]
    assert (
        (r["position_28"].title() + " et al. (" + r["position_31"] + ")") in p
        and "adductor magnus" in p
        and "17.8 months" in p
        and "partial radiographic" in p
    )
t = pages("takpdf")
assert "solitary" in t[0] and "multiple lung" in t[1] and "41 months" in t[2]
supp = pages("takaextra")
assert len(supp) == 2 and all("ankle" in s for s in supp)
assert re.findall(r"Supplementary Fig. (\d)", " ".join(supp)) == list("1234")
print(
    "Matched XML, publisher page, PDF text, two references, clinical table and supplement."
)
