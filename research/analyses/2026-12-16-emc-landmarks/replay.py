"""Verify the dated report packet offline or against the external source archive."""

import csv
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent


def read(name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def run():
    raw = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else None
    folders = sorted(p.parent.name for p in here.glob("*/check.py"))
    assert folders == [
        "additions",
        "anemia",
        "arrays",
        "french",
        "geisflow",
        "growth",
        "kit",
        "screen",
        "sunitinib",
        "survivalplot",
        "wounds",
    ]
    for k in folders:
        print(k, flush=True)
        subprocess.run(
            [
                sys.executable,
                "-B",
                "check.py",
                *([str(raw / k / "raw")] if raw else []),
            ],
            cwd=here / k,
            check=True,
        )
    subprocess.run([sys.executable, "-B", "catalogue.py"], cwd=here, check=True)
    seen = {r["id"] for r in read("evidence.csv")}
    assert all(
        r["id"] in seen and r["independent_question"].endswith("?")
        for r in read("priorities.csv")
    )
    print("Replayed all eleven sections. Independent human review remains open.")


if __name__ == "__main__":
    run()
