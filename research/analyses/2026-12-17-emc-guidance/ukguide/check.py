import csv
import hashlib
import json
import re
import subprocess
import sys
import zipfile
from collections import Counter
from html.parser import HTMLParser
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


uk = {
    "38734790": ("PMC11724041", 52, 151, 12, 233),
    "27891213": ("PMC5109663", 85, 298, 3, 170),
    "20634933": ("PMC2903951", 38, 155, 4, 62),
    "39550489": ("PMC11723950", 63, 289, 3, 225),
    "27148438": ("PMC4855334", 55, 0, 7, 182),
}
reports = set(uk) - {"27148438"} | {"36599184", "20490332", "42294281"}
checks = read("checks.csv")
coverage = read("coverage.csv")
sections = read("sections.csv")
links = read("passages.csv")
assert [q["id"] for q in checks] == [f"ukguide-{i:02d}" for i in range(1, 30)]
assert {q["report"] for q in checks} == {"pmid:" + n for n in reports}
assert len(coverage) == 60
assert {q["record"] for q in coverage} == {"PMID:" + n for n in reports}
assert {q["outcome"] for q in coverage} == {
    "Checked",
    "Unresolved",
    "Not applicable",
}
assert read("exclusions.csv")[0]["record"] == "PMID:27148438"
for n in reports:
    assert {q["area"] for q in coverage if q["record"] == "PMID:" + n} == {
        "text",
        "tables",
        "figures",
        "supplements",
        "linked sources",
        "results",
    }
for n, size in {**{n: v[1] for n, v in uk.items()}, "42294281": 6}.items():
    assert [int(q["index"]) for q in sections if q["record"] == "PMID:" + n] == list(
        range(1, size + 1)
    )
assert Counter(q["status"] for q in checks) == {
    "conditional": 14,
    "compatible": 8,
    "conflict_as_printed": 4,
    "unresolved": 3,
}
assert [q["root"] for q in checks if q["status"] == "conflict_as_printed"] == [
    "uk-fusion",
    "ukguide-jain-symbol",
    "ukguide-jain-ref",
    "ukguide-cd99",
]
assert Counter(q["index"] for q in links) == {"cited": 93, "rcite": 11, "Jcite": 76}
assert len({(q["citing"], q["cited"]) for q in links}) == len(links)
assert Counter(q["scope"] for q in links) == {
    "PMC XML body": 151,
    "PMC HTML article": 4,
    "PubMed title and available abstract": 17,
    "publisher restricted": 8,
}
assert {q["citing"] for q in links if q["index"] == "cited" and q["markers"]} == {
    "42588730",
    "42073583",
    "41128349",
    "42294281",
}
assert [q["citing"] for q in links if "NR3A3" in q["markers"]] == ["38734790"]
assert next(q for q in links if q["citing"] == "42294281")["body_paragraphs"] == "2 14"
assert sum([4, 3, 3]) == 10 and 11 - sum([4, 3, 3]) == 1
treated, confirmed, evaluable = 26, 23, 22
assert round(100 * 4 / evaluable) == 18 and evaluable < confirmed < treated
assert round(100 * (2 + 2 + 1) / 7) == 71 and round(100 * (2 + 2) / 7) == 57
assert (
    round(100 * 16 / 18, 1) == 88.9
    and round(100 * 3 / 136, 1) == 2.2
    and round(100 * 12 / 83) == 14
)
assert [x - 1 for x in (15, 40)] == [14, 39]
book = json.loads((here / "sources.json").read_text())
for q in links:
    assert book["items"][q["receipt"]]["sha256"]
    assert book["identifiers"][q["citing"]] == q["source"]
for k, r in book["items"].items():
    assert r["url"].startswith("https://")
    if "sha256" in r:
        assert len(r["sha256"]) == 64
print(
    "Seven reports, 29 comparisons, 60 coverage entries, one exclusion, 180 citation edges. Human review pending."
)
if len(sys.argv) == 1:
    sys.exit(0)
raw = Path(sys.argv[1])
verify(raw)


def doc(k):
    return E.parse(raw / k)


