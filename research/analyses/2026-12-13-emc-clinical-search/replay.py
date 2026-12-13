"""Verify the clinical evidence additions without network access."""

import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for folder in ("search", "citations", "appendix", "titles"):
        subprocess.run(
            [sys.executable, "-B", "check.py"],
            cwd=Path(__file__).resolve().parent / folder,
            check=True,
        )
