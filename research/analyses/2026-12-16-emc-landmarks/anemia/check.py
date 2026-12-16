"""Validate local extraction. Supply the directory of keyed originals for full replay."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from statistics import median
from subprocess import check_output

HERE = Path(__file__).resolve().parent
SOURCES = json.loads((HERE / "sources.json").read_text())
PIDS = ("22925697", "26185552", "41424163")
RECORDS = ["PMID:" + v for v in PIDS]
DOIS = [SOURCES["identifiers"][v]["doi"] for v in PIDS]
FLAGS = ["cough", "haemoptysis", "dyspnea", "chest_pain", "weight_loss", "missing"]


def read(name):
    with (HERE / (name + ".csv")).open() as f:
        rows = list(csv.DictReader(f))
    assert rows and all(None not in r and all(r.values()) for r in rows)
    return rows


def recount(rows):
    assert [int(r["row"]) for r in rows] == list(range(1, 47))
    assert len({r["reference"] for r in rows}) == 971 - 36 - 36 - 1 - 856 + 3 == 45
    assert [r["row"] for r in rows if r["reference"] == "51"] == ["30", "31"]
    assert all(r[k] in ("0", "1") for r in rows for k in FLAGS)

    def totals(rs):
        return [sum(int(r[k]) for r in rs) for k in FLAGS]

    assert totals(rows) == [21, 11, 15, 12, 4, 1]
    assert [r["row"] for r in rows if r["missing"] == "1"] == ["40"]
    adjusted = [
        dict(r, cough="0", haemoptysis="0") if r["reference"] == "41" else r
        for r in rows
    ]
    assert totals(adjusted) == [20, 10, 15, 12, 4, 1]
    omitted = [r for r in rows if r["reference"] not in {"41", "42", "46"}]
    assert len(omitted) == 43 and totals(omitted) == [20, 9, 14, 12, 4, 1]
    assert [
        round(totals(adjusted)[k] * 100 / den, 1) for den in (46, 45) for k in (0, 1)
    ] == [43.5, 21.7, 44.4, 22.2]
    assert [round(totals(omitted)[k] * 100 / 43, 1) for k in (0, 1)] == [46.5, 20.9]


def validate():
    checks = read("checks")
    assert list(checks[0]) == [
        "id",
        "report",
        "stream",
        "domain",
        "locator",
        "reported",
        "test",
        "status",
        "reader_guidance",
        "root",
    ]
    assert [r["id"] for r in checks] == [f"anemia-{i:02}" for i in range(1, 36)]
    assert Counter(r["report"] for r in checks) == dict(zip(DOIS, (15, 14, 6)))
    assert all(
        r["stream"] in {"primary", "secondary", "downstream", "mixed_context"}
        and r["status"]
        in {"compatible", "conditional", "unresolved", "conflict_as_printed"}
        for r in checks
    )
    coverage = read("coverage")
    assert {r["record"] for r in coverage} == set(RECORDS)
    assert all(
        r["outcome"] in {"Checked", "Unresolved", "Not applicable"} for r in coverage
    )
    for key, n in zip(RECORDS, [7, 3, 0]):
        subset = [r for r in coverage if r["record"] == key]
        assert sum(r["area"] == "figures" for r in subset) == n
        if n:
            assert {r["area"] for r in subset} == {
                "text",
                "tables",
                "figures",
                "results",
                "supplements",
                "linked sources",
            }
    passages = read("passages")
    assert (
        len(passages) == 62
        and len({(r["index"], r["comparator"]) for r in passages}) == 62
    )
    assert all(r["url"].startswith("https://") for r in passages)
    recount(read("symptoms"))
    assert [round(100 * (b - a) / a, 1) for a, b in ((41, 55), (33, 48))] == [
        34.1,
        45.5,
    ]
    assert 54 / 10 == 5.4 and round(220 / 74, 2) == 2.97
    assert [
        round(100 * n / d) for n, d in [(40, 83), (35, 76), (16, 18), (3, 18), (4, 10)]
    ] == [48, 46, 89, 17, 40]
    for s in SOURCES["items"].values():
        assert (
            "url" in s
            and "checked" in s
            and ("error" in s or re.fullmatch(r"[a-f0-9]{64}", s["sha256"]))
        )


def replay(root):
    from lxml import etree as et
    from lxml import html

    def xml(key):
        return et.parse(str(root / key))

    def data(key):
        return json.loads((root / key).read_text())

    def text(x):
        if x is None:
            return ""
        return " ".join("".join(x.itertext()).split())

    def pages(k):
        return (
            check_output(["pdftotext", "-layout", str(root / k), "-"])
            .decode()
            .split("\f")
        )

    def table(k, index):
        t = xml(k).xpath("//table-wrap")[index - 1]
        return [[text(c) for c in tr] for tr in t.xpath(".//tr")][1:]

    for key, source in SOURCES["items"].items():
        if "sha256" in source:
            blob = (root / key).read_bytes()
            assert (
                len(blob) == int(source["bytes"])
                and hashlib.sha256(blob).hexdigest() == source["sha256"]
            ), key
    for k in ("updates22925697", "upf", "updateR"):
        assert data(k)["message"]["total-results"] == 0
    articles = {
        text(n.find(".//PMID")): n
        for k in ("refmeta", "citepm", "earlier")
        for n in xml(k).xpath("//PubmedArticle")
    }
    for k in PIDS:
        assert not articles[k].xpath(".//CommentsCorrections")

    def abstract(k):
        return text(articles[k].find(".//Abstract"))

    for k, pid, figs, nref in zip(("PMC3487864", "PMC4495793"), PIDS, (7, 3), (20, 11)):
        x = xml(k)
        assert len(x.xpath("//fig")) == figs and not x.xpath(
            "//table-wrap|//supplementary-material"
        )
        names = [
            text(t).split("/")[-1] for t in xml("listing" + pid).findall(".//{*}Key")
        ]
        assert len(names) == figs + 4 and sum(t.endswith(".jpg") for t in names) == figs
        refs = x.xpath("//ref")
        passages = [
            r
            for r in read("passages")
            if r["index"] == "PMID:" + pid and r["direction"] == "cites"
        ]
        assert len(refs) == len(passages) == nref
        for ref, r in zip(refs, passages):
            ids = ref.xpath('.//pub-id[@pub-id-type="pmid"]/text()')
            if ids:
                assert r["comparator"] == "PMID:" + ids[0] and ids[0] in articles
    z = text(xml("PMC3487864").find("body"))
    assert (
        z.index("without cough, sputum, and hemoptysis")
        < z.index("cured by transfusion")
        < z.index("underwent left upper lobectomy")
        < z.index("corrected just after")
    )
    assert all(
        t in z
        for t in (
            "41 × 33 mm",
            "55 × 48 mm",
            "Hb 54 g/L",
            "2.2 μmol/L",
            "74 μmol/L",
            "32 months",
        )
    )
    assert "without cough, sputum, and hemoptysis" in pages("pdf22925697")[0]
    assert "10 years and 2 years" in abstract("3731040") and "EWSR1-CREB1" in abstract(
        "21997693"
    )
    f = text(xml("PMC4495793").getroot())
    assert f.count("tiers supérieur") >= 2 and "tiers moyen" in f
    assert all(
        t in f
        for t in (
            "hypo intense en T2",
            "pondérée T2",
            "hypersignal",
            "6 semaines",
            "12 mois",
            "ne répond pas à la chimiothérapie",
            "toujours la vimentine",
        )
    )
    fp = pages("pdf26185552")
    assert (
        "hypo intense en T2" in fp[1]
        and "ne répond pas à la chimiothérapie" in fp[2]
        and "hypersignal" in fp[3]
    )
    assert "one partial, one complete" in abstract(
        "11153986"
    ) and "six patients who received chemotherapy" in abstract("11153986")
    assert Counter(t[8] for t in table("PMC3879193", 2)) == {
        "PR": 4,
        "PD": 3,
        "SD": 3,
        "NV": 1,
    }
    stains = html.fromstring((root / "mayotable").read_text()).xpath("//tr")
    panel = {
        text(row[0]): [text(i) for i in row[1:]] for row in stains if len(row) == 19
    }
    for name, num in [
        ("Vimentin", 16),
        ("MIC2", 0),
        ("Cytokeratin", 0),
        ("EMA", 5),
        ("S-100", 3),
    ]:
        assert len(panel[name]) == 18 and sum("+" in s for s in panel[name]) == num
    assert "two tumours focally expressed S100" in abstract("10469211")
    assert "40 (48%) of 83" in abstract("10366145") and "35 (46%) of 76" in abstract(
        "10366145"
    )
    review = table("PMC12722692", 2)
    assert (
        len(review) == 46
        and review[31][2] == "Cough, Haemoptysis"
        and "Zhou" in review[31][0]
    )
    assert "Zhou Q." in pages("reviewpdf")[5] and "Haemoptysis" in pages("reviewpdf")[5]
    assert (
        sum(r[1].endswith("/M") for r in review) == 25
        and median([int(r[1].split("/")[0]) for r in review]) == 52
    )
    for j, (row, x) in enumerate(zip(review, read("symptoms"), strict=True)):
        assert (row[0].split()[-1] if row[0] else "51") == x["reference"]
        words = (
            "cough",
            "haemoptysis",
            "dyspnea",
            "chest pain",
            "weight loss",
            "no data",
        )
        assert [int(w in row[2].lower()) for w in words] == [
            int(x[k]) for k in FLAGS
        ], j
    rv = text(xml("PMC12722692").find("body"))
    assert (
        "myxoid sarcoma were excluded" in rv
        and "EWSR1-NR4A3" in rv
        and "outside the scope" in rv
    )
    assert "intermittent hemoptysis" in text(xml("PMC5011171").find("body"))
    assert (
        "acute onset of dyspnea" in pages("srcnon7")[0]
        and "6 month postoperative" in pages("srcnon7")[1]
    )
    assert "EMC” [13]" in " ".join(pages("srcnon5"))
    assert (
        "deemed" in str(data("ss22925697")["data"])
        and data("c7cr")["message"]["reference"][3]["DOI"] == DOIS[0]
    )
    assert len(xml("PMC7827372").xpath("//ref")) == 7 and "Zhou" not in text(
        xml("PMC7827372").find("back")
    )
    assert "33500692" in data("cites22925697")["linksets"][0]["linksetdbs"][0]["links"]

    assert not data("reviewss")["data"] and not data("reviewopen")
    assert "linksetdbs" not in data("reviewcites")["linksets"][0]
    assert data("cdx") == [] and not data("archive2")["archived_snapshots"]
    thyroid_refs = articles["33500692"].findall(".//Reference")
    assert len(thyroid_refs) == 7 and all(
        "22925697" not in text(v) for v in thyroid_refs
    )
    pm_by_doi = {
        text(
            n.find('./PubmedData/ArticleIdList/ArticleId[@IdType="doi"]')
        ).lower(): "PMID:" + pid
        for pid, n in articles.items()
    }
    for pid in PIDS[:2]:
        mentions = set()
        for item in data("open" + pid):
            mentions.update(
                tok[4:].lower()
                for tok in item["citing"].split()
                if tok.startswith("doi:")
            )
            mentions.update(
                "PMID:" + tok[5:]
                for tok in item["citing"].split()
                if tok.startswith("pmid:")
            )
        for row in data("ss" + pid)["data"]:
            ids = row["citingPaper"]["externalIds"]
            if "DOI" in ids:
                mentions.add(ids["DOI"].lower())
            elif "PubMed" in ids:
                mentions.add("PMID:" + ids["PubMed"])
            else:
                mentions.add("CorpusID:" + str(ids["CorpusId"]))
        mentions.update(
            "PMID:" + v
            for v in data("cites" + pid)["linksets"][0]["linksetdbs"][0]["links"]
        )
        expected = {pm_by_doi.get(v, v) for v in mentions}
        assert expected == {
            r["comparator"]
            for r in read("passages")
            if r["index"] == "PMID:" + pid and r["direction"] == "linked from"
        }


if __name__ == "__main__":
    validate()
    if len(sys.argv) > 1:
        replay(Path(sys.argv[1]))
    print(
        "Validated 35 checks, 62 reference and citation leads and 46 symptom rows."
        + (" Originals replayed." if len(sys.argv) > 1 else " Local files only.")
    )
