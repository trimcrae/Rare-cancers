"""Verify the extracts or verify against locally archived original sources."""

import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sections = [
    "michigan",
    "mtor",
    "differential",
    "firstline",
    "linecheck",
    "kit",
    "frontal",
    "panels",
    "asia",
    "us",
    "boards",
    "validation",
    "poster",
    "rapasearch",
]
if __name__ == "__main__":
    assert set(sections) == {p.parent.name for p in here.glob("*/check.py")}
    for section in sections:
        print("Checking", section, flush=True)
        args = [sys.executable, "-B", "check.py"]
        if len(sys.argv) > 1:
            args.append(str(Path(sys.argv[1]).resolve() / section / "raw"))
        subprocess.run(args, cwd=here / section, check=True)
    print("Verified", len(sections), "sections")
