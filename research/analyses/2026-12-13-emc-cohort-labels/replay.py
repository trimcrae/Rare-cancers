"""Offline checks of saved aggregate tables. See each subdirectory for raw checks."""

import csv
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Assertions must be enabled")
    for script in [
        "labels/check.py",
        "labels/comparators.py",
        "scope/audit.py",
        "api/check.py",
        "contrast/check.py",
        "reuse/check.py",
        "compare/check.py",
        "priority/check.py",
        "bladder/check.py",
    ]:
        print(script, flush=True)
        args = (
            ["--manifest", str(HERE / "scope/manifest.json")]
            if script == "api/check.py"
            else []
        )
        subprocess.run(
            [sys.executable, "-B", str(HERE / script), *args], check=True, cwd=HERE
        )
    with (HERE / "contrast/studies.csv").open(encoding="utf-8", newline="") as f:
        data = list(csv.DictReader(f))
    for source in ["file", "api"]:
        eligible = [
            x
            for x in data
            if x["source"] == source
            and int(x["eligible"])
            and x["study"] != "msk_ch_2023"
        ]
        tally = (
            len(eligible),
            sum(int(x["eligible"]) for x in eligible),
            sum(int(x["different_branch"]) for x in eligible),
            sum(int(x["different_branch"]) > 0 for x in eligible),
        )
        assert (
            tally == {"file": (409, 231448, 134, 10), "api": (39, 80611, 0, 0)}[source]
        )
    m = next(x for x in data if x["study"] == "msk_ch_2023")
    assert [int(m[f]) for f in ["rows", "eligible", "different_branch"]] == [
        42714,
        38570,
        12998,
    ]
    print("Aggregate checks complete.")
