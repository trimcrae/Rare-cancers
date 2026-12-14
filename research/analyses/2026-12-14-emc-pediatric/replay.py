"""Replay the committed extractions and arithmetic. Network checks are opt-in in each section."""

import subprocess
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("The scientific checks require assertions.")
root = Path(__file__).resolve().parent
sections = ("aliases", "report", "ibra", "late", "child", "pog", "cog", "immune")
for section in sections:
    print("Checking", section, flush=True)
    subprocess.run([sys.executable, "-B", "check.py"], cwd=root / section, check=True)
print(f"Passed {len(sections)} offline sections.")
