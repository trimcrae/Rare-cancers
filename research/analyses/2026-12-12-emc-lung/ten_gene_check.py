"""Reproduce a descriptive MET500 RNA site comparison, using Python 3 only."""

import csv
import gzip
import hashlib
import shutil
import sys
import urllib.request
from pathlib import Path

FILES = {
    "M.meta.plus.txt": "0769b9e1deb3c82e7e099d720b86432a304ea0821789e8ceefbd28017c81d01e",
    "M.mx.txt.gz": "e34c2172dc8bc2952a9d98d543eab7a261368b8aca100855e3c74148dc4fe8a7",
}
BASE = "https://ucscpublic.xenahubs.net/download/MET500/geneExpression/"
SAMPLES = {
    "MO_1088-capt-SI_5831-C19FGACXX": "lung",
    "MO_1381-capt-SI_8697-C46V9ANXX": "lung",
    "MO_1180-capt-SI_6702-H0UUFADXX": "soft_tissue",
    "MO_1222-capt-SI_7124-C25YLACXX": "soft_tissue",
}
GENES = {
    "ENSG00000185303": "SFTPA2",
    "ENSG00000122852": "SFTPA1",
    "ENSG00000168484": "SFTPC",
    "ENSG00000168878": "SFTPB",
    "ENSG00000157765": "SLC34A2",
    "ENSG00000204305": "AGER",
    "ENSG00000149021": "SCGB1A1",
    "ENSG00000112715": "VEGFA",
    "ENSG00000150630": "VEGFC",
    "ENSG00000074181": "NOTCH3",
}


def source(name):
    path = Path(name)
    if not path.exists():
        with (
            urllib.request.urlopen(BASE + name, timeout=120) as src,
            path.open("wb") as dest,
        ):
            shutil.copyfileobj(src, dest)
    checksum = hashlib.sha256()
    with path.open("rb") as src:
        for block in iter(lambda: src.read(2**20), b""):
            checksum.update(block)
    if checksum.hexdigest() != FILES[name]:
        raise ValueError(
            f"Content changed or incomplete for {path}. Recheck the source before proceeding."
        )
    return path


with source("M.meta.plus.txt").open() as src:
    members = [
        r for r in csv.DictReader(src, delimiter="\t") if r["Sample_id"] in SAMPLES
    ]
if len(members) != 4 or len({m["sample_source"] for m in members}) != 4:
    raise ValueError("Expected four distinct donors.")
for m in members:
    if (
        m["biopsy_tissue"] != SAMPLES[m["Sample_id"]]
        or m["cohort"] != "SARC"
        or m["sample_type"] != "tumor"
        or not m["Sample_id"].startswith(m["sample_source"] + "-capt-")
    ):
        raise ValueError("Check specimen identity and collection site.")
rows = {}
with gzip.open(source("M.mx.txt.gz"), "rt") as src:
    header = next(src).rstrip("\n").split("\t")
    if not all(header.count(s) == 1 for s in SAMPLES):
        raise ValueError("Sample labels missing or duplicated.")
    columns = [header.index(s) for s in SAMPLES]
    for line in src:
        gene = line.split("\t", 1)[0].split(".")[0]
        if gene not in GENES:
            continue
        if gene in rows:
            raise ValueError("Duplicate gene.")
        fields = line.rstrip("\n").split("\t")
        rows[gene] = [fields[i] for i in columns]
out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(
    ["gene", "ensembl_id"]
    + [s.split("-")[0] + "_" + site for s, site in SAMPLES.items()]
    + ["both_lung_above_both_soft_tissue"]
)
for gid, symbol in GENES.items():
    values = list(map(float, rows[gid]))
    out.writerow([symbol, gid] + rows[gid] + [min(values[:2]) > max(values[2:])])
