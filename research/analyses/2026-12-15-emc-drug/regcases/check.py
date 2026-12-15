"""Read-only offline checks. Optionally replay source extraction using original bytes."""

import csv
import json
import re
import sys
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
CUES = re.compile(
    r"(?:myxoid|extraskeletal)[ -]+(?:extraskeletal[ -]+)?chondrosarcoma|myxochondrosarcoma|\bNR4A3\b|\bEMCs?\b",
    re.IGNORECASE,
)
DRUG = re.compile(r"regorafenib|Stivarga|BAY[ -]*73[ -]*4506", re.IGNORECASE)
PRIOR = ["PMC12152544", "PMC12205094", "PMC7328961", "PMC7648334", "PMC9883574"]


def read(f):
    return json.loads(f.read_text())


def text(node):
    return "" if node is None else " ".join(" ".join(node.itertext()).split())


def extract(raw):
    from lxml import etree, html

    queries = {}
    for k in ["med", "pmc1", "pmc2", "pmc3", "med2", "portugal", "portugal2", "author"]:
        result = read(raw / k)["esearchresult"]
        assert len(result["idlist"]) == int(result["count"])
        queries[k] = [
            ("PMC" if k.startswith("pmc") else "PMID ") + i for i in result["idlist"]
        ]
    for k in ["ct1", "ct2"]:
        doc = read(raw / k)
        queries[k] = [
            s["protocolSection"]["identificationModule"]["nctId"]
            for s in doc["studies"]
        ]
        assert len(queries[k]) == doc["totalCount"]
        if k == "ct2":
            p = {
                s["protocolSection"]["identificationModule"]["nctId"]: s[
                    "protocolSection"
                ]
                for s in doc["studies"]
            }
            assert re.search(
                r"are not eligible:.{1,85}Extraskeletal myxoid chondrosarcoma",
                p["NCT06820957"]["eligibilityModule"]["eligibilityCriteria"],
                re.DOTALL,
            )
            assert (
                "Mesenchymal Chondrosarcoma"
                in p["NCT02048371"]["conditionsModule"]["conditions"]
            )
    for k, f in [("med2", "abstracts"), ("portugal", "ptabstracts")]:
        articles = etree.parse(raw / f).xpath("//PubmedArticle")
        assert {"PMID " + text(el.find(".//PMID")) for el in articles} == set(
            queries[k]
        )
        for el in articles:
            s = text(el.find(".//ArticleTitle")) + " " + text(el.find(".//Abstract"))
            if k == "med2":
                assert not re.search(r"(?i)myxoid chondrosarcoma|NR4A3", s)
            else:
                assert not re.search(r"(?i)regorafenib|pazopanib|trabectedin", s)
    queries["prior"] = PRIOR
    hits = []
    for i in sorted(
        set().union(*(set(queries[k]) for k in ("pmc1", "pmc2", "pmc3", "prior")))
    ):
        if (raw / i).is_file():
            doc = etree.parse(raw / i)
            s = " ".join(text(x) for x in doc.xpath("//abstract|//body|//floats-group"))
            mode = "xml"
        else:
            doc = html.parse(
                raw / (("ht" if (raw / ("ht" + i)).is_file() else "html") + i)
            )
            for x in doc.xpath(
                '//article//section[@id="references" or @class="ref-list"]'
            ):
                x.drop_tree()
            s = text(doc.find(".//article"))
            mode = "html" if s else "unavailable"
        hits.append(
            {
                "pmcid": i,
                "source": mode,
                "disease_cue": str(len(CUES.findall(s))) if s else "",
                "drug_cue": str(len(DRUG.findall(s))) if s else "",
            }
        )
    return queries, hits


