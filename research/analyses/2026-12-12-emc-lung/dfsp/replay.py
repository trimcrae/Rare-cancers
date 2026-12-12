"""Audit the GSE150787 deposit and reproduce baseline-only Figure 2C rank scores."""
import argparse
import csv
import gzip
import hashlib
import io
from pathlib import Path
from statistics import mean
from urllib.request import urlopen

import openpyxl

HERE = Path(__file__).resolve().parent
ROOT = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE150nnn/GSE150787/"
MATRIX = "matrix/GSE150787_series_matrix.txt.gz"
BOOK = "suppl/GSE150787_data_sheets.xlsx"
DIGEST = {MATRIX: "279a880776eb610f7d45cac31bac7ce205429ae7f9e0b88836a5821fb1704365",
          BOOK: "5f55b15f27d439b1c9d9308e40cb546630dddd77e984237b6fea026a93f7c2b7"}


def get(name, cache):
    if cache:
        data = (cache / Path(name).name).read_bytes()
    else:
        with urlopen(ROOT + name, timeout=60) as r:
            data = r.read()
    if hashlib.sha256(data).hexdigest() != DIGEST[name]:
        raise ValueError(f"Changed source {name}")
    return data


def audit(inputs, cache):
    with (inputs / "figure_signs.csv").open(encoding="utf-8") as f:
        signs = list(csv.DictReader(f))
    genes = [s["gene"] for s in signs]
    assert len(genes) == 10 and set(genes) == set("FLT1 KDR FLT4 VEGFA VEGFC NOTCH1 NOTCH3 NOTCH4 DLL1 DLL4".split())
    assert all(int(s["direction"]) == 1 for s in signs)
    rows = list(csv.reader(gzip.decompress(get(MATRIX, cache)).decode().splitlines(), delimiter="\t"))
    def fields(name):
        return [r[1:] for r in rows if r and r[0] == name]
    titles, = fields("!Sample_title")
    accessions, = fields("!Sample_geo_accession")
    patients = [int(s.split(":")[0]) for s in titles]
    assert len(titles) == len(set(patients)) == len(accessions) == len(set(accessions)) == 20
    assert [s.split(": ")[1] for s in titles] == [f"Patient {i+1}" for i in range(20)]
    assert fields("!Sample_data_row_count") == [["0"] * 20]
    assert all("PPIA" in s for s in fields("!Sample_data_processing")[0])
    assert all(len(set(t)) == 1 for t in fields("!Sample_characteristics_ch1"))
    book = openpyxl.load_workbook(io.BytesIO(get(BOOK, cache)), read_only=True, data_only=True)
    assert book.sheetnames == ["Matrix non-normalized", "Matrix normalized"]
    raw = list(book.worksheets[0].values)
    norm = list(book.worksheets[1].values)
    assert norm[1][0] == "Baseline samples" and "PPIA" in norm[0][0]
    assert list(norm[2][3:23]) == list(raw[0][1:]) == patients
    assert all(v is None for row in norm for v in row[23:])
    data = [r for r in norm[3:] if r[2] is not None]
    names = [r[2].strip() for r in data]
    assert len(names) == 296 and len(set(names)) == 295 and names.count("ABL1") == 2
    assert all(names.count(g) == 1 for g in genes)
    values = {r[2].strip(): r[3:23] for r in data if r[2].strip() in genes}
    assert all(isinstance(v, (int, float)) and v >= 0 for g in genes for v in values[g])
    # Average rank divided by the number of participants, including half-tied pairs.
    def percentile(a, v):
        return (sum(x < v for x in a) + (sum(x == v for x in a) + 1) / 2) / len(a)
    scores = [mean(percentile(values[g], values[g][j]) for g in genes) for j in range(len(patients))]
    print(f"{len(genes)} genes, {len(scores)} baseline samples, {sum(map(len, values.values()))} measurements")
    print("No linked response or paired treatment contrasts in this deposit.")
    return "geo_accession,baseline_rank_mean\n" + "".join(
        f"{acc},{score:.6f}\n" for acc, score in zip(accessions, scores))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--inputs", type=Path, default=HERE.parent / "inputs")
    p.add_argument("--cache", type=Path, help="Optional directory containing the two original GEO downloads")
    p.add_argument("--write", type=Path, help="Optional output CSV instead of verifying the recorded table")
    args = p.parse_args()
    result = audit(args.inputs, args.cache)
    if args.write:
        args.write.write_text(result, encoding="utf-8")
    elif result != (HERE / "baseline.csv").read_text(encoding="utf-8"):
        raise ValueError("Recalculation differs from baseline.csv")
    else:
        print("Baseline scores verified.")
