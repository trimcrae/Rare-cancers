"""Run all self-contained arithmetic checks. For original-file checks, see each module."""

import json
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
CHECKS = [
    "treatment/audit.py",
    "screen/check.py",
    "coherence/check.py",
    "forward/sweep.py",
    "drilon/audit.py",
    "r1507/check.py",
    "citations/check.py",
    "overlap/replay.py",
    "prognosis/audit.py",
    "lung/audit.py",
]


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    for script in CHECKS:
        path = BASE / script
        result = subprocess.run(
            [sys.executable, path.name],
            cwd=path.parent,
            text=True,
            capture_output=True,
            check=False,
        )
        if result.returncode:
            sys.exit(f"{script}\n{result.stdout}\n{result.stderr}")
        if script == "lung/audit.py":
            assert json.loads(result.stdout) == json.loads(
                (path.parent / "audit.json").read_text()
            )
        print("OK", script)
    print(
        "Offline checks passed. Figures and original downloads require the separate checks in each README."
    )


if __name__ == "__main__":
    main()
