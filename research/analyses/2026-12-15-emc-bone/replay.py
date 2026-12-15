"""Run all offline sections. Optionally add the root of a local verification cache."""

import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
sections = [
    "rad",
    "mixedbone",
    "sabr",
    "tetta",
    "vienna",
    "spinecases",
    "link",
    "codes",
    "bonearticle",
    "boneclin",
    "tokaigroup",
    "tokaijp",
]
assert set(sections) == {p.parent.name for p in root.glob("*/check.py")}
for key in sections:
    args = [sys.executable, "-B", "check.py"]
    if len(sys.argv) > 1:
        args.append(str(Path(sys.argv[1]).resolve() / key / "raw"))
    print("Checking", key, flush=True)
    subprocess.run(args, cwd=root / key, check=True)
print("Verified", len(sections), "sections")