def js(k):
    return json.loads((raw / k).read_text())


def pdf(k):
    return subprocess.check_output(["pdftotext", "-layout", str(raw / k), "-"]).decode()


def tab(k):
    with zipfile.ZipFile(raw / k) as z:
        t = E.fromstring(z.read("word/document.xml"))
        return [
            [norm(c) for c in row.findall("{*}tc")] for row in t.findall(".//{*}tr")
        ]


class Text(HTMLParser):
    def __init__(self, rawtext):
        super().__init__()
        self.data = []
        self.feed(rawtext)

    def handle_data(self, s):
        self.data.append(s)


def html(k):
    return " ".join("".join(Text((raw / k).read_text()).data).split())


for k in [
    "ukupd",
    "upd27891213",
    "upd20634933",
    "upd39550489",
    "upd27148438b",
    "rupd",
    "supd",
]:
    assert js(k)["message"]["total-results"] == 0
for n, (k, size, pars, tabs, refs) in uk.items():
    t = doc(k)
    assert len(t.findall(".//ref")) == refs and len(t.findall(".//table-wrap")) == tabs
    assert not t.findall(".//fig") and not t.findall(".//supplementary-material")
    assert len(doc("list" + k).findall(".//{*}Key")) == 4
    if pars:
        assert len(t.findall(".//body//p")) == pars
    rows = [q for q in sections if q["record"] == "PMID:" + n]
    for row, z in zip(rows, t.findall(".//body//sec"), strict=True):
        assert row["heading"] == norm(z.find("title"))
        assert row["section"] == z.get("id", "")
    p = pdf("ukpdf" if n == "38734790" else "pdf" + n)
    if n == "27148438":
        assert not re.search(
            r"myxoid|chordoid|NR[34]A3|\bEMC\b",
            norm(t.getroot()) + " " + p,
            re.IGNORECASE,
        )
    elif n == "39550489":
        assert (
            "Extraskeletal myxoid chondrosarcoma is considered a soft tissue sarcoma"
            in norm(t.find(".//body"))
        )
    else:
        p2 = norm(t.find(".//body"))
        assert (
            "generally regarded as insensitive to chemotherapy" in p2
            and "occasional reports of responses in clear cell sarcoma" in p2
        )
        if n == "38734790":
            assert "EWSR1-NR3A3" in p and "EWSR1-NR3A3" in norm(
                t.find('.//table-wrap[@id="Tab2"]')
            )
            assert "36599184" in norm(t.find('.//ref[@id="CR220"]'))
            assert all("EWSR1-NR3A3" in html(name) for name in ["uk5", "ukn5"])
        else:
            assert any(
                "Chemoinsensitive" in norm(z)
                and "Extraskeletal myxoid chondrosarcoma" in norm(z)
                for z in t.iter("table-wrap")
            )
assert "25% of patients" in norm(doc("lung").find(".//abstract"))
pages = pdf("rs1").split("\f")
assert re.search(
    "Extraskeletal myxoid chondrosarcoma +EWSR1-NR4A3 gene fusion +Pazopanib .42.",
    pages[14],
)
assert "15. To establish the need of treatment in EMC" in pages[15]
for i, total in [(14, 16), (15, 30), (16, 27)]:
    assert list(map(int, re.findall(r"^\s*(\d+)\. ", pages[i], re.MULTILINE))) == list(
        range(1, total + 1)
    )
part = pages[19].split("Appendix 1.")[1].split("Advisors")[0]
rows = [re.split("  +", v.strip()) for v in part.splitlines() if v.strip()][1:]
assert len(rows) == 62 and len({r[-1] for r in rows}) == 12
j = html("revhtml")
for target in [
    "NR3A3-EWS",
    "EWSR1-NR4A3",
    "TFG-NR4A3",
    "t(9;22)(q22;q15)",
    "N0R1",
    "CHI3L1",
]:
    assert target in j, target
