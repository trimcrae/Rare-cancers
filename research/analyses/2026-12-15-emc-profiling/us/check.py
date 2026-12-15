"""Reconcile model and specimen labels and compare two independent file formats."""

import csv
import io
import json
import re
import sys
import zipfile
from collections import Counter
from hashlib import sha256
from pathlib import Path

here = Path(__file__).resolve().parent
sources = json.loads((here / "sources.json").read_text())
pdmr = "pancan_pdmr_2025"
msk = "msk_impact_50k_2026"
model = "194179-226-R"
emc = "Extraskeletal Myxoid Chondrosarcoma"
osteo = (
    "Extraskeletal osteosarcoma with giant cells and focal chondroid differentiation"
)


def fields(p):
    with p.open() as f:
        return list(
            csv.DictReader((x for x in f if not x.startswith("#")), delimiter="\t")
        )


def extract(folder):
    from lxml import etree as et
    from lxml import html
    from openpyxl import load_workbook

    def j(n):
        return json.loads((folder / n).read_text())

    def t(x):
        return " ".join(" ".join(x.itertext()).split())

    def book(n):
        return load_workbook((folder / n).open("rb"), read_only=True, data_only=True)

    for k, v in sources.items():
        if v.get("status") == 200:
            p = folder / k
            assert (
                p.stat().st_size == v["bytes"]
                and sha256(p.read_bytes()).hexdigest() == v["sha256"]
            ), k
    print("Verified source digests.")

    def page(n):
        return html.parse(str(folder / n))

    def body(n):
        return " ".join(
            " ".join(page(n).xpath("//body//text()[not(ancestor::script)]")).split()
        )

    assert [r["name"] for r in j("types") if r["shortName"] == "EMCHS"] == [emc]
    assert "OncoTree Code EMCHS" in body("p3new")
    assert osteo in body("p3new") and body("p3new").count("Treatment naive NA 0") == 2
    assert page("p3new").xpath(
        '//input[starts-with(@id,"P3_HASMETASTATICDISEASE") and @checked]/@data-display'
    ) == ["Not Reported"]
    assert "Provided Tissue Origin Unknown" in body("p4new") and "Thigh Mass" in body(
        "p4new"
    )
    assert "OncoTree Code CHS" in body("secmodel")
    assert all(
        "Soft Tissue Sarcoma" in str(j(k)) and "P4_SPECIMENSEQNBR:10960" in str(j(k))
        for k in ("S-CMO4118", "S-CMO4435", "S-CMO4064")
    )
    assert j("nupd2")["message"]["total-results"] == 0
    w = book("MOESM3")
    m = list(w.worksheets[0].values)[2:]
    s = list(w.worksheets[1].values)[2:]
    assert (
        len(m) == 1027
        and len(s) == 6272
        and len({r[1] for r in m}) == 1027
        and len({r[2] for r in s}) == 6272
    )
    hits = [
        i
        for i, r in enumerate(m, 3)
        if r[2] in ("EMCHS", "MYCHS")
        or re.search("myxoid.?.?chondrosarcoma|NR4A3", str(r), re.IGNORECASE)
    ]
    assert (
        hits == [106] and m[103][1:3] == (model, "EMCHS") and m[103][6].strip() == osteo
    )
    cases = {r[2]: r[3] for r in s if r[1] == model}
    out_origin = Counter(cases.values())
    assert out_origin == {"Originator": 1, "PDC": 1, "PDOrg": 1, "P0": 2, "P1": 4}
    assert len(cases) == 9 and len([r for r in m if r[2] == "CHS"]) == 1
    assert sum(1 for v in cases.values() if v in ("P0", "P1")) == 6
    a = fields(folder / "gitsa")
    b = fields(folder / "gitpa")
    assert len(a) == 6272 and {r["SAMPLE_ID"] for r in a} == {r[2] for r in s}
    assert {
        r["SAMPLE_ID"]: r["PASSAGE"] for r in a if r["ONCOTREE_CODE"] == "EMCHS"
    } == cases
    keys = {r["PATIENT_ID"] for r in a if r["SAMPLE_ID"] in cases}
    assert len(keys) == 1
    assert [
        r["DIAGNOSIS_SUBTYPE"].strip().lower() for r in b if r["PATIENT_ID"] in keys
    ] == [osteo.lower()]
    assert [r["value"].lower() for r in j("apis") if r["patientId"] in keys] == [
        osteo.lower()
    ]
    for n, v in [("api2", "EMCHS"), ("api3", emc)]:
        assert {r["sampleId"] for r in j(n) if r["value"] == v} == set(cases)
    assert all(x["patientId"] in keys for x in j("api2") if x["sampleId"] in cases)
    assert [
        x["sampleId"] for x in j("api3") if x["value"] == "Myxoid Chondrosarcoma"
    ] == []
    out = {}
    orig = j("orig_live")
    orig_ids = {x["sampleId"] for x in orig if x["value"].lower() == emc.lower()}
    assert len(orig) == 10194 and len(orig_ids) == 2
    assert len({x["patientId"] for x in orig if x["sampleId"] in orig_ids}) == 2
    assert orig_ids == {
        r["SAMPLE_ID"]
        for r in fields(folder / "orig_sample")
        if r["CANCER_TYPE_DETAILED"].lower() == emc.lower()
    }
    for study, selected in [(pdmr, set(cases)), ("pan_origimed_2020", orig_ids)]:
        for gene in (7248, 7249):
            k = study + "mut" + str(gene)
            muts = j(k)
            assert all(
                r["studyId"] == study and r["entrezGeneId"] == gene for r in muts
            )
            assert not {r["sampleId"] for r in muts} & selected
            out[k] = len(muts)

    def keyed(data):
        x = {r["sampleId"]: r["value"] for r in data}
        assert len(x) == len(data)
        return x

    for gene in ("7248", "7249"):
        assert j("geneid1" if gene == "7248" else "geneid")["hugoGeneSymbol"] == (
            "TSC1" if gene == "7248" else "TSC2"
        )
        for k in ("gistic", "log2CNA"):
            z = keyed(j("tsc" + gene + k))
            assert len(z) == 6272
            assert set(z) == {r[2] for r in s}
            out[gene + k] = sorted(z[c] for c in cases)
            if k == "gistic":
                out[gene + "_minus_one"] = sum(v == -1 for v in z.values())
    assert not any(
        r["molecularAlterationType"] == "COPY_NUMBER_ALTERATION"
        for r in j("sarcoma_msk_2022prof")
    )
    for study in [msk, "msk_impact_2017", "sarcoma_mskcc_2022", "pan_origimed_2020"]:
        for gene in ("7248", "7249"):
            tmp = keyed(j(study + "tsc" + gene))
            assert len(tmp) > 2000 and set(tmp.values()) <= {-2, 0, 2}
            if gene == "7249":
                out[study] = len(tmp)
    article = et.parse(str(folder / "MSKpaper"))
    assert any(
        "Tumors were identified as metastatic if the biopsy was taken from a metastatic site or if the patient had metastatic disease at the time of clinical sequencing"
        in t(p)
        for p in article.xpath("//p")
    )

    def attr(n):
        rows = j(n + "0") + j(n + "1")
        assert all(r["clinicalAttributeId"] == n and r["studyId"] == msk for r in rows)
        return keyed(rows)

    codes = attr("ONCOTREE_CODE")
    ids = sorted(k for k, v in codes.items() if v == "EMCHS")
    assert (
        len(ids) == 15
        and len(codes) == 54331
        and list(codes.values()).count("MYCHS") == 5
    )
    detail = attr("CANCER_TYPE_DETAILED")
    assert set(ids) == {k for k, v in detail.items() if v == emc}
    patient = {
        r["sampleId"]: r["patientId"] for r in j("ONCOTREE_CODE0") + j("ONCOTREE_CODE1")
    }
    for field in [
        "SAMPLE_TYPE",
        "METASTATIC_SITE",
        "DISEASE_STATUS",
        "FACETS_QC",
        "FACETS_PLOIDY",
        "FACETS_PURITY",
        "CANCER_TYPE_DETAILED",
    ]:
        for i in [0, 1]:
            assert all(
                patient[r["sampleId"]] == r["patientId"]
                for r in j(field + str(i))
                if r["sampleId"] in ids
            )
    tissues = attr("SAMPLE_TYPE")
    sites = attr("METASTATIC_SITE")
    status = attr("DISEASE_STATUS")
    qc = attr("FACETS_QC")
    ploidy = attr("FACETS_PLOIDY")
    purity = attr("FACETS_PURITY")
    assert [r[3] for r in book("MMC5.xlsx").active.values if r[2] == "EMCHS"] == [13]
    for gene in ("TSC1", "TSC2"):
        assert [r[1:5] for r in book("MMC2.xlsx").active.values if r[0] == gene] == [
            ("Y",) * 4
        ]
    panels = {r["SAMPLE_ID"]: r["gistic"] for r in fields(folder / "genepanel")}
    for p in {panels[k] for k in ids}:
        assert {"TSC1", "TSC2"} <= {g["hugoGeneSymbol"] for g in j(p)["genes"]}
    assert "reference_genome_id: hg19" in (folder / "segmeta").read_text()
    coord = j("tsc2coord")
    assert (
        coord["display_name"],
        coord["assembly_name"],
        coord["seq_region_name"],
    ) == ("TSC2", "GRCh37", "16")
    assert sources["ascna"]["sha256"] in (folder / "ascptr").read_text()
    asc = {}
    with (folder / "ascna").open() as f:
        r = csv.reader(f, delimiter="\t")
        idx = next(r)[1:]
        assert (
            len(idx) == len(set(idx)) == 53929
            and set(idx) < set(codes)
            and set(ids) <= set(idx)
        )
        for row in r:
            if row[0] in ("TSC1", "TSC2"):
                assert row[0] not in asc
                asc[row[0]] = dict(zip(idx, row[1:], strict=True))
    z = keyed(j(msk + "tsc7249"))
    assert set(z) == set(codes)
    marks = Counter()
    a = {}
    for row in book("MMC4.xlsx").active.values:
        k = row[0]
        if k == "SAMPLE_ID":
            continue
        assert k in z and k not in a
        a[k] = row
        pair = asc["TSC2"].get(k, "absent")
        if pair in ("0;0", "1;0", "NA;NA") or z[k] == -2:
            marks[(pair, str(row[12]), str(z[k]))] += 1
    assert set(a) == set(codes) and set(ids) == {k for k in a if a[k][2] == "EMCHS"}
    out["matrix_availability"] = dict(
        Counter(f"{k in asc['TSC2']}/{v[7]}" for k, v in a.items())
    )
    out["control"] = {"/".join(key): v for key, v in sorted(marks.items())}
    out["rows"] = []
    people = sorted({patient[k] for k in ids})
    for i, k in enumerate(ids):
        r = a[k]
        assert (r[3], r[4], r[12]) == (emc, status[k], qc[k] == "Pass")
        assert r[8] == "NA" or float(purity[k]) == r[8]
        seg = j("seg" + str(i))
        assert all(x["sampleId"] == k and x["patientId"] == patient[k] for x in seg)
        hits = [
            x
            for x in seg
            if x["chromosome"] == "16"
            and x["start"] <= coord["start"]
            and x["end"] >= coord["end"]
        ]
        assert len(hits) == 1
        hit = hits[0]
        out["rows"].append(
            [
                people.index(patient[k]) + 1,
                tissues[k],
                status[k],
                sites.get(k, "-"),
                panels[k],
                qc[k],
                r[8],
                r[9],
                ploidy.get(k, "-"),
                r[10],
                asc["TSC1"][k],
                asc["TSC2"][k],
                z[k],
                hit["start"],
                hit["end"],
                hit["segmentMean"],
            ]
        )
    out["rows"].sort()
    nac = fields(folder / "sarcoma_mskcc_2022_sample")
    assert len(nac) == 2138
    assert Counter(
        x["SAMPLE_TYPE"]
        for x in nac
        if x["CANCER_TYPE_DETAILED"].lower() == emc.lower()
    ) == {"Metastasis": 4, "Primary": 7}
    assert "METASTATIC_SITE" not in nac[0]
    assert all(
        "therapy" not in x["clinicalAttributeId"].lower() for x in j(msk + "attr")
    )

    sam = et.parse(str(folder / "PMC10150251"))
    assert any(
        "extraskeletal myxoid chondrosarcoma ( n = 1)" in t(p)
        and "no prior systemic therapy" in t(p)
        for p in sam.xpath("//body//p")
    )
    archive = zipfile.ZipFile(folder / "PMC10150251supp")
    doc = zipfile.ZipFile(
        io.BytesIO(
            archive.read(next(n for n in archive.namelist() if n.endswith(".docx")))
        )
    )
    contents = t(et.fromstring(doc.read("word/document.xml")))
    assert (
        "Non-GIST soft tissue sarcomas" in contents
        and "chondrosarcoma" not in contents.lower()
    )
    return out


