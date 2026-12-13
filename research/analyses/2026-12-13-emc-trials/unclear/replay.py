"""Check consequences of manual extractions in observations.csv and published plots."""

import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check_manifest():
    rows = list(csv.DictReader((HERE / "observations.csv").open()))
    sources = json.loads((HERE / "sources.json").read_text())["requests"]
    source_ids = {r["id"] for r in sources}
    assert len(rows) == len({r["pmid"] for r in rows}) == 12
    assert all(set(r["sources"].split()) <= source_ids for r in rows)
    recovered = {r["pmid"] for r in rows if r["response_link"] == "yes"}
    assert recovered == {"35110418", "38483309", "31971541", "27502708", "19451429"}
    return {r["id"]: r for r in sources}


def constraints():
    # Kelly, Tables 1 and 2, and named PR diagnoses in Results.
    assert 5 + 3 + 2 + 3 + 7 == 20
    assert 0 + 7 + 7 + 6 == 20
    assert sum([2, 2, 1, 1, 1]) == 7
    # George, Tables 1-3. Reconcile Group B histologies and prolonged SD.
    assert sum([5, 4, 3, 3, 2, 1, 1, 1, 1]) == 21
    assert len({"giant cell", "ASPS", "liposarcoma", "synovial"}) == 4
    # Dickson, 2 responders named. Compare paper and registry percentages.
    assert 12 + 10 + 11 + 10 + 29 == 72
    assert 7 + 6 + 3 + 2 + 2 + 8 == 28
    assert round(200 / 29) == 7 and round(200 / 29, 1) != 7.4
    # Gennatas. Do not assume the unidentified partial response is EMC.
    uk_pr = sum([2, 2, 13, 5, 1, 1, 4, 5])
    uk_hist = sum([75, 19, 13, 10, 8, 6, 5, 5, 5, 4, 3, 3, 2, 2, 1, 1])
    assert (uk_pr, uk_hist, 2 + 34 + 79 + 58) == (33, 162, 173)
    print(
        "Five prospective trial groups with a response constraint or direct observation."
    )
    print("UK subtotal checks: PR 33/34, histologies 162/172, outcome counts 173/172.")


def check_plots(sources, cache):
    from PIL import Image

    def open_image(key):
        content = (cache / key).read_bytes()
        assert hashlib.sha256(content).hexdigest() == sources[key]["sha256"]
        return Image.open(io.BytesIO(content)).convert("RGB")

    # Li Figure 3. Top-left pixel origin. Compare the candidate bar against
    # every swatch in the legend. SD and EMC labels require visual checking.
    fig = open_image("11443219-ccr-23-3983_f3.jpg")
    assert fig.size == (731, 1456)

    def nearest(bar, swatches):
        distances = [math.dist(fig.getpixel(bar), fig.getpixel(s)) for s in swatches]
        return distances.index(min(distances))

    swatches_a = [(x, y) for x in [245, 543] for y in [256, 273, 289, 306, 322]]
    swatches_b = [(x, y) for x in [93, 421] for y in [805, 822, 839, 856, 872]]
    assert nearest((150, 60), swatches_a) == nearest((490, 711), swatches_b) == 3
    # From 0 to 34 months, measured at x=92 and 697.
    endpoint = max(
        x
        for x in range(100, 350)
        if math.dist(fig.getpixel((x, 60)), fig.getpixel((150, 60))) < 45
    )
    months = 34 * (endpoint - 92) / (697 - 92)
    assert 12 < months < 13
    # Gounder Figure 3. Each zero and scale from the corresponding x-axis.
    fig = open_image("9187109img128")
    assert fig.size == (914, 1800)

    def bar_width(x, y):
        stop = x
        while sum(fig.getpixel((stop, y))) < 250:
            stop += 1
        return stop - x

    # The figure places black percent bars and gold time bars on one scale.
    mono = bar_width(305, 436) * 20 / 92
    combo = bar_width(319, 1641) * 20 / 92
    assert 4 < mono < 6 and 24 < combo < 27
    assert abs(combo - (-1)) > 20
    print(
        f"Visual check: Li ~{months:.1f} months, Gounder Fig 3 ~{mono:+.0f}% / {combo:+.0f}%."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--figures", type=Path, help="folder with two hash-matched images"
    )
    args = parser.parse_args()
    receipts = check_manifest()
    constraints()
    if args.figures:
        check_plots(receipts, args.figures)
