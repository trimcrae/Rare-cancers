"""Run the offline checks from this directory in the research repository."""

import subprocess
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O. The checks require assertions.")

root = Path(__file__).resolve().parent
checks = sorted(root.glob("*/check.py"))
assert len(checks) == 14
for check in checks:
    print(f"Checking {check.parent.name}", flush=True)
    subprocess.run([sys.executable, "-B", check.name], cwd=check.parent, check=True)
print(f"Passed {len(checks)} offline checks.")
