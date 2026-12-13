"""Check trial counts and reproduce the approximate reading of Japan Figure 2."""

import csv
import sys
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INDEX = ROOT.parent.parent / "2026-12-13-emc-validation" / "outcomes.csv"


def rows(path):
    with path.open(newline="", encoding="utf-8") as file:
        data = list(csv.DictReader(file))
    assert len(data) == len({row["id"] for row in data})
    return {row["id"]: row for row in data}


def main():
    data = rows(ROOT / "observations.csv")
    index = rows(INDEX)
    assert set(data) == {"JP", "IM1", "CAB", "SOR", "LI", "POL", "GOU"}
    for key, row in data.items():
        assert row["article"] == index[key]["source"]
        assert (row["trial"], row["kind"]) == (index[key]["trial"], index[key]["kind"])
    specific = {
        key
        for key, row in index.items()
        if row["paired"] == "core" and row["kind"] == "Specific"
    }
    stable = {key for key in specific if data[key]["outcome"] == "SD"}
    required = {
        key for key, row in data.items() if row["recent_progression_rule"] == "required"
    }
    assert specific == {"JP", "IM1", "CAB", "SOR", "LI"}
    assert stable == {"JP", "SOR", "LI"}
    assert required == {"JP", "IM1"}
    print(
        "Entry required recent progression:",
        len(required & specific),
        "/",
        len(specific),
    )
    print(
        "Among groups reporting stable disease:",
        len(required & stable),
        "/",
        len(stable),
    )

    # Original 775 x 574 JPEG, zero-indexed from top left. Optional local copy.
    if len(sys.argv) > 1:
        assert sha256(Path(sys.argv[1]).read_bytes()).hexdigest() == (
            "595a1ce9d1d0ddb873d2a63f2e507af3f188632f11605e0093a2e553b308edc5"
        )

    # Axis ticks at x=51,677 for months 0,9 and y=249,129 for 20,60 mm.
    def months(x):
        return (x - 51) * 9 / (677 - 51)

    def mm(y):
        return 20 + (249 - y) * 40 / (249 - 129)

    points = [(51, 194), (334, 224), (570, 177), (691, 136)]
    for x, y in points:
        print(
            f"Approximate plotted point ({x}, {y}): {months(x):.2f} months, {mm(y):.1f} mm"
        )
    # Check against Table 1 and the two changes given in the figure caption.
    for (_, y), reported in zip(
        [points[0], points[1], points[3]], [38.4, 38.4 * 0.73, 38.4 * 1.50]
    ):
        assert abs(mm(y) - reported) < 1
    # Shift each selected point vertically by two pixels against regrowth.
    # A reading sensitivity test only. The tick locations are held fixed.
    high_nadir = mm(points[1][1] - 2)
    low_later = mm(points[2][1] + 2)
    assert low_later >= high_nadir * 1.20 and low_later - high_nadir >= 5


if __name__ == "__main__":
    main()
