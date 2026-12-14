"""Run the saved-data checks from a checkout or extracted analysis folder."""

import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without -O")
sections = sorted(here.glob("*/check.py"))
assert sorted(x.parent.name for x in sections) == sorted(
    [
        "origin",
        "chest",
        "citing",
        "companions",
        "interferon",
        "drilon",
        "overlap",
        "saleh",
        "radiation",
        "qiu",
        "clock",
        "phrase",
        "separate",
    ]
)
for script in sections + [here / "radiation" / "challenge.py"]:
    print("Checking", script.relative_to(here), flush=True)
    subprocess.run([sys.executable, "-B", script.name], cwd=script.parent, check=True)
print("All 13 sections and the additional update check passed.")
