"""Replay the public library and comparator checks. No outcome modelling."""

import argparse
import csv
import gzip
import hashlib
import io
import json
import math
import re
import statistics
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
EMC = "Extraskeletal myxoid chondrosarcoma"
GENES = {
    "H1-10": "ENSG00000184897",
    "PXN": "ENSG00000089159",
    "TYMS": "ENSG00000176890",
}


def load(cache, fetch):
    cache.mkdir(exist_ok=True, parents=True)
    for name, spec in json.loads((HERE / "sources.json").read_text())["inputs"].items():
        path = cache / name
        if fetch and not path.exists():
            with urllib.request.urlopen(spec["url"], timeout=60) as r:
                data = r.read()
            if "member" in spec:
                assert hashlib.sha256(data).hexdigest() == spec["zip_sha256"]
                with zipfile.ZipFile(io.BytesIO(data)) as z:
                    data = z.read(spec["member"])
            path.write_bytes(data)
        assert hashlib.sha256(path.read_bytes()).hexdigest() == spec["sha256"], (
            f"Review changed release: {name}"
        )


def unique(path, key):
    with path.open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    out = {r[key]: r for r in rows}
    assert len(rows) == len(out) == 23
    return out


def brenca(c):
    runs = unique(c / "ena-read_run.tsv", "run_accession")
    samples = unique(c / "ena-samples-search.tsv", "sample_accession")
    bios = {
        b.get("accession"): b
        for b in ET.parse(c / "biosample-current-efetch.xml").iter("BioSample")
    }
    with (c / "delite-metadata.csv").open() as f:
        pairs = list(csv.DictReader(f, delimiter=";"))
    conditions = {d["Sample"]: d["Condition"] for d in pairs}
    assert len(pairs) == len(conditions) == 8 and Counter(conditions.values()) == {
        "EN": 4,
        "TN": 4,
    }
    with (HERE / "brenca.csv").open() as f:
        rows = list(csv.DictReader(f))
    for k in (
        "run",
        "sample_alias",
        "sra_sample",
        "biosample",
        "experiment",
        "library",
    ):
        assert len({row[k] for row in rows}) == len(rows) == 23
    xml = list(ET.parse(c / "sra-current-efetch.xml").iter("EXPERIMENT_PACKAGE"))
    sra = {p.find("RUN_SET/RUN").get("accession"): p for p in xml}
    assert len(xml) == 23 and set(sra) == set(runs) == {r["run"] for r in rows}
    assert set(bios) == set(samples) == {r["biosample"] for r in rows}
    for i, row in enumerate(sorted(rows, key=lambda x: int(x["sample_alias"]))):
        a, b, k = row["sample_alias"], row["biosample"], row["run"]
        e = runs[k]
        p = sra[k]
        s, x, r = p.find("SAMPLE"), p.find("EXPERIMENT"), p.find("RUN_SET/RUN")
        assert row["project"] == e["study_accession"] == "PRJNA692081"
        assert row["study"] == e["secondary_study_accession"] == "SRP301712"
        assert (
            a
            == s.get("alias")
            == e["sample_alias"]
            == samples[b]["sample_alias"]
            == bios[b].findtext('Ids/Id[@db_label="Sample name"]')
        )
        assert b == s.findtext("IDENTIFIERS/EXTERNAL_ID") == e["sample_accession"]
        assert (
            row["sra_sample"]
            == s.get("accession")
            == e["secondary_sample_accession"]
            == samples[b]["secondary_sample_accession"]
            == bios[b].findtext('Ids/Id[@db="SRA"]')
        )
        attrs = {
            t.get("attribute_name"): t.text
            for t in bios[b].findall("Attributes/Attribute")
        }
        assert attrs == dict(
            isolate="s_" + a,
            age="missing",
            sex="missing",
            tissue="EMC",
            biomaterial_provider="CRO Aviano",
        )
        assert (
            row["isolate"] == attrs["isolate"] == e["isolate"] == samples[b]["isolate"]
        )
        assert row["experiment"] == e["experiment_accession"] == x.get("accession")
        assert (
            row["library"]
            == e["library_name"]
            == x.get("alias")
            == x.findtext("DESIGN/LIBRARY_DESCRIPTOR/LIBRARY_NAME")
            == "LIB_" + a
        )
        files = sorted(
            t.get("filename")
            for t in r.findall('SRAFiles/SRAFile[@supertype="Original"]')
        )
        assert (
            files == [row["original_R1"], row["original_R2"]]
            and files[0] == r.get("alias") == e["run_alias"]
        )
        assert all(
            re.fullmatch(a + r"_[ACGT]{6}_L001_R" + str(j) + r"_001\.fastq\.gz", fn)
            for j, fn in enumerate(files, 1)
        )
        assert (
            row["submitter_label"]
            == r.find("IDENTIFIERS/SUBMITTER_ID").get("label")
            == str(i)
        )
        label = "S" + a if "S" + a in conditions else ""
        assert row["DElite_sample"] == label and row[
            "DElite_condition"
        ] == conditions.get(label, "")
        assert row["identity"] == ("engineered culture" if label else "unresolved")
        assert not any(row[f"native_{k}"] for k in ["case", "partner", "preservation"])
    assert {r["DElite_sample"] for r in rows if r["DElite_sample"]} == set(conditions)
    print("Brenca", Counter(r["identity"] for r in rows), "case assignments 0")
    print(
        "Within-group assignments given only 7/5 membership",
        math.factorial(7) * math.factorial(5),
    )


