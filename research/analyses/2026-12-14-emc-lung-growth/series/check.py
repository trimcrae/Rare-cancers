"""Case coverage and calendar bounds. Optional verification of source image and XML."""

import argparse
import csv
import hashlib
import json
import re
import subprocess
import urllib.request
from calendar import monthrange
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sources = json.loads((HERE / "sources.json").read_text())
with (HERE / "cases.csv").open(encoding="utf-8") as f:
    cases = list(csv.DictReader(f))
assert len(cases) == len({r["case"] for r in cases}) == 9
assert len({r["source"] for r in cases}) == 8
assert all(sources[r["source"]]["status"] == 200 for r in cases)
assert not any(
    r["paired_treatment_rate"] == "yes" and r["paired_untreated_rate"] == "yes"
    for r in cases
)


def interval(a, b):
    """Inclusive range of elapsed days given only year and month."""
    return (date(*b, 1) - date(*a, monthrange(*a)[1])).days, (
        date(*b, monthrange(*b)[1]) - date(*a, 1)
    ).days


def evidence(key, local):
    entry = sources[key]
    if local:
        raw = (local / key).read_bytes()
    else:
        with urllib.request.urlopen(entry["url"], timeout=25) as f:
            raw = f.read()
    assert hashlib.sha256(raw).hexdigest() == entry["sha256"], key
    return raw


def verify(local):
    # This OCR read is only a text cross-check. Inspect the label placement visually.
    xml = evidence("PMC9489176", local).decode()
    assert "po-6-e2200039-g002.jpg" in xml
    text = re.sub(r"<[^>]+>", "", xml)
    assert "pulmonary nodules measuring up to 7 mm" in text
    assert "4 months after initiation of tamoxifen" in text
    img = evidence("wilFig", local)
    top = subprocess.check_output(
        ["convert", "jpg:-", "-crop", "3824x1050+0+20", "+repage", "png:-"], input=img
    )
    output = (
        subprocess.check_output(
            ["tesseract", "stdin", "stdout", "--psm", "11"], input=top
        )
        .decode()
        .casefold()
    )
    for needle in [
        "october 2016",
        "november 2016",
        "tamoxifen",
        "pelvic radiation",
        "january 2017",
        "recession of",
        "lung nodules",
        "november 2017",
        "may 2021",
    ]:
        assert needle in output, needle
    print("Article and figure digests, caption and timeline text verified.")


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Assertions required")
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--local", type=Path, help="Directory of source files named by source key"
    )
    group.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    if args.local or args.fetch:
        verify(args.local)
    bounds = interval((2016, 11), (2017, 1))
    assert bounds == (32, 91)
    print(
        "9 case extractions in 8 reports. Nominal days from treatment month to regression month",
        bounds,
    )
    # Counterexample for maxima. Both pairs reproduce the printed upper limits.
    initial = [6, 4]
    for latter in ([9, 4, 2], [6, 4, 9]):
        assert max(latter) - max(initial) == 3 and len(latter) > len(initial)
    print("An increased maximum alone need not mean the original largest nodule grew.")
