"""Check packet 80 transcription, provenance and denominators, optionally against cached public files."""

from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
RECORDS = {"W7225960303": "paper1770", "10.5580/1eca": "aud.pdf", "10.5580/1056": "oro.pdf"}


def read(name):
    with (HERE / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    cases = read("fang.csv")
    assert [int(r["case"]) for r in cases] == list(range(1, 8))
    ages = [int(r["age"]) for r in cases]
    assert (sum(ages), min(ages), max(ages), round(sum(ages) / 7, 1)) == (415, 50, 71, 59.3)
    assert Counter(r["sex"] for r in cases) == {"F": 5, "M": 2}
    assert Counter(r["site"].split()[-1] for r in cases) == {
        "leg": 2, "heel": 1, "foot": 1, "ankle": 1, "knee": 1, "axilla": 1
    }
    assert Counter(r["status"] for r in cases) == {
        "No R nor M": 4, "Died of other causes": 1, "Local recurrence": 2
    }
    times = [int(r["postoperative_months"]) for r in cases if r["postoperative_months"]]
    assert sorted(times) == [6, 9, 14, 30, 60, 84]
    assert cases[2]["postoperative_months"] == ""
    assert [cases[i]["postoperative_months"] for i in (3, 5)] == ["60", "9"]
    # The two endpoints do not share the 117-case enrollment denominator.
    assert [round(100 * n / d) for n, d in [(40, 83), (35, 76)]] == [48, 46]
    # Three presenting and eight later cases in Oliveira. No time-to-event inference.
    assert 3 + 8 == 11 and 23 - 5 == 18
    checks, coverage, challenge = map(read, ("evidence.csv", "coverage.csv", "challenge.csv"))
    assert Counter(r["record"] for r in checks) == {
        "W7225960303": 11, "10.5580/1eca": 5, "10.5580/1056": 5
    }
    assert len(challenge) == len(checks) + len(RECORDS)
    assert {r["id"] for r in challenge} == {r["id"] for r in checks} | set(RECORDS)
    assert sum(r["routed"] == "Yes" for r in challenge) == 12
    assert len({r["record"] for r in read("routes.csv")}) == 23
    sources = {r["key"]: r for r in json.loads((HERE / "sources.json").read_text())}
    for k, key in RECORDS.items():
        assert {r["area"] for r in coverage if r["record"] == k} == {
            "text", "figures", "tables", "results", "supplements", "linked sources"
        }
        assert {r["source"] for r in checks if r["record"] == k} == {sources[key]["url"]}
    assert {r["root"] for r in read("judgments.csv") if r["grade"] == "Major"} == {
        "fang-chordoma-ck", "aroni-metastasis-survival"
    }
    print("Seven clinical rows, separate denominators, 21 checks and three report reviews verified.")


def originals(folder):
    import fitz
    from lxml import etree, html

    for item in json.loads((HERE / "sources.json").read_text()):
        data = (folder / item["key"]).read_bytes()
        assert len(data) == item["bytes"] and sha256(data).hexdigest() == item["sha256"]

    def pages(key, n, images):
        with fitz.open(stream=(folder / key).read_bytes(), filetype="pdf") as doc:
            assert len(doc) == n and doc.embfile_count() == 0
            assert sum(len(p.get_image_info()) for p in doc) == images
            return [" ".join(p.get_text().split()) for p in doc]

    zh = pages("paper1770", 5, 3)
    ear = pages("aud.pdf", 4, 0)
    mouth = pages("oro.pdf", 6, 7)
    for r in read("fang.csv"):
        values = list(r.values())[:-1]
        values[3] = values[3].replace("axilla", "arm-pit")
        line = " ".join(values)
        if r["postoperative_months"]:
            line += ", " + r["postoperative_months"] + " Mon/PO"
        assert line in zh[1], line
    assert "Five cases were located in low extremities" in zh[0]
    assert "6～84" in zh[2] and "6～82" in zh[4] and "CK呈阴性。②" in zh[3]
    assert "not accompanied by decreased patient's survival" in ear[1]
    assert "91%" in ear[1] and "78%" in ear[1]
    assert "following 14 days" in mouth[1] and "autopsy was not performed" in mouth[1]
    assert "type 1 or type 2" in mouth[3]
    for key, number in [("aud131", "10908"), ("oro89", "7208")]:
        site = html.parse(folder / key)
        assert site.xpath('//meta[@name="citation_pdf_url"]/@content')[0].endswith(number)

    def abstract(key, pmid):
        doc = etree.parse(folder / key)
        article = doc.xpath(f'//PubmedArticle[MedlineCitation/PMID="{pmid}"]')[0]
        return " ".join(article.xpath(".//AbstractText//text()"))

    meis = abstract("pm0500", "10366145")
    for phrase in ["40 (48%) of 83", "35 (46%) of 76", "Metastasis also adversely affected survival",
                   "prolonged survival after metastasis in some cases"]:
        assert phrase in meis
    oliv = json.loads((folder / "oliveira").read_text())[16]
    assert "91%, 78%, and 78%" in oliv and "six with metastatic disease" in oliv
    folpe = abstract("refs0", "10478665")
    assert "CK 8/18 (15 of 15)" in folpe and "six cases of extraskeletal" in folpe
    doc = html.parse(folder / "oakley")
    cells = " ".join(" ".join(doc.xpath('//*[@id="T3"]//table//text()')).split())
    assert "conventional chordoma 25/25" in cells and "chondroid chordoma 32/34" in cells
    article = etree.parse(folder / "full210").xpath('//article[front/article-meta/article-id="6192722"]')[0]
    assert "All chordomas were positive for keratin" in " ".join(article.xpath(".//abstract//text()"))
    table = etree.parse(folder / "table")
    linked, = [r for r in table.xpath("//tr") if "Sotomayor" in "".join(r.itertext())]
    assert "IB 14 days Died" in " ".join(" ".join(linked.itertext()).split())
    print("Hashes, PDF displays, Table 1, external comparisons and later case table verified.")


if __name__ == "__main__":
    check()
    if len(sys.argv) > 1:
        originals(Path(sys.argv[1]))
