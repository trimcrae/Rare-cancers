"""Recompute the nine evidence checks. Optionally validate archived original reports."""

import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sections = [
    "bridge",
    "keys",
    "regcases",
    "regparent",
    "regmarker",
    "minot",
    "precision",
    "paris",
    "exposure",
]
if __name__ == "__main__":
    assert set(sections) == {p.parent.name for p in here.glob("*/check.py")}
    for name in sections:
        args = [sys.executable, "-B", "check.py"]
        if len(sys.argv) > 1:
            folder = Path(sys.argv[1]).resolve() / name / "raw"
            args.append(str(folder / "cache" if name == "bridge" else folder))
        print("Checking", name, flush=True)
        subprocess.run(args, cwd=here / name, check=True)
    print("Verified", len(sections), "sections")
