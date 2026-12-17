"""Replay public reporting comparisons, optionally against the frozen source receipts."""

import csv
import gzip
import hashlib
import json
import re
import statistics
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
receipts = json.loads((HERE / "sources.json").read_text())
reports = [
    "21941486",
    "28360467",
    "27162461",
    "21938148",
    "27832806",
    "40704268",
    "42088406",
    "35974707",
    "39086683",
    "24746215",
]
pmcs = [
    "3177793",
    "5351361",
    "4845627",
    "3167989",
    "5105269",
    "12285907",
    "13136674",
    "9527174",
    "11285543",
    "4015728",
]


def rows(n):
    with (HERE / n).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def text(v):
    return " ".join("".join(v.itertext()).split())


def base():
    checks = rows("checks.csv")
    cov = rows("coverage.csv")
    refs = rows("references.csv")
    edges = rows("passages.csv")
    assert [x["id"] for x in checks] == [f"morphology-{n:02}" for n in range(1, 65)]
    assert {r["report"] for r in checks} == {"pmid:" + m for m in reports}
    assert all(
        r["status"]
        in {"compatible", "conditional", "conflict_as_printed", "unresolved"}
        for r in checks
    )
    assert all(r["outcome"] in {"Checked", "Unresolved", "Not applicable"} for r in cov)
    assert len(refs) == 160 and len(edges) == 16
    for row in checks + cov + edges:
        assert all(row.values())
    for m in reports:
        assert {r["area"] for r in cov if r["record"] == "PMID:" + m} == {
            "text",
            "figures",
            "tables",
            "results",
            "supplements",
            "linked sources",
        }
        assert m in receipts["identifiers"]
    for v in receipts["items"].values():
        assert v["url"].startswith("https://") and (
            "error" in v or re.fullmatch("[0-9a-f]{64}", v["sha256"])
        )
    # Independent calculations from printed counts. Age and assay comparisons use different units.
    assert 13.2 / 6.2 > 2 and 11 + 1 + 3 + 3 == 18
    assert round(40 / 83 * 100) == 48 and round(35 / 76 * 100) == 46
    assert sum(x > 50 for x in (89, 72, 17, 28)) == 2
    assert [round(x / 50 * 100) for x in (44, 47)] == [88, 94]
    assert round(16 / 26 * 100) == 62 and 23 + 10 + 1 == 34 and 5 / 10 <= 0.5
    assert 6 + 5 + 6 + 6 + 5 + 6 == 34
    assert 12 + 11 + 27 == 50 and 12 + 10 + 25 - 6 - 1 == 40
    assert 53 + 46 + 163 == 262
    for sizes, pairs, triple in [
        ((1663, 1296, 3142), (297, 131, 220), 259),
        ((2479 - 1663, 2020 - 1296, 5384 - 3142), (202, 54, 122), 128),
    ]:
        assert min(pairs) < triple
        assert all(sizes[i] >= pairs[i - 1] + pairs[i] + triple for i in range(3))
    print("10 reports, 64 comparisons, 160 references and 16 passage records verified")


def supplement(raw):
    meta = json.loads((raw / "agbio2").read_text())["section"]["files"]
    assert len(meta) == 1 and meta[0]["size"] == (raw / "ebidoc").stat().st_size
    assert meta[0]["path"] in (raw / "agweb").read_text()
    with zipfile.ZipFile(raw / "ebidoc") as z:
        table = ET.fromstring(z.read("word/document.xml")).findall(".//{*}tbl")
    assert len(table) == 1
    entries = table[0].findall("./{*}tr")
    bands = []
    with gzip.open(raw / "cytoband", "rt") as f:
        for row in f:
            chrom, left, right, band, _ = row.split()
            bands.append((chrom[3:] + band, int(left), int(right)))
    assert len(entries) == 40
    groups = Counter()
    misses = []
    spans = []
    for i, row in enumerate(entries[1:], 1):
        _, band, group, x, y = [text(t) for t in row.findall("./{*}tc")]
        if not band:
            continue
        groups[group.split("-")[-1]] += 1
        band = band.split("~")[0]
        choices = [
            label
            for label, a, b in bands
            if re.split("[pq]", label)[0] == re.split("[pq]", band)[0]
            and a < int(y)
            and b >= int(x)
        ]
        if band not in choices:
            misses.append((i, band, choices))
        if len(choices) > 1:
            spans.append(i)
    assert groups == Counter(EWSR1=6, NR4A3=5, TAF15=6, TCF12=6, TFG=5, FUS=6)
    assert misses == [(28, "3q12.2", ["3q12.3"])] and spans == [3, 32]


