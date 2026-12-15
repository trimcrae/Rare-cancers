"""Offline consistency or optional replay of locally preserved public records."""

import csv
import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
sources = json.loads((HERE / "sources.json").read_text())
with (HERE / "screen.csv").open() as f:
    header, *rows = csv.reader(f)
assert __debug__, "Run without -O"
for key, rec in sources.items():
    assert rec["checked"].startswith("2026-12-") and rec["url"].startswith("https://")
    if "error" not in rec:
        assert rec["status"] == 200 and rec["bytes"] and len(rec["sha256"]) == 64
assert len(rows) == len({r[0] for r in rows}) == 34
assert all(sources[k]["bytes"] and doi.startswith("10.") for k, doi, *_ in rows)
assert {k: a for k, _, *a in rows if any(map(int, a))} == {
    "PMC10943519": ["1", "0", "0", "0"],
    "PMC11724041": ["2", "0", "1", "2"],
    "PMC7292147": ["0", "0", "0", "2"],
}
if len(sys.argv) == 1:
    print("Manifest and 34 screened citations consistent. No source replay.")
    sys.exit()
from lxml import etree, html

raw = Path(sys.argv[1])
for key, rec in sources.items():
    if "sha256" in rec:
        b = (raw / key).read_bytes()
        assert (
            len(b) == rec["bytes"] and hashlib.sha256(b).hexdigest() == rec["sha256"]
        ), key


def xml(key):
    return etree.parse(str(raw / key))


def read(key):
    return json.loads((raw / key).read_text())


def text(el):
    return " ".join(" ".join(el.itertext()).split())


def pdf(key):
    return (
        subprocess.check_output(["pdftotext", "-layout", str(raw / key), "-"])
        .decode()
        .split("\f")
    )


def abstract(key, pmid):
    return text(xml(key).xpath(f'//PubmedArticle[.//PMID="{pmid}"]//Abstract')[0])


def row(key, term):
    return next(
        text(z) for z in html.parse(str(raw / key)).xpath("//tr") if term in text(z)
    )


cited = set()
for k, n in (("ss", 45), ("mayociting", 28), ("fanciting", 0)):
    papers = read(k)["data"]
    assert len(papers) == n
    for d in papers:
        pmc = d["citingPaper"]["externalIds"].get("PubMedCentral")
        if pmc:
            cited.add("PMC" + pmc)
assert cited == {r[0] for r in rows}
for key, doi, *counts in rows:
    root = xml(key)
    assert root.findtext('.//article-meta/article-id[@pub-id-type="doi"]') == doi
    body = text(root.find(".//body")).lower()
    assert counts == [str(body.count(x.lower())) for x in header[2:]]
assert read("ep")["hitCount"] == 42
assert {"36481382", "40103221", "38734790"} <= {
    z["id"] for z in read("ep")["citationList"]["citation"]
}
for k in ("p0", "p1", "clinic", "more0", "more1", "origq", "ukq", "ukbroad"):
    assert read(k)["esearchresult"]["idlist"] == xml(k + "a").xpath(
        "//MedlineCitation/PMID/text()"
    )
assert [read(k)["totalCount"] for k in ("ch2", "ct3", "ct4", "ct5")] == [14, 0, 3, 0]
for k in ("x2", "mayoupd", "fanupd", "ukUpdate"):
    assert read(k)["message"]["total-results"] == 0
assert "3 to 6 months" in text(xml("PMC7718495ep").find(".//body"))
table = text(
    xml("PMC7718495ep").xpath(
        '//table-wrap[contains(.,"Extraskeletal myxoid chondrosarcoma")]'
    )[0]
)
assert (
    "Extraskeletal myxoid chondrosarcoma 1" in table
    and table.count("chondrosarcoma") == 1
)
assert "27.5 Gy/5 fx 1 30 Gy/5 fx 14 40 Gy/5 fx 1" in table
with ZipFile(raw / "mmc1.docx") as z:
    doc = etree.fromstring(z.read("word/document.xml"))
    case = next(
        "".join(p.itertext()).strip()
        for p in doc.xpath('//*[local-name()="p"]')
        if "Patient #3" in "".join(p.itertext())
    )
