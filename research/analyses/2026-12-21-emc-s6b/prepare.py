"""Optional source check. Extract all arrays and independently remeasure Figure S6."""

import argparse
import csv
import gzip
import hashlib
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import xlrd

from replay import BASE, GENES, PROBES, read

ENTREZ = dict(zip(("5829", "7298", "8971"), GENES))
SYNONYMS = {
    "Myxoid/round cell liposarcoma": "Myxoid liposarcoma",
    "MFH": "Malignant fibrous histiocytoma",
    "MPNST": "Malignant peripheral nerve sheath tumor",
    "Well-defferentiated liposarcoma": "Well-differentiated liposarcoma",
}


def soft(path, panel):
    """Read platform annotations and values directly from the family SOFT."""
    a = panel == "A"
    found, samples = {}, {}
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("!platform_table_begin"):
                col = (
                    next(handle)
                    .rstrip()
                    .split("\t")
                    .index("gene_assignment" if a else "ENTREZ_GENE_ID")
                )
                for line in handle:
                    if line.startswith("!platform_table_end"):
                        break
                    row = line.rstrip("\n").split("\t")
                    assignments = row[col].split(" /// ")
                    if a:
                        assignments = [
                            s.split(" // ")[4].strip()
                            for s in assignments
                            if len(s.split(" // ")) >= 5
                        ]
                    for code in set(assignments) & ENTREZ.keys():
                        assert set(assignments) == {code}
                        found[row[0]] = ENTREZ[code]
                assert found == {
                    probe: g
                    for g, probes in zip(GENES, PROBES[panel])
                    for probe in probes
                }
            elif line.startswith("^SAMPLE = "):
                gsm = line.strip().split(" = ")[1]
                assert gsm not in samples
                samples[gsm] = s = {"gsm": gsm}
            elif line.startswith("!Sample_title = "):
                s["title"] = line.strip().split(" = ")[1]
            elif not a and line.startswith("!Sample_characteristics_ch1 = Histology:"):
                s["histology"] = line.strip().split("Histology:")[1]
            elif not a and line.startswith("!Sample_source_name_ch1 = "):
                s["source"] = line.strip().split(" = ")[1]
            elif line.startswith("!sample_table_begin"):
                col = next(handle).strip().split("\t").index("VALUE")
                for line in handle:
                    if line.startswith("!sample_table_end"):
                        break
                    row = line.rstrip().split("\t")
                    if row[0] in found:
                        assert row[0] not in s
                        s[row[0]] = float(row[col])
                assert found.keys() <= s.keys()
    assert len(samples) == (42 if a else 105)
    return samples


def crosscheck(folder, samples):
    """Compare both GEO exports and the original paper's histology column by ID."""
    sheet = xlrd.open_workbook(str(folder / "Nakayama_data1.xls")).sheet_by_index(0)
    assert sheet.row_values(1)[:2] == ["No.", "Histology"]
    labels = dict(zip(sheet.col_values(0)[2:], sheet.col_values(1)[2:], strict=True))
    assert sheet.nrows == 107 and len(labels) == 105
    assert {s["title"].split("_")[-1] for s in samples.values()} == set(labels)
    for s in samples.values():
        s["study_id"] = s["title"].split("_")[-1]
        shown = s["study_histology"] = labels[s["study_id"]]
        assert SYNONYMS.get(shown, shown) == s["histology"]
        assert s.pop("source") == "Soft tissue tumors - " + s["histology"]
    probes = set(sum(PROBES["B"], ()))
    with gzip.open(folder / "GSE6481_series_matrix.txt.gz", "rt") as f:
        for row in csv.reader(f, delimiter="\t"):
            if not row:
                continue
            if row[0] == "ID_REF":
                ids = row[1:]
                assert len(ids) == len(set(ids)) == 105 and set(ids) == samples.keys()
            elif row[0] in probes:
                probes.remove(row[0])
                assert all(
                    samples[g][row[0]] == float(x)
                    for g, x in zip(ids, row[1:], strict=True)
                )
    assert not probes


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument(
        "--write",
        action="store_true",
        help="Regenerate array extracts after source verification",
    )
    args = p.parse_args()
    for source in read("sources.csv"):
        with (args.folder / source["file"]).open("rb") as f:
            assert hashlib.file_digest(f, "sha256").hexdigest() == source["sha256"], (
                source["file"]
            )
    for panel, source in zip("AB", ("geo24369", "geo6481")):
        values = soft(args.folder / source, panel)
        fields = ["gsm", "title"]
        if panel == "B":
            crosscheck(args.folder, values)
            fields += ["histology", "study_id", "study_histology"]
        name = f"arrays_{panel}.csv"
        if args.write:
            with (BASE / name).open("w", newline="") as f:
                writer = csv.DictWriter(
                    f, fields + list(sum(PROBES[panel], ())), lineterminator="\n"
                )
                writer.writeheader()
                writer.writerows(values.values())
        assert read(name) == [
            {k: str(v) for k, v in r.items()} for r in values.values()
        ]
    with TemporaryDirectory() as tmp:
        subprocess.run(
            [
                sys.executable,
                "-B",
                BASE / "digitize_s6.py",
                args.folder.resolve() / "S6.png",
            ],
            cwd=tmp,
            check=True,
        )
        for name in ("points.csv", "checks.csv"):
            old = read(name)
            new = read(Path(tmp) / name)
            for r, s in zip(old, new, strict=True):
                for k in r:
                    if r[k] != s[k]:
                        assert np.isclose(
                            float(r[k]), float(s[k]), atol=0.0002, rtol=0
                        ), (k, r[k], s[k])
    print(
        "Verified six source hashes, annotations, 147 arrays, 525 matrix entries, 105 histologies and 360 dot centers."
    )


if __name__ == "__main__":
    main()
