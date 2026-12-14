"""Run this checkpoint from a clean archive. Supply a local cache root to compare source bytes."""

import csv
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
caches = {
    "jp": "jp",
    "toronto": "toronto",
    "mri": "mri/raw",
    "citeaiba": "citeaiba",
    "nagoya": "nagoya/raw",
    "controls": "controls/raw",
    "timeline": "timeline/raw",
    "consistency": "timeline/raw",
    "bounds": None,
    "reuse": "reuse/raw",
}
assert sorted(caches) == sorted(p.parent.name for p in root.glob("*/check.py"))
for section, cache in caches.items():
    print("Checking", section, flush=True)
    args = [sys.executable, "-B", "check.py"]
    if cache and len(sys.argv) > 1:
        args.append(str(Path(sys.argv[1]).resolve() / cache))
    subprocess.run(args, cwd=root / section, check=True)
# Two independently prepared extracts of Tables 1-3 must agree by drug and histology.
with (root / "nagoya/ccat.csv").open() as a, (root / "controls/counts.csv").open() as b:
    drugs = ["trabectedin", "eribulin", "pazopanib"]
    detailed = list(csv.reader(a))[1:]
    summary = list(csv.reader(b))[1:]
    assert len(detailed) == len(summary) == 57
    for left, right in zip(detailed, summary, strict=True):
        assert left == [drugs[int(right[0]) - 1], *right[1:8]]
print("Verified", len(caches), "sections.")
