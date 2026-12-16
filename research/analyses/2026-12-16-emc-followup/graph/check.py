"""Read GEIS-32 through ten months without matching individual participants."""

import csv
import hashlib
import itertools
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def bounds(pair):
    # Outermost printed columns (pixel centers), retaining full endpoint tick widths.
    a, b = pair
    return 40 * (a - 93) / (538 - 93), 40 * (b - 91) / (537 - 91)


def rows():
    with (ROOT / "steps.csv").open() as fp:
        for r in csv.DictReader(fp):
            a, b, c = [int(r[k]) for k in ("at0", "at10", "censored_to10")]
            strokes = list(
                zip(
                    map(int, r["start_columns"].split()),
                    map(int, r["end_columns"].split()),
                    strict=True,
                )
            )
            assert c == 0 and a - b == len(strokes)
            assert all(y[0] > x[1] for x, y in itertools.pairwise(strokes))
            yield r["panel"], r["stratum"], r["colour"], a, b, strokes


def counts():
    summed = {}
    for panel, name, _, initial, ten, strokes in rows():
        early = sum(bounds(t)[1] < 6 for t in strokes)
        possible = sum(bounds(t)[0] <= 6 for t in strokes)
        assert [t for t in strokes if bounds(t)[0] <= 6 <= bounds(t)[1]] == (
            [(156, 159)] if possible != early else []
        )
        data = initial, initial - possible, initial - early, ten
        print(panel, name, data)
        if name == "Stable disease":
            assert data == (16, 14, 15, 13)
            assert (
                bounds(strokes[0])[1]
                < 168 / (365.25 / 12)
                < 168 / 30
                < bounds(strokes[1])[0]
            )
        if name == "Partial response":
            assert data == (4, 4, 4, 4)
        summed[panel] = tuple(a + b for a, b in zip(data, summed.get(panel, (0,) * 4)))
    assert summed == {
        "A": (22, 18, 19, 17),
        "B": (22, 18, 19, 17),
        "C": (23, 18, 19, 17),
    }
    print("Near-six stroke", bounds((156, 159)))
    print("At 6 months", summed)


def verify(path):
    import fitz
    import numpy as np

    def runs(xs):
        return np.split(xs, np.flatnonzero(np.diff(xs) > 1) + 1) if len(xs) else []

    def ends(xs):
        return [(int(x[0]), int(x[-1])) for x in runs(xs)]

    meta = json.loads((ROOT / "sources.json").read_text())["supplement.pdf"]
    assert hashlib.sha256(path.read_bytes()).hexdigest() == meta["sha256"]
    registry = (path.parent / "US02066285").read_bytes()
    assert (
        hashlib.sha256(registry).hexdigest()
        == json.loads((ROOT / "sources.json").read_text())["US02066285"]["sha256"]
    )
    section = json.loads(registry)["protocolSection"]
    assert section["identificationModule"]["nctId"] == "NCT02066285"
    (value,) = [
        outcome
        for outcome in section["outcomesModule"]["secondaryOutcomes"]
        if outcome["measure"] == "Clinical benefit rate (CBR)"
    ]
    assert (
        "CR, PR or SD during 6 months or more, presenting clinical improvement of symptoms"
        in value["description"]
    )
    doc = fitz.open(path)
    page = doc[5]
    labels = " ".join(page.get_text().split())
    assert "PFS (by RECIST) depending on molecular profile" in labels
    near = []
    for panel, name, colour, n, risk, strokes in rows():
        assert f"{name}: {n} (0) {risk} (0)" in labels
        ref = {"A": 8416, "B": 8422, "C": 8427}[panel]
        assert ref in [im[0] for im in page.get_images()]
        img = fitz.Pixmap(doc, ref)
        assert (img.width, img.height, img.n) == (629, 504, 3)
        rgb = (
            np.frombuffer(img.samples, dtype=np.uint8).reshape(504, 629, 3).astype(int)
        )
        ticks = np.flatnonzero(rgb[449, 80:570, 0] < 255) + 80
        assert ends(ticks) == [(91, 93), (203, 204), (314, 315), (425, 427), (537, 538)]
        axis = [np.average(xs, weights=255 - rgb[449, xs, 0]) for xs in runs(ticks)]

        def month(x, axis=axis):
            return 40 * (x - axis[0]) / (axis[-1] - axis[0])

        assert max(abs(month(x) - 10 * i) for i, x in enumerate(axis)) < 0.01
        yticks = np.flatnonzero(rgb[20:440, 60, 0] < 255) + 20
        y = [np.average(ys, weights=255 - rgb[ys, 60, 0]) for ys in runs(yticks)]
        assert len(y) == 6
        k = ["red", "green", "blue"].index(colour)
        score = np.maximum(0, rgb[:, :, k] - np.max(np.delete(rgb, k, axis=2), axis=2))
        # Vertical strokes extend well beyond a horizontal line or censor mark.
        for contrast in (1, 32, 64, 90):
            for length in (10, 12, 16):
                xs = (
                    np.flatnonzero(
                        np.count_nonzero(score[:, 87:204] > contrast, axis=0) > length
                    )
                    + 87
                )
                detected = ends(xs)
                assert len(detected) == len(strokes)
                for (a, b), (l, h) in zip(detected, strokes):
                    assert l <= a <= b <= h
                    if contrast == 1:
                        assert (a, b) == (l, h)
                    center = month(
                        np.average(
                            np.arange(a, b + 1), weights=score[:, a : b + 1].sum(0)
                        )
                    )
                    if l == 156:
                        near.append(center)
                    if name == "Stable disease":
                        assert abs(center - {136: 4.1, 156: 5.9, 176: 7.67}[l]) < 0.04
        # Plateau samples, omitting obscured or overlapping lines.
        for x in [94, 100, 108, 122, 148, 168, 192]:
            mass = score[20:440, x]
            if not np.any(mass):
                continue
            implied = (
                n
                * (y[-1] - np.average(np.arange(20, 440), weights=mass))
                / (y[-1] - y[0])
            )
            expected = n - sum(hi < x for _, hi in strokes)
            assert abs(implied - expected) < 0.03, (panel, name, x, implied, expected)
    print("Stroke center sensitivity", min(near), max(near))
    assert len(near) == 36 and 5.87 < min(near) <= max(near) < 5.93


if __name__ == "__main__":
    counts()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]) / "supplement.pdf")
