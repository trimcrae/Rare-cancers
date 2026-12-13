"""Run aggregate checks without network access and optionally verify raw inputs."""

import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def execute(name, args=()):
    file = ROOT / name
    p = subprocess.run(
        [sys.executable, "-B", file.name, *args],
        cwd=file.parent,
        text=True,
        capture_output=True,
        check=False,
    )
    if p.returncode:
        sys.exit(f"{name}\n{p.stdout}\n{p.stderr}")
    if name == "italy/replay.py":
        assert json.loads(
            p.stdout.removeprefix("Primary-source checks passed.\n")
        ) == json.loads((file.parent / "results.json").read_text())
    if name == "baskets/audit.py":
        assert p.stdout == (file.parent / "counts.csv").read_text()
    print("PASS", name, "archive" if args else "offline", flush=True)


def main():
    if not __debug__:
        raise RuntimeError("Keep Python assertions on.")
    with (ROOT / "outcomes.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == len({r["id"] for r in rows}) == 31
    for r in rows:
        assert all(r.values()) and r["source"].startswith("https://")
        assert (ROOT / r["section"] / "README.md").is_file()
    print("PASS outcome index, 31 entries")
    for name in [
        "survey/check.py",
        "mixed/replay.py",
        "matched/replay.py",
        "unclear/replay.py",
        "extension/replay.py",
        "prior/check.py",
        "registry/review.py",
        "diagnosis/check.py",
        "margins/check.py",
        "japan/check.py",
        "italy/replay.py",
        "apatinib/check.py",
        "retrospective/replay.py",
    ]:
        execute(name)
    with (ROOT / "baskets/counts.csv").open() as f:
        assert len(list(csv.reader(f))) > 1
    if len(sys.argv) > 1:
        base = Path(sys.argv[1]).resolve()
        core = base / "core/raw"
        for name, args in [
            ("survey/check.py", ["--cache", core]),
            ("mixed/replay.py", [core]),
            ("matched/replay.py", ["--cache", base / "matched"]),
            ("unclear/replay.py", ["--figures", base / "unclear/scratch"]),
            ("extension/replay.py", ["--cache", base / "extension"]),
            ("prior/check.py", [base / "prior"]),
            ("registry/screen.py", [base / "registry"]),
            ("registry/evaluate.py", [base / "registry"]),
            ("diagnosis/check.py", ["--cache", core]),
            ("margins/check.py", [base / "margins"]),
            (
                "japan/check.py",
                ["--archive", base / "japan", "--pdf", base / "japan/jpdf2"],
            ),
            ("italy/replay.py", ["--cache", base / "italy"]),
            ("baskets/audit.py", [base / "baskets"]),
            (
                "apatinib/check.py",
                [
                    ROOT.parents[1]
                    / "literature/emc-census-2026-09-12/apatinib-2020-extraction.json"
                ],
            ),
            ("retrospective/replay.py", ["--pdf", base / "retrospective/scratch/pdf"]),
        ]:
            execute(name, args)


if __name__ == "__main__":
    main()
