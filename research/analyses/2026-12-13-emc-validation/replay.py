"""Replay the validation modules. Add initial and follow-up cache directories for raw checks."""

import csv
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(name, *args):
    file = HERE / name
    subprocess.run(
        [sys.executable, "-B", file.name, *args], cwd=file.parent, check=True
    )


def main():
    if not __debug__ or len(sys.argv) not in {1, 3}:
        raise ValueError("Use python replay.py [earlier-cache new-cache]")
    for module in [
        "reread",
        "adjudication",
        "eribulin",
        "letters",
        "novelty",
        "supplements",
        "updates",
    ]:
        run(module + "/check.py")
    run("attachments/scan.py")
    with (HERE / "outcomes.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert len({x["id"] for x in rows}) == len(rows) == 34
    assert {x["id"] for x in rows if x["paired"] == "core"} == {
        "JP",
        "CAB",
        "IM1",
        "SOR",
        "LI",
    }
    assert all(
        x["source"].startswith("https://") and (HERE / x["check"]).is_file()
        for x in rows
    )
    if len(sys.argv) == 3:
        old, new = (Path(p).resolve() for p in sys.argv[1:])
        run("reread/check.py", old)
        run("adjudication/check.py", old / "core/raw", new / "raw")
        run("eribulin/check.py", new / "eribulin")
        run(
            "letters/check.py",
            "--pdf",
            new / "letters/xiepdf",
            "--transcription",
            new / "letters/transcription",
        )
        run("novelty/check.py", new / "novelty/raw")
        run("supplements/check.py", new / "supplements/raw")
        run("updates/check.py", new / "updates/cache")
        run("attachments/aliases.py", old / "core/raw")
        run("attachments/scan.py", new / "raw", new / "ocr")
    print("PASS validation and 34 evidence entries")


if __name__ == "__main__":
    main()
