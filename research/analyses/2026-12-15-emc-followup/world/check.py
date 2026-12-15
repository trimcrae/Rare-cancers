"""Check archived study links. With raw cache, repeat the machine screen and text checks."""

import csv
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = json.loads((HERE / "sources.json").read_text())
STUDIES = {
    "PMC12660641": "local progression",
    "PMC11816224": "drug unlinked",
    "PMC7771031": "site unlinked",
    "PMC2716937": "assessed, restricted result",
    "PMC5687737": "prior drug",
    "PMC5006122": "diagnosis and drug unlinked",
    "PMC9693140": "drug option",
    "PMC6280406": "citation only",
    "PMC7674086": "combination",
    "PMC3534218": "Italian series",
    "PMC5400622": "Michigan",
    "PMC6073125": "Italian series",
}
SCANS = {"xml": 175, "html": 21, "pdf": 5}
DRUG = r"sunitin[iu]b|sutent|su-?0?11248"
DISEASE = r"NR4A3|myxoid\s+chondrosarcoma"
CR = ["cr", "sp", "fr", "ru", "br", "jp", "china"]


def rawcheck(root):
    from lxml import etree, html

    def flat(el):
        return " ".join(" ".join(el.itertext()).split())

    def pdf(src):
        return subprocess.run(
            ["pdftotext", str(root / src), "-"], check=True, capture_output=True
        ).stdout.decode()

    def obj(src):
        return json.loads((root / src).read_text())

    for name, row in SOURCES.items():
        if "sha256" in row:
            assert (
                hashlib.sha256((root / name).read_bytes()).hexdigest() == row["sha256"]
            ), name
    e = obj("ep")
    pmc = {"PMC" + n for n in obj("pmc")["esearchresult"]["idlist"]}
    ep = {a["pmcid"] for a in e["resultList"]["result"] if "pmcid" in a}
    assert (len(pmc), len(ep), len(pmc | ep)) == (197, 119, 201)
    assert [len(obj(i)["message"]["items"]) for i in CR] == [150, 40, 40, 1, 40, 40, 40]
    assert obj("pub")["esearchresult"]["count"] == "5"
    rows = []
    texts = {}
    for p in sorted(pmc | ep):
        name = ""
        fmt = "missing"
        b = ""
        if p == "PMC12772631":
            name = "jca.pdf"
            fmt = "pdf"
            b = " ".join(pdf(name).split())
        elif p == "PMC2265418":
            name = "pedfull"
            fmt = "html"
            b = flat(html.parse(str(root / name)).xpath("//article")[0]).split(
                "References"
            )[0]
        elif p in SOURCES:
            fmt = "xml"
            name = p
            tree = etree.parse(str(root / name))
            b = " ".join(
                flat(i)
                for i in tree.xpath(
                    "//body|//floats-group|//article-meta/abstract|//supplementary-material|//app-group"
                )
            )
        elif p + "ht" in SOURCES:
            fmt = "html"
            name = p + "ht"
            b = flat(html.parse(str(root / name)).xpath("//article")[0]).split(
                "References"
            )[0]
        elif "sha256" in SOURCES.get("epdf" + p[3:], {}):
            fmt = "pdf"
            name = "epdf" + p[3:]
            b = " ".join(pdf(name).split())
        assert b, name
        texts[p] = b
        rows.append(
            [
                p,
                fmt,
                name,
                str(int(bool(re.search(DISEASE, b, re.IGNORECASE)))) if b else "",
                str(int(bool(re.search(DRUG, b, re.IGNORECASE)))) if b else "",
                STUDIES.get(p, ""),
            ]
        )

    def ordered(p, items):
        pos = 0
        for token in items:
            pos = texts[p].index(token, pos) + len(token)

    ordered(
        "PMC12660641",
        [
            "NR4A3 gene rearrangement",
            "March 2016",
            "2.5 cm",
            "left perineum",
            "first-line sunitinib",
            "After 6 months of treatment",
            "4.1 cm",
            "local disease progression",
            "atezolizumab",
            "November 2017",
            "negative for metastatic disease",
            "February 2018",
            "trabectedin",
            "May 2018",
            "pulmonary nodules suspicious",
            "August 2018",
            "stable pulmonary metastases",
            "August 2019",
            "enlarging bilateral lung metastases",
            "January 2020",
            "May 2020",
            "full resolution",
        ],
    )
    ordered(
        "PMC11816224",
        [
            "pazopanib (n = 4)",
            "sunitinib (n = 2)",
            "pulmonary metastatectomy",
            "EWSR1::NR4A3 extra-skeletal myxoid chondrosarcoma (Patient 4)",
        ],
    )
    ordered(
        "PMC7771031",
        [
            "pazopanib n=4",
            "sunitinib n=1",
            "but one patient (bone) recurred within the lung (n=12",
        ],
    )
    ordered("PMC5687737", ["Sunitinib, radiation, nivolumab 19 SD"])
    ordered(
        "PMC5006122",
        [
            "One patient was treated with sunitinib",
            "myxoid chondrosarcoma (2)",
            "14 Myxo Vertebral lesions",
        ],
    )
    assert "myxoid chondrosarcoma (2)" in pdf("mdvep")
    assert "Extraskeletal myxoid chondrosarcoma" in texts["PMC2716937"]
    assert "Progressive disease" in pdf("jpdf") and "エリブリン" in pdf("jpdf")
    assert "nódulos pulmonares" in pdf("bpdf")
    assert "sunitinib" not in pdf("bpdf").lower()
    assert not re.search(r"sunitinib|スニチニブ", pdf("jpdf"), re.IGNORECASE)
    assert "sunitinib" not in (root / "france").read_bytes().lower().decode("latin1")
    assert len(etree.parse(str(root / "puba")).xpath("//PubmedArticle")) == 5
    assert obj("cpub")["esearchresult"]["idlist"] == ["39941809"]
    cited = obj("ccited")["linksets"][0]["linksetdbs"][0]["links"]
    assert (
        set(cited)
        == set(
            etree.parse(str(root / "cciteda")).xpath("//MedlineCitation/PMID/text()")
        )
        == {"42929982", "42412037"}
    )
    return rows


