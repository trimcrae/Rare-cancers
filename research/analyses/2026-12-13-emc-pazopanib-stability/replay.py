"""Run the aggregate checks offline. Optionally compare them with the primary PDF."""

import csv
import json
import runpy
import subprocess
import sys
from argparse import ArgumentParser
from pathlib import Path

HERE = Path(__file__).resolve().parent


def cross_check(figure_output):
    # Independently transcribed risk rows and the CSV should agree exactly.
    fig = runpy.run_path(str(HERE / "figure/replay.py"))
    rows = fig["rows"]
    numbers = runpy.run_path(str(HERE / "reconstruct.py"))["inputs"]()
    for key, row in zip(("PR", "SD", "REF", "TS", "NTS"), numbers, strict=True):
        assert rows[key] == ([pair[0] for pair in row], [pair[1] for pair in row[1:]])

    # Conditional sensitivity only. Check the three panels through month 30.
    # At month 30 the rightmost term combines everyone still at risk.
    def exits(keys):
        cols = []
        for key in keys:
            risk, cens = rows[key]
            cols.append(fig["blocks"](risk[:4], cens[:3]))
        return [sum(z) for z in zip(*cols, strict=True)]

    a, b, c = exits(["PR", "SD", "REF"]), exits(["TS", "NTS"]), exits(["EWS", "TAF"])
    assert a == b == [5, 6, 1, 0, 3, 5, 2] and c == [6, 6, 1, 0, 3, 5, 2]
    assert all(exits([key])[2] == 1 for key in ("SD", "TS", "TAF"))
    with (HERE / "stable.csv").open() as f:
        stable = list(csv.DictReader(f))
    for i, k in enumerate(["SD with shrinkage", "SD without shrinkage"]):
        part = stable[5 * i : 5 * i + 5]
        expected = k + " risk " + str([int(r["at_risk"]) for r in part])
        expected += " events " + str([int(r["interval_pfs_events"]) for r in part[1:]])
        expected += " censored " + str([int(r["interval_censored"]) for r in part[1:]])
        assert expected in figure_output.splitlines()
    print(
        "Independent transcription, risk counts, censoring and events agree. A/B and C totals differ by one early event through month 30."
    )


def run(name, *args):
    output = subprocess.check_output(
        [sys.executable, "-B", str(HERE / name), *args], text=True
    )
    print(output, end="")
    return output


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    p = ArgumentParser(description=__doc__)
    p.add_argument("--pdf", type=Path)
    args = p.parse_args()
    paths = [str(args.pdf.resolve())] if args.pdf else []
    for name in HERE.rglob("*.json"):
        json.loads(name.read_text(encoding="utf-8"))
    run("reconstruct.py", *(["--pdf"] + paths if paths else []))
    figure_output = run("figure/replay.py", *paths)
    cross_check(figure_output)
    overall = run("overall/check.py", *paths)
    for label in ["A", "B"]:
        assert (
            f"{label} 22 12m 77.27%, crossing 54.55% to 48.48%, 24m 41.56%" in overall
        )
    assert "C 23 12m 73.91%, crossing 52.17% to 46.38%, 24m 39.75%" in overall
    run("protocol/design.py")
    run("falsify/bounds.py")