def verify(z):
    assert len(z["7249gistic"]) == 9 and set(z["7249gistic"]) == {0}
    assert (min(z["7249log2CNA"]), max(z["7249log2CNA"])) == (-0.1824, 0.0651)
    assert z["7249_minus_one"] == 581 and z["7248_minus_one"] == 1005
    assert {k: v for k, v in z.items() if "mut" in k} == {
        "pan_origimed_2020mut7248": 202,
        "pan_origimed_2020mut7249": 382,
        "pancan_pdmr_2025mut7248": 249,
        "pancan_pdmr_2025mut7249": 581,
    }
    rows = z["rows"]
    assert len(rows) == 15 and len({r[0] for r in rows}) == 13
    for attr, val, n, p in [
        (1, "Metastasis", 6, 5),
        (2, "Metastasis", 9, 7),
        (3, "Lung", 4, 3),
    ]:
        matches = [r for r in rows if r[attr] == val]
        assert (len(matches), len({r[0] for r in matches})) == (n, p)
    assert all((r[3] == "-") == (r[1] == "Primary") for r in rows)
    assert sum(r[2] != r[1] for r in rows) == 3
    assert Counter(r[3] for r in rows) == {
        "Lung": 4,
        "Bone": 1,
        "Soft Tissue": 1,
        "-": 9,
    }
    assert sorted(
        [
            [k[3] for k in rows if k[0] == i]
            for i in {r[0] for r in rows}
            if sum(k[0] == i for k in rows) == 2
        ]
    ) == [["Lung", "-"], ["Lung", "Lung"]]
    assert Counter(r[4] for r in rows) == {
        "IMPACT341": 5,
        "IMPACT410": 4,
        "IMPACT468": 6,
    }
    assert all(r[12] == 0 for r in rows)
    assert Counter(r[11] for r in rows) == {
        "1;1": 5,
        "0;0": 3,
        "1;0": 1,
        "2;0": 1,
        "NA;NA": 2,
        "2;1": 3,
    }
    assert [r[6] for r in rows if r[11] == "0;0" and r[5] == "Pass"] == [0.24]
    assert [r[6] for r in rows if r[11] == "1;0" and r[5] == "Pass"] == [0.17]
    assert [r[-1] for r in rows if r[5] == "Pass" and r[11] in ("0;0", "1;0")] == [
        -0.0415,
        0.0088,
    ]
    assert all(r[1] == "Primary" for r in rows if r[11] in ("0;0", "1;0"))
    assert sum(r[5] == "Pass" for r in rows) == 12
    table = z["control"]
    for pair, expected in [
        ("0;0", (1283, 12, 820)),
        ("1;0", (5535, 47, 5040)),
        ("NA;NA", (3460, 7, 3016)),
    ]:
        a = [(k, n) for k, n in table.items() if k.startswith(pair + "/")]
        assert (
            sum(n for k, n in a),
            sum(n for k, n in a if k.endswith("/-2")),
            sum(n for k, n in a if "/True/" in k),
        ) == expected
    assert sum(n for k, n in table.items() if k.endswith("/-2")) == 68
    assert (
        sum(z["matrix_availability"].values()) == 54331
        and z["matrix_availability"]["True/True"] == 53929
    )
    print(
        "One disputed model. MSK 15 samples, 13 keys, four lung specimens from three keys. Pair and profile counts verified."
    )


if __name__ == "__main__":
    saved = json.loads((here / "counts.json").read_text())
    verify(saved)
    if len(sys.argv) > 1:
        assert saved == extract(Path(sys.argv[1]))
        print("Reproduced extracts from source files.")