def main():
    rows = list(csv.reader((HERE / "screen.csv").read_text().splitlines()))[1:]
    assert len(rows) == len({r[0] for r in rows}) == 201
    assert Counter(r[1] for r in rows) == SCANS
    assert sum(r[3] == r[4] == "1" for r in rows) == 150
    timeline = list(csv.DictReader((HERE / "cork.csv").read_text().splitlines()))
    assert len(timeline) == 8 and all(r["source"] == "PMC12660641" for r in timeline)
    assert [r["size_cm"] for r in timeline] == ["2.5", "4.1"] + [""] * 6
    assert [r["site"] for r in timeline] == ["left perineum"] * 2 + [
        "systemic staging"
    ] + ["lungs"] * 5
    assert [r["when"] for r in timeline[2:]] == [
        "2017-11",
        "2018-05",
        "2018-08",
        "2019-08",
        "2020-01",
        "2020-05",
    ]
    assert all("sunitinib" not in r["context"] for r in timeline[2:])
    assert (
        SOURCES["patient4.jpg"]["sha256"]
        == "3ac43aa74c2a267b004dcb682217871bc4437ceb78e7981bb8791de63bf1f754"
    )

    assert {r[0]: r[5] for r in rows if r[5]} == STUDIES
    for r in rows:
        assert r[2] in SOURCES and r[3] in ("0", "1") and r[4] in ("0", "1")
    for row in SOURCES.values():
        assert row["checked"].startswith("2026-12-15") and row["url"].startswith(
            "https://"
        )
        assert row.get("error") or (
            row["bytes"] > 0 and re.fullmatch("[0-9a-f]{64}", row["sha256"])
        )
    if len(sys.argv) > 1:
        assert rows == rawcheck(Path(sys.argv[1]))
    print(
        "201 article identifiers, 12 selected routes. "
        + ("Cache and text rechecked." if len(sys.argv) > 1 else "Offline checks only.")
    )


if __name__ == "__main__":
    main()
