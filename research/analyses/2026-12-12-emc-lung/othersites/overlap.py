"""Exploratory sign overlap. Only aggregate differential-expression tables."""
import csv
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import sys
from urllib.request import urlopen

import openpyxl

base = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "inputs"
data = urlopen("https://pmc-oa-opendata.s3.amazonaws.com/PMC6766969.1/PATH-249-90-s005.xlsx", timeout=60).read()
if sha256(data).hexdigest() != "e14f783d32f5ba70c2128c4a6658134649504bead22c26955d903879a5c0dc17":
    raise ValueError("Check the source version")
sheet = openpyxl.load_workbook(BytesIO(data), read_only=True)["S1 b"]
rows = list(sheet.iter_rows(min_row=5, max_row=104, values_only=True))
t = {r[i]: r[i+2] for r in rows for i in (0, 7)}
if len(t) != 200 or not all(r[2] > 0 > r[9] for r in rows):
    raise ValueError("Check partner directions")
for file in ("signs.csv", "angiogenesis_signs.csv", "prpd_signs.csv"):
    with (base / file).open() as f:
        panel = {r["gene"]: int(r["direction"]) for r in csv.DictReader(f)}
    shared = sorted(set(panel) & set(t))
    print(file, "shared", len(shared), "same sign", sum(panel[g] * t[g] > 0 for g in shared))
    print("gene,trial_sign,log2FC_TAF15_vs_EWSR1")
    for gene in shared:
        print(f"{gene},{panel[gene]},{t[gene]:.5f}")
