"""Run the portable calculations. Optional primary-source and independent library tests."""

import csv
import json
import subprocess
import sys
from argparse import ArgumentParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(file, *args):
    print("Checking", file, flush=True)
    subprocess.run([sys.executable, "-B", str(ROOT / file), *args], check=True)


def main(a):
    for path in ROOT.rglob("*.json"):
        json.loads(path.read_text(encoding="utf8"))
    for path in ROOT.rglob("*.csv"):
        with path.open(encoding="utf-8-sig") as f:
            rows = list(csv.reader(f))
            assert len(rows) > 1 and all(len(row) == len(rows[0]) for row in rows), path
    files = [
        "east/recheck.py",
        "east/survival.py",
        "japan/check.py",
        "japan/caption.py",
        "natural/check.py",
        "rescue/check.py",
        "series/check.py",
        "landmark/check.py",
        "landmark/firstdrop/check.py",
        "precision/transforms.py",
    ]
    for f in files:
        run(f)
    run("precision/check.py", *(["--pdf", a.pdf] if a.pdf else []))
    if a.pdf:
        run("mixed/figure.py", a.pdf)
    if a.scipy:
        run("precision/scipy_check.py")
    print(
        "Analysis checks passed.",
        "Source PDF checked." if a.pdf else "Offline tables only.",
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    p = ArgumentParser(description=__doc__)
    p.add_argument("--pdf", type=Path, help="IMMUNOSARC I primary article PDF")
    p.add_argument("--scipy", action="store_true")
    main(p.parse_args())
