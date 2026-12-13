"""Retrieve or verify the 466 source tables outside the repository, then rerun both screens."""

import argparse
import csv
import hashlib
import re
import subprocess
import sys
import time
from pathlib import Path
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
PIN = "d5f07cdbc33a25089222f91c6ec07a972da783a4"


def verify(path, r):
    if (
        path.stat().st_size != int(r["size"])
        or hashlib.sha256(path.read_bytes()).hexdigest() != r["sha256"]
    ):
        raise ValueError("Hash or size mismatch for " + r["study"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("directories", type=Path, nargs="+")
    parser.add_argument(
        "--fetch",
        action="store_true",
        help="Save missing files under the first cache directory",
    )
    a = parser.parse_args()
    first = a.directories[0].resolve()
    if a.fetch:
        if any((p / ".git").exists() for p in [first, *first.parents]):
            raise ValueError("Pick a temporary directory outside a repository")
        first.mkdir(parents=True, exist_ok=True)
    with (HERE / "studies.csv").open(newline="", encoding="utf-8") as f:
        data = list(csv.DictReader(f))
    for row in data:
        key = row["study"]
        if not re.fullmatch(r"[\w.-]+", key) or key in {".", ".."}:
            raise ValueError(key)
        file = key + "_clinical_sample"
        candidates = [
            path
            for d in a.directories
            for path in [d / file, d / key / "data_clinical_sample.txt"]
        ]
        found = next((x for x in candidates if x.is_file()), None)
        if found:
            verify(found, row)
            continue
        if not a.fetch:
            raise FileNotFoundError(file)
        url = f"https://media.githubusercontent.com/media/cBioPortal/datahub/{PIN}/public/{key}/data_clinical_sample.txt"
        if row["source"] != url:
            raise ValueError(key)
        with urlopen(url, timeout=60) as reply:
            b = reply.read(int(row["size"]) + 1)
        if hashlib.sha256(b).hexdigest() != row["sha256"]:
            raise ValueError(key)
        with (first / file).open("xb") as out:
            out.write(b)
        time.sleep(0.25)
    print("Verified", len(data), "files")
    for script, flags in [
        (HERE / "audit.py", []),
        (HERE.parent / "contrast/check.py", ["--raw"]),
    ]:
        subprocess.run(
            [sys.executable, "-B", script, *flags, *a.directories], check=True
        )


if __name__ == "__main__":
    main()
