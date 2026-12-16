"""Replay paired screening checks and targeted evidence packets, optionally with original archives."""

import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
raw = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None


def run(where, script="check.py", cache=None):
    print(where, script, flush=True)
    args = [sys.executable, "-B", script]
    if cache:
        args.append(str(cache))
    subprocess.run(args, cwd=here / where, check=True)


if __name__ == "__main__":
    sections = sorted(p.parent.name for p in here.glob("*/check.py"))
    assert sections == [
        "additions",
        "bleed",
        "culture",
        "geddis",
        "lung",
        "margin",
        "nodes",
        "nodules",
        "partners",
        "phase",
        "screen",
        "smart",
        "spine",
        "trab",
    ]
    for part in sections:
        run(part, cache=(raw / part / "raw") if raw else None)
    run(".", "catalogue.py")
    print(
        "Verified all 401 paired screens and 320 checks",
        "with source archives" if raw else "offline",
    )
