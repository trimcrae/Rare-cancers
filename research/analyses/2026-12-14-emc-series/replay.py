"""Check the nine analyses against saved inputs without network access."""

import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without -O")
sections = sorted(root.glob("*/check.py"))
assert [p.parent.name for p in sections] == [
    "check",
    "citations",
    "clinical",
    "follow",
    "han",
    "italy",
    "meis",
    "rounded",
    "shao",
]
for script in sections:
    print(f"Checking {script.parent.name}", flush=True)
    subprocess.run([sys.executable, "-B", script.name], cwd=script.parent, check=True)
print("Passed all nine offline checks.")
