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
        "abstracts",
        "additions",
        "alias",
        "brachy",
        "combination",
        "diffusion",
        "exposure",
        "genomics",
        "hand",
        "identity",
        "links",
        "lung",
        "margins",
        "prognosis",
        "reconstruction",
        "rescue",
        "rows",
        "screen",
        "trial",
        "ultrasound",
    ]
    for part in sections:
        run(part, cache=(raw / part / "raw") if raw and part != "screen" else None)
        if part in ("exposure", "prognosis"):
            run(part, "crosscheck.py", cache=(raw / part / "raw") if raw else None)
    run(".", "catalogue.py")
    print(
        "Verified all 150 table screens and 274 checks",
        "with source archives" if raw else "offline",
    )
