"""Run all aggregate consistency checks for the two related Datahub analyses."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Use enabled assertions")
    for script in [
        "../2026-12-13-emc-cohort-labels/replay.py",
        "descendants.py",
        "grouping.py",
        "editor/check.py",
        "aliases/scan.py",
        "portal/check.py",
        "meaning/check.py",
        "history/check.py",
    ]:
        f = (HERE / script).resolve()
        subprocess.run([sys.executable, "-B", str(f)], check=True, cwd=f.parent)
    print("All aggregate consistency checks passed.")
