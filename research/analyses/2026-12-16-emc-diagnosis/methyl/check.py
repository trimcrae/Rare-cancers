"""Verify patient labels and array links independently of diagnostic interpretation."""

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from statistics import median

here = Path(__file__).resolve().parent


def rows(k):
    with (here / (k + ".csv")).open() as f:
        return list(csv.DictReader(f))


cases = rows("malik")
arrays = rows("arrays")
cite = rows("citing")
assert [int(x["case"]) for x in cases] == list(range(16, 31))
assert [x["case"] for x in cases if x["cluster"] == "EMCS"] == ["19", "21", "30"]
assert [x["case"] for x in cases if x["other_map"] == "EMCS"] == ["21"]
assert [x["case"] for x in cases if "::" in x["RNA"]] == ["21", "22", "23"]
assert (
    cases[5]["RNA"] == "TAF15::NR4A3"
    and cases[3]["RNA"] == cases[-1]["RNA"] == "Negative"
)
assert all(x["cluster"] == "ES" and x["RNA"] == "Negative" for x in cases[:2])
assert [sum("N/A" not in x["RNA"] for x in a) for a in [cases[:7], cases[7:]]] == [6, 5]
assert (
    sum(x["consistent"] == "Consistent" for x in cases) == 7
    and round(100 * 7 / 22) == 32
)
assert [100 * n / 10 for n in (7, 9)] == [70, 90]
assert median([39, 42, 44, 45, 52, 57, 57, 64, 67, 79]) == 54.5
assert len(arrays) == 10 and all(
    len({x[k] for x in arrays}) == 10
    for k in ["reference", "row2019", "row2021", "accession"]
)
assert Counter(x["platform"] for x in arrays) == {"GPL13534": 9, "GPL21145": 1}
assert len(cite) == 61 and sum(x["refs"] == "1" for x in cite) == 34
assert sum(x["emc_phrase"] == "yes" for x in cite) == 10
assert len(range(1, 8)) + 1 + len(range(16, 19)) + 1 == 12 > 7 + 2 + 1
assert [x["id"] for x in rows("checks")] == [f"methyl-{i:02d}" for i in range(1, 36)]


