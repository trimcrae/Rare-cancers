"""Recompute the core outputs with hash-checked public inputs, without changing the checkout."""

import argparse
import csv
import hashlib
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

ROOT = Path(__file__).resolve().parent


def run(work, script, *args, output=None):
    subprocess.run(
        [sys.executable, "-B", ROOT / script, *args],
        cwd=work,
        check=True,
        stdout=output,
    )


def compare(expected, computed):
    pd.testing.assert_frame_equal(
        pd.read_csv(expected),
        pd.read_csv(computed),
        check_exact=False,
        rtol=1e-10,
        atol=1e-10,
        obj=expected.name,
    )


def replay(work, opts):
    shutil.copytree(ROOT / "inputs", work / "inputs")
    for name, url, digest in csv.reader(
        (ROOT / "sources.tsv").read_text().splitlines(), delimiter="\t"
    ):
        if name == "paz.pdf" and not opts.pdf:
            continue
        path = work / name
        src = (
            opts.pdf
            if name == "paz.pdf"
            else (opts.cache / name if opts.cache else None)
        )
        if src:
            shutil.copyfile(src, path)
        else:
            with (
                urllib.request.urlopen(url, timeout=180) as data,
                path.open("wb") as out,
            ):
                shutil.copyfileobj(data, out)
        with path.open("rb") as f:
            if hashlib.file_digest(f, "sha256").hexdigest() != digest:
                raise ValueError("Input changed or incomplete: " + url)
    run(work, "cell/correlate.py", "--cache", work)
    if opts.pdf:
        subprocess.run(
            ["pdftotext", "-layout", "paz.pdf", "paz.txt"], cwd=work, check=True
        )
        run(work, "verify_tables.py")
    fig = work / "figure"
    fig.mkdir()
    for f in ["values.csv", "labels.csv", "analyze.py"]:
        shutil.copyfile(ROOT / "figure" / f, fig / f)
    signs = pd.read_csv(work / "inputs/figure_signs.csv").set_index("gene")
    fold = pd.read_csv(fig / "values.csv").set_index("gene").fold_change
    assert fold.index.is_unique and signs.index.equals(fold.index)
    assert (fold > 0).all() and (signs.direction == 1).all()
    run(work, fig / "analyze.py")
    for expected in (ROOT / "figure").glob("*.csv"):
        compare(expected, fig / expected.name)
    for args in [[], ["--vascular"], ["--prpd"], ["--figure"]]:
        run(work, "checks.py", *args)
    for script in ["paired.py", "controls.py"]:
        run(work, script)
    for raw, alias in [("meta.txt", "M.meta.plus.txt"), ("m.txt.gz", "M.mx.txt.gz")]:
        shutil.copyfile(work / raw, work / alias)
    with (work / "four_EMC_examples.csv").open("w") as output:
        run(work, "ten_gene_check.py", output=output)
    expected = sorted((ROOT / "results").glob("*.csv"))
    assert {p.name for p in work.glob("*.csv")} == {p.name for p in expected}
    for path in expected:
        compare(path, work / path.name)
    print(f"Reproduced all {len(expected)} core tables and the Figure 2C calculations.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cache",
        type=Path,
        help="Read all five named non-PDF files in sources.tsv here instead of downloading.",
    )
    parser.add_argument(
        "--pdf",
        type=Path,
        help="Additionally verify the published gene lists using a local supplement PDF and pdftotext.",
    )
    with TemporaryDirectory() as directory:
        replay(Path(directory), parser.parse_args())
