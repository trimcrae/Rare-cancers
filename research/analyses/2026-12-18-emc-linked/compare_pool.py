"""Verify the current cache against packet 38, retaining earlier stop reasons."""

import csv
import runpy
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
compare = runpy.run_path(
    str(here.parent / "2026-12-18-emc-source-recovery" / "compare_pool.py")
)["compare"]
if __name__ == "__main__":
    cache, output = map(Path, sys.argv[1:])
    rows = list(compare(here, cache))
    with output.open("x", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    print(
        len(rows),
        "open records.",
        sum(bool(r["new_objects"]) for r in rows),
        "with changed files or new links, including HTML. Review the files and prior gaps before assigning work.",
    )