def primary(raw, case):
    from lxml import etree

    assert "36430703" in read(raw / "author")["esearchresult"]["idlist"]
    assert "PMC12939597" in text(etree.parse(raw / "authorabs").getroot())
    frontal = text(etree.parse(raw / "PMC12939597").find("body"))
    assert "sarcomas (n = 28" in frontal and not re.search(
        "chondrosarcoma|pazopanib|NR4A3|trabectedin|regorafenib", frontal, re.IGNORECASE
    )
    from lxml import html

    moon = text(html.parse(raw / "htPMC11813443").find(".//article"))
    assert (
        "Extraskeletal myxoid chondrosarcoma 2 (1.0)" in moon
        and moon.lower().count("regorafenib") == 1
    )
    a = etree.parse(raw / case["pmcid"])
    assert case["doi"] in a.xpath("//article-id/text()")
    tables = a.xpath("//table-wrap")

    def row(n, i):
        rows = [
            text(t)
            for t in tables[n - 1].xpath(".//tbody/tr")
            if text(t).startswith(str(i) + " ")
        ]
        assert len(rows) == 1
        return rows[0]

    assert "EMCS EWSR1 EWSR1-NR4A3 fusion" in row(2, 29)
    assert "Pazopanib Sunitinib" in row(5, 29)
    actual = row(6, 29)
    assert "EMCS EWSR1 —EWSR1-NR4A3 fusion" in actual
    assert "GIST" in row(6, 25) and "Regorafenib" in row(6, 25)
    assert not re.search("Regorafenib|Sunitinib|lung|pulmonary", actual, re.IGNORECASE)
    assert "DP—disease progression" in text(
        tables[5]
    ) and "Since the beginning of targeted therapy" in text(tables[5])
    assert "OS 2 18 months" in actual
    assert re.findall(
        r"(Pazopanib|Doxorubicin|Gemcitabine|Trabectedin)[^×]+× (\d+) cycles (?:→ )?DP",
        actual,
    ) == [(d, str(c)) for d, c in case["cycles_to_reported_progression"].items()]
    assert (
        "received pazopanib, both in the course of standard clinical practice and regardless of NGS results"
        in text(a.find("body"))
    )
    with ZipFile(raw / "ijms-23-14227-s001.zip") as z:
        assert z.namelist() == ["ijms-1974785-supplementary.pdf"]
    with ZipFile(raw / "41392_2025_2278_MOESM1_ESM.docx") as z:
        assert "Others* 9 (18.3%) Metastatic sites Lung 34" in text(
            etree.fromstring(z.read("word/document.xml"))
        )
    main = text(etree.parse(raw / "PMC12205094").find("body"))
    assert (
        "Of the 43 patients evaluated for efficacy" in main
        and "22 (50.0%) showed progressive disease" in main
    )


def main():
    receipts = read(ROOT / "sources.json")
    case = read(ROOT / "extract.json")
    queries = read(ROOT / "search.json")
    with (ROOT / "screen.csv").open() as f:
        hits = list(csv.DictReader(f))
    assert case["cycles_to_reported_progression"] == {
        "Pazopanib": 7,
        "Doxorubicin": 3,
        "Gemcitabine": 3,
        "Trabectedin": 4,
    }
    assert case["overall_survival_months_from_targeted_therapy"] == 18
    assert all(
        case[k] is None
        for k in (
            "stage",
            "lung_status",
            "pretreatment_growth",
            "best_response",
            "progression_free_survival",
            "progression_site",
        )
    )
    assert case["regorafenib_listed"] is False
    assert [
        len(queries[k])
        for k in ["med", "pmc1", "pmc2", "pmc3", "med2", "ct1", "ct2", "portugal"]
    ] == [0, 105, 132, 5, 68, 0, 27, 9]
    assert [x["pmcid"] for x in hits] == sorted(
        set().union(*(set(queries[k]) for k in ("pmc1", "pmc2", "pmc3", "prior")))
    )
    assert all(i in receipts for i in queries["prior"] + [case["pmcid"]])
    assert sum(x["source"] == "unavailable" for x in hits) == 2
    assert (
        sum(
            int(x["disease_cue"] or 0) > 0 and int(x["drug_cue"] or 0) > 0 for x in hits
        )
        == 84
    )
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1])
        for name, d in receipts.items():
            if "sha256" in d:
                assert sha256((raw / name).read_bytes()).hexdigest() == d["sha256"], (
                    name
                )
        assert extract(raw) == (queries, hits)
        primary(raw, case)
        print(
            "Source hashes, screening and primary text checked. Image transcription and interpretation require separate review."
        )
    print(
        f"{len(hits)} articles in screen. Two unavailable. Verified extracted sequence and unknown endpoints."
    )


if __name__ == "__main__":
    main()
