"""Replay on the committed extracts, or check raw files in each section's cache."""

import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sections = [
    "control",
    "realrt",
    "bridge",
    "salvi",
    "italy",
    "lee",
    "us",
    "toxicity",
    "poland",
]
if __name__ == "__main__":
    assert set(sections) == {f.parent.name for f in here.glob("*/check.py")}
    for section in sections:
        cmd = [sys.executable, "-B", "check.py"]
        if len(sys.argv) > 1 and section != "toxicity":
            key = "realrt" if section == "bridge" else section
            cmd.append(str(Path(sys.argv[1]).resolve() / key / "raw"))
        print("Checking", section, flush=True)
        subprocess.run(cmd, check=True, cwd=here / section)
    print("Verified", len(sections), "sections")