def verify(d):
    import zipfile

    import numpy as np
    import openpyxl
    from lxml import etree as ET
    from lxml import html
    from PIL import Image

    def data(k):
        return (d / k).read_bytes()

    def xml(k):
        return ET.fromstring(data(k))

    def words(e):
        return " ".join(" ".join(e.itertext()).split())

    def sheets(k):
        with (d / k).open("rb") as f:
            w = openpyxl.load_workbook(f, data_only=True)
            z = [list(s.values) for s in w]
            w.close()
            return z

    def doc(k):
        with zipfile.ZipFile(d / k) as docx:
            root = ET.fromstring(docx.read("word/document.xml"))
        return " ".join(
            "".join(z.text or "" for z in x.findall(".//{*}t"))
            for x in root.findall(".//{*}p")
        )

    src = json.loads((here / "sources.json").read_bytes())
    for k, r in src["receipts"].items():
        if "sha256" in r:
            assert hashlib.sha256(data(k)).hexdigest() == r["sha256"], k
    for k, r in src["papers"].items():
        ac = next(x for x in xml(r["file"]) if x.findtext("MedlineCitation/PMID") == k)
        assert (
            ac.findtext('PubmedData/ArticleIdList/ArticleId[@IdType="doi"]') == r["doi"]
        )
    for k in ["notice", "notice2", "notice3", "err2", "mNotice4"]:
        assert json.loads(data(k))["message"]["total-results"] == 0
    for i, ext in enumerate(["docx", "xlsx", "docx"], 1):
        assert data("m" + str(i)) == data(f"428_2024_3977_MOESM{i}_ESM." + ext)
    m = sheets("m2")
    s = m[0][2:32]
    assert len(s) == 30 and len({x[0] for x in s}) == 30
    assert [int(x[0].split()[-1]) for x in m[1][2:]] == list(range(1, 16))
    assert Counter(x[5] for x in s) == {"Malignant": 23, "Benign": 7}
    assert Counter(x[4] for x in s) == {"Excision": 15, "Biopsy": 15}
    assert [sum(x[i].startswith("Pos") for x in s[15:22]) for i in range(9, 16)] == [
        3,
        7,
        7,
        2,
        1,
        1,
        4,
    ]
    assert [x[20].strip() for x in s[:7]] == ["EWSR1::KLF15"] * 4 + [
        "EWSR1::PBX3"
    ] * 2 + ["EWSR1::POU5F1"]
    for x, y in zip(s[15:], cases, strict=True):
        assert list(y.values()) == [
            x[0].split()[-1],
            x[4],
            x[5],
            x[17].split()[-1],
            *x[18:21],
        ]
    for k in ["PMC11949712", "PMC11949712.2.xml"]:
        t = xml(k)
        tab = {
            words(x).split()[1]: x
            for x in t.xpath("//table-wrap//tr[td]")
            if words(x).startswith("Case ")
        }
        assert len(tab) == 30
        for i in ["19", "21", "30"]:
            assert "EMCS" in words(tab[i])
        assert "TAF15::NR4A3" in words(tab["21"]).replace(" ", "")
        assert "extraskeletal mesenchymal chondrosarcoma" in words(t)
        assert "extraskeletal myxoid chondrosarcoma" in words(t)
    assert "extraskeletal mesenchymal chondrosarcoma" in words(
        html.fromstring(data("mtn"))
    )
    t = words(xml("PMC11949712.2.xml"))
    assert all(
        x in t
        for x in ["21 (70%) malignant", "29 patients", "Cases 1 and 2", "GSE140686"]
    )
    assert "For cases 16 and 17" in doc("m1") and "In case 25" in doc("m1")
    assert all(
        x in doc("m3")
        for x in [
            "(case 21)",
            "(case 22)",
            "(case 25)",
            "(case 26)",
            "TAF15::NR4A3",
            "35-year-old female",
        ]
    )
    assert (
        s[20][1:4] == (35, "M", "Anterior abdominal wall")
        and s[21][1:4] == (31, "F", "Ankle")
        and s[29][3] == "Lung/Pleura"
    )
    a = sheets("supp")[0][2:]
    assert len(a) == len({x[0] for x in a}) == 143
    assert len({x[7] for x in a}) == 142
    assert [i for i, x in enumerate(a, 3) if x[7] == a[138][7]] == [141, 143]
    assert a[138][5] == a[140][5] == "SBRCT (CIC-Group)"
    assert [
        sum(x[5].startswith(k) for x in a)
        for k in [
            "Angiomatoid",
            "Clear cell",
            "Desmoplastic",
            "EwS",
            "EWSR1-N",
            "Extraskeletal",
            "Myxoid",
            "SBRCT (BCOR",
            "SBRCT (CIC",
        ]
    ] == [7, 7, 28, 31, 5, 10, 29, 10, 16]
    assert len({x[0] for x in a} & {x[0] for x in sheets("alink6")[0]}) == 12
    assert sheets("blink1")[0][7][:2] == ("Mesenchymal chondrosarcoma", 9)
    assert "extraskeletal myxoid" not in str(sheets("blink1")[0]).lower()
    with Image.open(d / "cfig2") as im:
        p = np.asarray(im)[76:94, :, :].mean(axis=0)
        assert np.array_equal(
            np.where(np.linalg.norm(p - [182, 217, 149], axis=1) < 40)[0],
            np.arange(310, 333),
        )
    for k, n, med, lo, hi in [
        ("EwS", 29, 17, 3, 63),
        ("EWSR1-N", 5, 39, 16, 56),
        ("SBRCT (BCOR", 9, 14, 0, 22),
        ("SBRCT (CIC", 15, 26, 12, 49),
        ("Extraskeletal", 10, 54.5, 39, 79),
    ]:
        ages = [x[1] for x in a if x[5].startswith(k) and isinstance(x[1], int)]
        assert (len(ages), median(ages), min(ages), max(ages)) == (n, med, lo, hi)
    g = {}
    for b in data("gsml").decode().split("^SAMPLE = ")[1:]:
        k = re.findall(
            r"!Sample_description = (REFERENCE_SAMPLE \d+|VALIDATION_SAMPLE \d+)", b
        )[0]
        assert k not in g
        g[k] = (
            b.splitlines()[0],
            re.findall(r"!Sample_platform_id = (GPL\d+)", b)[0],
            re.findall(r"!Sample_supplementary_file = .*/([^/\r\n]+idat.gz)", b),
        )
    r = sheets("cl8")[0][1:1078]
    v = sheets("cl10")[0][1:]
    assert len(g) == len({x[9] for x in r} | {x[14] for x in v}) == 1505
    for items, pos in [(r, 9), (v, 14)]:
        for x in items:
            gsm, _, files = g[x[0]]
            assert sorted(files) == [
                gsm + "_" + x[pos] + "_" + c + ".idat.gz" for c in ("Grn", "Red")
            ]
    assert "reclassification" in v[53][10] and v[53][6] == "SEF"
    assert sum(x[7] in {z[9] for z in r} for x in a) == 125
    assert not {x[7] for x in a} & {z[14] for z in v}
    assert [i for i, x in enumerate(r, 2) if x[4].startswith("Extraskeletal")] == [
        int(x["row2021"]) for x in arrays
    ]
    for item in arrays:
        x = a[int(item["row2019"]) - 3]
        y = r[int(item["row2021"]) - 2]
        assert (
            x[7] == y[9]
            and x[5] == y[4]
            and x[3] == y[2] == "Primary"
            and x[6] == y[6] == "FFPE"
        )
        assert x[4] == (y[3] or "N/A")
        assert y[0] == "REFERENCE_SAMPLE " + item["reference"]
        assert g[y[0]][:2] == (item["accession"], item["platform"])
    z = a[78:88]
    assert sum("limbs" in x[4] for x in z) == 7 and sum(x[4] == "N/A" for x in z) == 2
    assert sum(x[2] == "Male" for x in z) == 5
    t = sheets("cl9")[0][11]
    assert (
        t[5:8] == (10, "54 (39-79)", 1)
        and "55 years" in t[11]
        and "90%" in t[10]
        and "30895378" in t[12]
    )
    assert sheets("cl11")[0][29] == ("EMCS", "EMCS", 1, 1)
    controls = {
        x[9]
        for x in r
        if x[4]
        in [
            "Synovial sarcoma",
            "Myxoid liposarcoma",
            "Low-grade fibromyxoid sarcoma",
            "Sclerosing epithelioid sarcoma",
        ]
        and x[2] == "Primary"
        and x[6] == "FFPE"
    }
    linked = [x for x in a if x[7] in controls]
    assert (
        len(controls) == 62
        and len(linked) == 25
        and sum(isinstance(x[1], int) for x in linked) == 24
        and {x[5] for x in linked} == {"Myxoid liposarcoma"}
    )
    assert [r["index_id"] for r in cite] == [
        x["id"] for x in json.loads(data("citations"))["citationList"]["citation"]
    ]
    parents = {
        x.findtext("MedlineCitation/PMID"): x.findtext(
            'PubmedData/ArticleIdList/ArticleId[@IdType="pmc"]'
        )
        or ""
        for k in ["cites0", "cites20", "cites40", "medlast"]
        for x in xml(k)
    }
    for x in cite:
        v = x["pmcid"]
        assert parents.get(x["index_id"], "") == v
        if not v:
            continue
        ht = (d / (v + "html")).exists()
        dt = html.parse(str(d / (v + "html"))) if ht else xml(v)
        refs = [
            e
            for e in dt.xpath("//li[@id]" if ht else "//ref")
            if any(
                z in words(e).lower()
                for z in [
                    "10.1007/s00432-019-02895-2",
                    "30895378",
                    "methylation profiling distinguishes ewing",
                ]
            )
        ]
        assert len(refs) == 1
        assert (
            "extraskeletal myxoid"
            in " ".join(words(e) for e in dt.xpath("//p" if ht else "//body")).lower()
        ) == (x["emc_phrase"] == "yes")
    y = words(xml("PMC12910854"))
    assert "16–18 and 30" in y and "45 new cases, 7 previously published" in y
    assert "GSE279837" in words(xml("PMC11949712"))
    assert "GSE243075" in words(xml("PMC11949712.2.xml"))
    assert "GSE243075" in words(html.fromstring(data("mm")))
    assert "GSE243075" in y and "39332710" in y
    sal = data("GSE243075").decode()
    assert (
        "39332710" in sal
        and "salivary gland tumors" in sal
        and sal.count("^SAMPLE = ") == 363
    )
    met = data("GSE279837").decode()
    assert "Reappraisal of Soft Tissue Myoepithelial Tumors" in met
    assert sorted(map(int, re.findall(r"!Sample_title = Case (\d+)", met))) == list(
        range(1, 31)
    )
    pos = set()
    for b in met.split("^SAMPLE = ")[1:]:
        gsm = b.splitlines()[0]
        chip = re.search(r"!Sample_description = (\w+)_Grn.idat", b)[1]
        pos.add(chip)
        assert all(f"{gsm}_{chip}_{c}.idat.gz" in b for c in ["Grn", "Red"])
        if "!Sample_title = Case 21" in b:
            assert gsm == "GSM8581809"
    assert len(pos) == 30 and not pos.intersection(
        {z[9] for z in r} | {z[14] for z in v}
    )
    other = data("GSE300102").decode()
    assert other.count("!Sample_platform_id = GPL33022") == 52
    assert other.count("histology: NFATC2-rearranged sarcoma") == 5
    assert "Extraskeletal myxoid chondrosarcoma 0/8" in words(xml("PMC8097869"))
    print("Archive checks passed for supplements, cohorts, GEO and citation joins")


if len(sys.argv) > 1:
    verify(Path(sys.argv[1]))
print("Checked ten linked EMC records and the fifteen alternative classifications")