def leiden(c):
    h = json.loads((c / "hgnc4722.json").read_text())["response"]["docs"][0]
    assert (
        "H1FX" in h["prev_symbol"]
        and h["symbol"] == "H1-10"
        and h["ensembl_gene_id"] == GENES["H1-10"]
    )
    records = [
        json.loads((c / f"{nm}.json").read_text()) for nm in ["h1", "pxn", "tyms"]
    ]
    assert {i["display_name"]: i["id"] for i in records} == GENES
    with gzip.open(c / "GSE299759_series_matrix.txt.gz", "rt") as f:
        cols = [
            x[1:]
            for x in csv.reader(f, delimiter="\t")
            if x
            and x[0]
            in {
                "!Sample_title",
                "!Sample_geo_accession",
                "!Sample_characteristics_ch1",
                "!Sample_description",
            }
        ]
    meta = {x[0]: x for x in zip(*cols, strict=True)}
    assert len(meta) == len(cols[0]) == len(set(cols[1])) == 54
    with gzip.open(c / "GSE299759_raw_counts.tsv.gz", "rt") as f:
        rd = csv.reader(f, delimiter="\t")
        keys = next(rd)
        assert set(keys) == set(meta) and keys != cols[0] and len(keys) == 54
        hits = Counter()
        for n, row in enumerate(rd, 1):
            assert len(row) == 55
            if row[0] in GENES.values():
                assert all(int(v) >= 0 for v in row[1:])
                hits[row[0]] += 1
        assert n == 62703 and hits == Counter(GENES.values())
    with (HERE / "leiden.tsv").open() as f:
        table = list(csv.reader(f, delimiter="\t"))[1:]
    grades = Counter()
    for key, row in zip(keys, table, strict=True):
        assert tuple(row[:-1]) == meta[key]
        selected = row[2] == "disease: Con. Central CS" and row[3] in [
            "grade: 2",
            "grade: 3",
        ]
        assert row[-1] == str(int(selected)) and row[4] == "cell type: tumor"
        if selected:
            grades[row[3]] += 1
    assert grades == {"grade: 2": 29, "grade: 3": 18}
    print("Leiden", len(hits), "markers", len(table), "samples", grades)


def lund(root):
    base = root / "research/autonomy"
    m = base / "atlas-hofvander-validation-2026-09-06/metadata-manifest.json"
    t = base / "atlas-hofvander-source-2026-09-06/tpm_matrix.tsv.gz"
    meta = json.loads(m.read_text())["samples"]
    with gzip.open(t, "rt", encoding="utf-8-sig") as f:
        rd = csv.reader(f, delimiter="\t")
        ids = next(rd)[1:]
        assert len(ids) == len(meta) == len(set(ids)) == 704
        assert set(ids) == {s["sample_id"] for s in meta}
        genes = [r for r in rd if r[0] in GENES]
    assert len(genes) == 3 and {r[0] for r in genes} == set(GENES)
    for r in genes:
        assert len(r) == 705 and all(math.isfinite(float(v)) for v in r[1:])
    v = dict(
        zip(ids, map(float, next(r for r in genes if r[0] == "H1-10")[1:]), strict=True)
    )
    labels = {
        s[k]
        for s in meta
        for k in ("diagnosis", "revised_diagnosis", "deposited_diagnosis")
        if "chondr" in s[k].lower()
    }
    assert labels == {EMC, "Synovial chondromatosis"}, labels
    tum = [s for s in meta if s["diagnosis"] == EMC]
    mimic = [s for s in meta if s["diagnosis"] == "Myoepithelial tumor"]
    assert (len(tum), len(mimic)) == (13, 2)
    primary = [v[s["sample_id"]] for s in tum if s["eligible"]]
    others = [
        v[s["sample_id"]] for s in meta if s["diagnosis"] != EMC and s["primary_lesion"]
    ]
    assert (len(primary), len(others)) == (9, 635)
    medians = [statistics.median(x) for x in (primary, others)]
    assert medians == [82.05, 82.17], medians
    print(
        "Lund",
        len(tum),
        "EMC",
        len(mimic),
        "myoepithelial tumors. Prior H1-10 medians",
        medians,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O to enable assertions")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path)
    p.add_argument("--root", type=Path, default=HERE.parents[2])
    p.add_argument(
        "--fetch", action="store_true", help="Retrieve missing public inputs only"
    )
    a = p.parse_args()
    load(a.cache, a.fetch)
    brenca(a.cache)
    leiden(a.cache)
    lund(a.root)
