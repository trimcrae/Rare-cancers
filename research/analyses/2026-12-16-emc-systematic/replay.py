"""Run offline checks, or pass an external root with section/raw subdirectories."""

import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
raw = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None


def run(section, script, archive=None):
    print(section, script, flush=True)
    args = [sys.executable, "-B", script]
    if archive:
        args.append(str(archive))
    subprocess.run(args, cwd=here / section, check=True)


if __name__ == "__main__":
    for name in ["historical.py", "inventory.py", "catalogue.py"]:
        run(".", name)
    sections = sorted(p.parent.name for p in here.glob("*/check.py"))
    assert set(sections) == {
        "additional",
        "antecedents",
        "biomarkers",
        "bodies",
        "boundaries",
        "downstream",
        "identifiers",
        "identity",
        "laboratory",
        "landmark",
        "metadata",
        "notices",
        "pairs",
        "postoperative",
        "registry",
        "safeguard",
        "screening",
        "search",
        "supplement",
        "surgery",
        "surgicalseries",
        "synthesis",
    }
    for section in sections:
        run(section, "check.py", raw / section / "raw" if raw else None)
    run(
        "surgicalseries",
        "crosscheck.py",
        raw / "surgicalseries/raw/xml" if raw else None,
    )
    run("biomarkers", "crosscheck.py", raw / "biomarkers/raw" if raw else None)
    run("biomarkers", "optimism.py")
    if raw:
        run("biomarkers", "bound_check.py", raw / "biomarkers/raw")
    print(
        "Verified",
        len(sections),
        "sections",
        "with source archives" if raw else "offline",
    )
