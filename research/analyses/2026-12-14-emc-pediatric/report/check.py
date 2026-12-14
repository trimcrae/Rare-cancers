"""Audit the p. 425 table separately from the narrative. No patient outcomes inferred."""

import argparse
import base64
import csv
import hashlib
import json
import re
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parent
src = json.loads((root / "sources.json").read_text())
with (root / "cases.csv").open(encoding="utf8") as handle:
    rows = list(csv.DictReader(handle))


def flag(row, key):
    assert row[key] in {"0", "1"}
    return int(row[key])


lung = [r for r in rows if flag(r, "lung_word")]
assert [r["study"] for r in lung] == ["Enzinger", "Klijanienko", "Ibrahim"]
assert sum(flag(r, "chemo_word") for r in rows) == 6
assert all(not flag(r, "refusal") or flag(r, "chemo_word") for r in rows)
assert [
    r["study"] for r in lung if flag(r, "chemo_word") and not flag(r, "refusal")
] == ["Ibrahim"]
assert [r["study"] for r in rows if flag(r, "remission_word")] == ["Han", "Ibrahim"]
assert len(rows) == 12 and len({r["reference"] for r in rows}) == 10
assert 21 / 12 == 1.75 and rows[7]["printed_sex_age"] == "M/1.8"
print(
    "12 table rows. Three name lung spread. Of two also naming chemotherapy, one describes refusal."
)


def norm(t):
    return " ".join(t.split())


def ordered(t, terms):
    for term in terms:
        assert term in t, term
        t = t.split(term, 1)[1]


def check_report(data, digest):
    import pymupdf

    assert hashlib.sha256(data).hexdigest() == src["capture"]["sha256"]
    assert base64.b32encode(hashlib.sha1(data).digest()).decode() == digest
    doc = pymupdf.open(stream=data, filetype="pdf")
    assert len(doc) == 4
    first = norm(doc[0].get_text())
    assert "423-6" in first and "resection of the mass" in first
    firstpart = norm(doc[1].get_text(clip=(25, 462, 290, 754)))
    secondpart = norm(doc[2].get_text(clip=(25, 462, 296, 751)))
    ordered(
        firstpart,
        [
            "above-knee amputation",
            "No evidence of metastasis",
            "Five months later, chest radiography",
        ],
    )
    ordered(
        secondpart,
        [
            "computed tomography of the chest",
            "posterobasal segment",
            "right lower lobe",
            "one course of ifosfamide, carboplatin, and etoposide",
            "right middle lobectomy and resection of the small sub-pleural mass",
            "Histopathology of the pulmonary nodules was consistent with a metastasis",
            "8 more courses",
            "2-year follow-up",
            "remission radiologically",
        ],
    )
    table = norm(doc[2].get_text(clip=(54, 124, 550, 410)))
    parts = re.split(r"\b([MF]/\d+(?:\.\d+)?)\b", table)
    assert len(parts) == 2 * len(rows) + 1
    ordered(
        table,
        [r["study"] if r["reference"] != "current" else "Present study" for r in rows],
    )
    for row, age, cell in zip(rows, parts[1::2], parts[2::2], strict=True):
        assert row["printed_sex_age"] == age
        for col, word in [
            ("lung_word", "lung"),
            ("chemo_word", "chemotherapy"),
            ("refusal", "refused"),
            ("remission_word", "remission"),
        ]:
            assert (word in cell.lower()) == bool(flag(row, col)), (row, word)
    assert "resection" not in parts[-1].lower() and "lobectomy" not in parts[-1].lower()
    assert (
        "amputation and chemotherapy" in parts[-1]
        and "remission at 2 years" in parts[-1]
    )
    assert "adolescent female" in norm(doc[3].get_text())
    print(
        "Verified archive digest, PDF, 12 row labels and 48 term flags, surgery sequence and histology."
    )


def verify(cache):
    def load(k):
        data = (
            (cache / k).read_bytes()
            if cache
            else urlopen(src[k]["url"], timeout=50).read()
        )
        if cache:
            assert hashlib.sha256(data).hexdigest() == src[k]["sha256"], k
        return data

    info = json.loads(load("cdx"))
    matches = [
        row
        for row in info[1:]
        if row[1] == "20170810035222" and row[3:5] == ["application/pdf", "200"]
    ]
    assert len(matches) == 1
    assert matches[0][2] in src["capture"]["url"]
    check_report(load("capture"), matches[0][5])
    cr = json.loads(load("ir"))["message"]
    assert cr["page"] == "423-426" and cr["volume"] == "22" and cr["issue"] == "3"
    papers = {
        a.findtext(".//PMID"): a
        for a in ET.fromstring(load("pmi")).findall("PubmedArticle")
    }
    for r in rows:
        if r["reference"] == "9":
            continue
        art = papers[r["pubmed"]]
        assert art.findtext(".//LastName").casefold() == r["study"].casefold()
        if r["reference"] not in {"current", "10"}:
            ref = cr["reference"][int(r["reference"]) - 1]
            if ref.get("DOI"):
                ids = [
                    v.text.lower() for v in art.findall('.//ArticleId[@IdType="doi"]')
                ]
                if ids:
                    assert ref["DOI"].lower() in ids

    def abstract(k):
        return norm(" ".join(papers[k].find(".//Abstract").itertext()))

    ordered(
        abstract("25550031"),
        [
            "right lower lobe",
            "one course",
            "resection of the mass",
            "8 more courses",
            "2-year follow-up",
        ],
    )
    assert "15-year-old female" in abstract("22804337")
    assert "21-month-old boy" in abstract("15157219")
    assert "embryonal" in papers["7056787"].findtext(".//ArticleTitle")
    ordered(
        abstract("10366145"),
        [
            "117 previously unreported",
            "99 cases",
            "35 (46%) of 76",
            "90%, 70%, and 60%",
        ],
    )
    from lxml import html

    page = html.fromstring(load("pmh"))
    prose = norm(" ".join(p.text_content() for p in page.xpath("//article//p")))
    ordered(
        prose,
        [
            "sacrococcygeal region",
            ">6 months",
            "simple excision",
            "9.5×5.0 cm",
            "Subsequent MRI",
            "lasted for 6 months",
        ],
    )
    print("Crossref references, PubMed records and Han clinical narrative verified.")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    modes = p.add_mutually_exclusive_group()
    modes.add_argument("--cache", type=Path)
    modes.add_argument("--fetch", action="store_true")
    modes.add_argument("--pdf", type=Path)
    args = p.parse_args()
    if args.cache or args.fetch:
        verify(args.cache)
    if args.pdf:
        check_report(args.pdf.read_bytes(), "TBYKO5RZKOTMBIAOFNUQMBQJQDNHURMA")