def genome(raw, article):
    import openpyxl

    def sheet(n, index=0):
        wb = openpyxl.load_workbook(
            raw / f"Table{n}.XLSX", data_only=True, read_only=True
        )
        try:
            return list(wb.worksheets[index].values)[1:]
        finally:
            wb.close()

    table = [
        [[text(col) for col in row] for row in t.iter("tr")]
        for t in article.iter("table-wrap")
    ]
    spots = []
    for col in list(zip(*table[0], strict=True))[1:]:
        primary, mapped, pairs = [int(v.replace(",", "")) for v in col[2:5]]
        assert [round(x * 100 / primary, 2) for x in (mapped, pairs)] == list(
            map(float, col[5:7])
        )
        spots.append(primary // 2)
    bases = [int(t.replace(",", "")) for t in table[0][-1][1:]]
    assert [bases[2] - t for t in bases[:2]] == [2449548, 2829175]
    a = text(article)
    for i, p in enumerate(ET.parse(raw / "sradata").iter("EXPERIMENT_PACKAGE")):
        run = p.find(".//RUN")
        sample = p.find(".//SAMPLE")
        alias = sample.get("alias")
        bios = next(
            x.text for x in sample.iter("EXTERNAL_ID") if x.text.startswith("SAMN")
        )
        exp = p.find(".//EXPERIMENT").get("accession")
        assert (
            f"{alias} ({bios}); EXPERIMENT: {alias} ({exp})" in a
            and run.get("accession") in a.split(bios, 1)[1][:129]
        )
        assert (
            int(run.get("total_spots"))
            == spots[{"S1": 3, "S2": 0, "S3": 1, "S4": 2}[alias]]
        )
    assert (
        i == 3
        and "phs003305.v1.p1" in (raw / "dbgap").read_text()
        and "phs003305.v1.p1" not in (raw / "dbgapprinted").read_text()
    )
    rows1 = [t for t in sheet(1) if t[10]]
    sample_rows = [
        [t for t in rows1 if t[10].split("-")[1].split("_")[0] == s]
        for s in ["P", "LM", "PM"]
    ]
    assert len(rows1) == 50 and list(map(len, sample_rows)) == [12, 11, 27]
    assert [sum(t[5] == "Missense_Mutation" for t in g) for g in sample_rows] == [
        11,
        10,
        16,
    ]
    assert Counter(t[6] for t in rows1) == Counter(SNP=38, INS=7, DNP=2, TNP=1, DEL=2)
    assert Counter(t[5] for t in rows1) == Counter(
        Missense_Mutation=37,
        Nonsense_Mutation=4,
        Frame_Shift_Ins=4,
        Frame_Shift_Del=2,
        In_Frame_Ins=2,
        Splice_Site=1,
    )
    for g in ("ARHGEF12", "KCNJ5"):
        assert {t[5] for t in sample_rows[2] if t[0] == g} == {
            "Frame_Shift_Ins",
            "Frame_Shift_Del",
        }
    comp = str.maketrans("ATGC", "TACG")
    subs = Counter(
        (t[7] + t[9]) if t[7] in "CT" else (t[7] + t[9]).translate(comp)
        for t in rows1
        if t[6] == "SNP"
    )
    assert (subs["CT"], subs["TG"], subs["TC"]) == (12, 8, 5)
    for cols, expected in [([0], [6, 3, 24]), ([1, 2, 3, 7, 9], [6, 4, 26])]:
        sets = [{tuple(t[j] for j in cols) for t in g} for g in sample_rows]
        assert [len(sets[i] - sets[i - 1] - sets[i - 2]) for i in range(3)] == expected
        assert [len(sets[i] & sets[i - 1]) for i in range(3)] == [0, 6, 1]
        assert len(set.union(*sets)) == (40 if len(cols) == 1 else 43)
    rows2 = [r for r in sheet(2) if r[1]]
    assert len(rows2) == len(table[1]) - 1 == 5
    for r, out in zip(rows2, table[1][1:], strict=True):
        assert [r[0], r[16], str(r[4]), str(r[5]), r[7]] == out[:2] + out[3:6]
        assert "DEL" in r[12 if out[2] == "GATK" else 14]
        assert abs(float(out[-1]) / r[-1] - 1) < 0.005
    dest = []
    for i, counts in enumerate(((6, 41, 0, 2, 4), (3, 37, 2, 2, 2), (8, 93, 4, 1, 57))):
        rows3 = sheet(3, 2 - i)
        assert all(t[10] == "PASS" for t in rows3)
        assert Counter(t[5] for t in rows3) == Counter(
            dict(zip(["BND", "DEL", "DUP", "INS", "INV"], counts, strict=True))
        )
        sizes = [abs(t[4]) for t in rows3 if isinstance(t[4], int)]
        assert (len(sizes), min(sizes), max(sizes), statistics.median(sizes)) == [
            (47, 26, 206360, 81),
            (43, 38, 121506824, 84),
            (155, 28, 184523626, 98),
        ][i]
        bnd = [
            r
            for r in rows3
            if r[5] == "BND"
            and not (r[1] == 22 and "chr9:" in r[8] and r[11] == "EWSR1")
        ]
        targets = [int(m[1]) for t in bnd if (m := re.search("chr2:([0-9]+)", t[8]))]
        assert (len(bnd), len(targets)) == [(5, 4), (2, 2), (6, 5)][i]
        assert any("L1PA6" in t and t[1] == 5 and "chr2:" in t[8] for t in bnd) == (
            i > 0
        )
        dest.extend(targets)
    assert len(dest) == 11 and max(dest) - min(dest) == 5


def verify(raw):
    for k, v in receipts["items"].items():
        if "sha256" in v:
            assert hashlib.sha256((raw / k).read_bytes()).hexdigest() == v["sha256"], k
    docs = [ET.parse(raw / ("PMC" + k)).getroot() for k in pmcs]
    for n, (m, d) in enumerate(zip(reports, docs, strict=True)):
        assert m in [v.text for v in d.iter("article-id")]
        if n == 9:
            continue
        assert len(list(d.iter("ref"))) == [15, 10, 10, 12, 13, 20, 11, 18, 51][n]
        assert len(list(d.iter("fig"))) == [3, 3, 2, 3, 8, 4, 5, 4, 8][n]
        assert len(list(d.iter("supplementary-material"))) == (3 if n == 8 else 0)
        for k in ET.parse(raw / ("list" + m)).findall(".//{*}Key"):
            if k.text.endswith((".jpg", ".XLSX")):
                assert (raw / k.text.split("/")[-1]).is_file()
        assert any(
            (raw / (tag + m)).exists()
            and json.loads((raw / (tag + m)).read_text())["message"]["total-results"]
            == 0
            for tag in ("notice", "note", "upd")
        )
    assert json.loads((raw / "agup").read_text())["message"]["total-results"] == 0
    assert sum(1 for _ in ET.parse(raw / "cit").iter("Link")) == 15
    cases = [text(v) for v in docs]
    assert "PF-02341066 (a CDK inhibitor)" in cases[1]
    assert "crizotinib (PF-02341066)" in text(ET.parse(raw / "drugs").getroot())
    assert "MET/HGFR" in (raw / "drug").read_text()
    assert "Ewing sarcoma family" in cases[5]
    who = [text(t) for t in ET.parse(raw / "whom").iter("table-wrap")]
    assert any("Table XI." in s and "Extraskeletal myxoid" in s for s in who)
    assert any("Table XII." in s and "Ewing sarcoma" in s for s in who)
    assert "diffuse positivity" in cases[6] and "p63 (focal)" in cases[6]
    assert all(k in cases[7] for k in ("4 mutations/Mb", "22–8", "28–8", "15_supple"))
    assert (
        json.loads((raw / "indio").read_text())["message"]["DOI"]
        == "10.1200/jco.2018.36.15_suppl.11561"
    )
    assert "16 in P, 11 in P, 10 in LM" in cases[8]

    def pdf(k):
        return " ".join(
            subprocess.check_output(
                ["pdftotext", "-layout", str(raw / k), "-"], stderr=subprocess.DEVNULL
            )
            .decode()
            .split()
        )

    n = pdf("pdfPMC6449903")
    j = pdf("PMC3784128.1.pdf")
    assert "Jeh et al (8)" in n and "extraskeletal myxoid chondrosarcoma" in n
    assert "extraskeletal mesenchymal chondrosarcoma" in j and "Thirty months" in j
    assert all(x in pdf("PMC9527174.1.pdf") for x in ("22–8", "28–8"))
    supplement(raw)
    genome(raw, docs[8])
    print(
        "Frozen hashes, article comparisons, supplements, study accessions and plotted denominators checked"
    )


if __name__ == "__main__":
    base()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