assert "pulmonary metastases at the time of diagnosis" in case
assert (
    "progression of pulmonary metastatic disease 8 months after local therapy" in case
    and case.endswith("sunitinib.")
)
pre = " ".join(" ".join(pdf("prepdf")).split())
assert (
    "Five patients had metastatic" in pre
    and "every 3-4 months" in pre
    and "Metastatic at diagnosis 4" in pre
)
mayo = abstract("p0a", 36481382)
fan = abstract("p0a", 40103221)
assert (
    "24.5 months" in mayo
    and "All patients received 30 Gy" in mayo
    and "in patients with localized disease" in mayo
)
assert "≥30 Gy" in fan and "2016 and 2023" in fan and "21.00" in fan
assert "2006-2023" in text(html.parse(str(raw / "ssrn")).getroot())
assert "Prosp cohort 2016-2020 22" in text(
    xml("PMC11417144").xpath('//tr[contains(.,"Mayo")]')[0]
)
assert "Retrospective 22" in text(
    xml("PMC13426042").xpath('//tr[contains(.,"Cleveland Clinic")]')[0]
)
assert (
    "Twenty-two patients" in mayo
    and "37 patients treated with ultra-hypofractionated" in fan
)
assert not any(x in (mayo + fan).lower() for x in ("sunitinib", "chondrosarcoma"))
correct, printed = "EWSR1-NR4A3", "EWSR1-NR3A3"
uk = xml("PMC11724041")
assert uk.xpath("//table-wrap/caption//xref/@rid") == ["CR220"]
assert "10.1016/j.ejca.2022.11.008" in text(uk.xpath('//ref[@id="CR220"]')[0])
assert printed in row("uk5", "Extraskeletal") and printed in text(uk.find(".//body"))


def emc_line(key, page):
    return next(
        line
        for line in pdf(key)[page - 1].splitlines()
        if "Extraskeletal myxoid chondrosarcoma" in line
    )


assert all(
    x in emc_line("ukPDF", 10) for x in (printed, "Pazopanib [221]", "sunitinib [222]")
)
adapted = emc_line("ref220_1", 15)
assert (
    correct in adapted
    and "Pazopanib [42]" in adapted
    and "sunitinib" not in adapted.lower()
)
assert "31331701" in text(uk.xpath('//ref[@id="CR221"]')[0])
assert "PMC7563993" in text(uk.xpath('//ref[@id="CR222"]')[0])
assert "10.1016/j.adro.2020.06.024" in text(uk.find(".//ref-list"))
prose = "".join(uk.xpath("//body//text()[not(ancestor::table-wrap)]"))
assert "NR3A3" not in prose and "NR4A3" not in prose
assert not xml("ukbroada").xpath(
    "//ArticleTitle[contains(.,'Correction') or contains(.,'Erratum')]"
)
assert read("hgEWSR1")["response"]["docs"][0]["symbol"] == "EWSR1"
older = row("olderhtml", "Extraskeletal")
assert correct in older and "NR3A3-EWS" in older
assert set(read("pmcname")["esearchresult"]["idlist"]) == {"2872748", "11724041"}
assert not xml("ukqa").xpath("//CommentsCorrections")
assert {a["id"] for a in read("ukCorr")["resultList"]["result"]} == {
    "38734790",
    "27891213",
}
assert read("hgNR3A3")["response"]["numFound"] == 0
gene = read("hgNR4A3")["response"]["docs"][0]
assert (
    gene["hgnc_id"] == "HGNC:7982"
    and gene["symbol"] == "NR4A3"
    and gene["status"] == "Approved"
)
assert "NR3A3" not in gene["alias_symbol"] + gene.get("prev_symbol", [])
assert "NR4A3-translocated" in abstract("origqa", 31331701)
assert correct in abstract("origqa", 24703573) and correct in text(
    xml("ukreview").find(".//body")
)
fish = xml("ukPrimary")
assert text(fish.xpath("//table-wrap//thead//tr")[1]).startswith(
    "NR4A3 (CHN) EWSR1 TAF15 TCF12"
)
patterns = Counter(
    tuple(text(c) for c in r.xpath("./td")[7:11])
    for r in fish.xpath("//table-wrap//tbody//tr")
)
assert patterns == {
    ("+", "+", "", ""): 16,
    ("+", "-", "+", ""): 7,
    ("+", "-", "-", "+"): 1,
    ("+", "-", "-", "-"): 2,
}
print(
    "Hashes, citation screen, follow-up, table comparison, symbol and FISH counts verified."
)
