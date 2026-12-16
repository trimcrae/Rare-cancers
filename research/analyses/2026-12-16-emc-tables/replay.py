"""Replay table-screen checks and targeted evidence packets, optionally with original archives."""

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
        "carbon",
        "classifier",
        "foot",
        "genes",
        "pool",
        "response",
        "rows",
        "samba",
        "screen",
        "stains",
    ]
    for part in sections:
        run(part, cache=(raw / part / "raw") if raw and part != "screen" else None)
    run("pool", "crosscheck.py")
    run(".", "catalogue.py")
    print(
        "Verified all 159 table screens and 116 checks",
        "with source archives" if raw else "offline",
    )