for i, (gene, band) in enumerate(
    [
        ("TFG", "3q12.2"),
        ("NR4A3", "9q31.1"),
        ("EWSR1", "22q12.2"),
        ("TCF12", "15q21.3"),
        ("TAF15", "17q12"),
    ],
    1,
):
    t = doc(f"hgnc{i}")
    assert (
        t.findtext('.//str[@name="symbol"]') == gene
        and t.findtext('.//str[@name="location"]') == band
    )
assert doc("geneGloss").find(".//result").get("numFound") == "0"
pat = r"NR3A3|NR4A3|extra.?skeletal myxoid|myxoid chondro|\bEMC\b|chordoid sarcoma"
for index in ["cited", "Jcite", "rcite", "scite"]:
    assert [e.text for e in doc(index).findall(".//Link/Id")] == [
        q["citing"] for q in links if q["index"] == index
    ]
for q in links:
    if q["scope"] != "PMC XML body":
        continue
    t = doc(q["receipt"])
    assert (
        "|".join(sorted(set(re.findall(pat, norm(t.find(".//body")), re.IGNORECASE))))
        == q["markers"]
    )
    refs = set(q["reference_ids"].split())
    para = [
        str(i)
        for i, z in enumerate(t.findall(".//body//p"), 1)
        if any(set(r.get("rid", "").split()) & refs for r in z.iter("xref"))
    ]
    assert " ".join(para) == q["body_paragraphs"]
assert js("pmc1")["esearchresult"]["idlist"] == ["11724041"]
assert set(js("pmc2")["esearchresult"]["idlist"]) == {"11724041", "2872748"}
assert js("ep2")["hitCount"] == 9
t = doc("PMC13259740")
assert len(t.findall(".//ref")) == 29 and len(t.findall(".//fig")) == 4
p = list(map(norm, t.findall(".//body//p")))
assert len(p) == 16
assert "adjuvant chemotherapy was not pursued" in p[1]
assert "CD34, CD99, MDM2" in p[3] and "GFAP, CD99" in p[3]
assert "CD34, CD99, MDM2" in pdf("spdf")
assert "EWSR1–NR4A3" in p[10] and "40 months after surgery" in p[2]
m = tab("Table2.docx")
assert len(m) == 22
d = {z[1]: z[2:] for z in m[1:]}
assert d["CD99"] == ["N/T", "−"] and d["EMA"] == d["AE1/AE3"] == ["N/T", "−"]
assert d["Keratin mix"] == ["−", "N/T"]
assert d["Ki-67 index"] == ["about 20%", "about 10%"]
assert sum(v == ["+", "+"] for v in d.values()) == 3
assert [z[0].removeprefix("Month ") for z in tab("Table1.docx")[1:]] == [
    "Initial visit",
    "0",
    "1",
    "1–2",
    "15",
    "25",
    "40",
    "41",
    "42–44",
    "45–present",
]
assert len(doc("slist").findall(".//{*}Key")) == 13
for k, title, accession in [
    ("gma", "Primary", "GSM9566787"),
    ("gmb", "Recurrent", "GSM9566788"),
]:
    assert title + " synovial sarcoma, thigh" in (raw / k).read_text()
    assert (
        accession in (raw / k).read_text() and accession in (raw / "geo2").read_text()
    )
abstracts = {
    e.findtext(".//PMID"): norm(e.find(".//Abstract"))
    for k in ["misc2", "pubref", "ukmeta"]
    for e in doc(k).iter("PubmedArticle")
}
for n, phrase in [
    ("31331701", "22 patients (one patient died"),
    ("24345066", "partial response (PR) = 4"),
    ("7635565", "t(9;22;15)"),
    ("9781944", "7 of 9 EMC cases and 0 of 6 SMC"),
    ("12598313", "in both tumors was CHI3L1"),
    ("15188455", "TFG/NOR1"),
    ("20484142", "16/18 synovial"),
    ("35053600", "12/83"),
    ("26217552", "P = 0.09"),
]:
    assert phrase in abstracts[n], n
assert "three (2.2%) patients" in norm(doc("PMC12320126").find(".//body"))
print(
    "All available hashes, publication and source comparisons verified against local public cache."
)
