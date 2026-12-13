"""Aggregate GEIS-32 PFS checks. No individual follow-up records are inferred."""

import hashlib
import itertools
import re
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

# A/B/C. Each vector is a pooled count. Times are from trial inclusion.
starts = [22, 22, 23]
at10 = [17] * 3
at20 = [8] * 3
at30 = [2] * 3
cens20 = [3] * 3  # between 10 and 20
cens30 = [5] * 3  # between 20 and 30


def groups(xs):
    for _, group in itertools.groupby(enumerate(xs), key=lambda p: p[1] - p[0]):
        run = [x for _, x in group]
        yield (min(run), max(run))


def verify(pdf):
    import numpy as np
    import pymupdf

    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == (
        "d4c465946c1a167b0e142835e362d2b69fd9936d3b869684b3ae5215ec423b7d"
    )
    txt = subprocess.check_output(
        ["pdftotext", "-layout", "-f", "6", "-l", "6", str(pdf), "-"], text=True
    )
    tab = [
        [(int(a), int(c)) for a, c in re.findall(r"(\d+)\s*\((\d+)\)", line)]
        for line in txt.splitlines()
        if "(0)" in line
    ]
    assert len(tab) == 7
    panels = [tab[:3], tab[3:5], tab[5:]]
    for time, what, expected in [
        (0, 0, starts),
        (1, 0, at10),
        (2, 0, at20),
        (3, 0, at30),
        (1, 1, [0] * 3),
        (2, 1, cens20),
        (3, 1, cens30),
    ]:
        assert [sum(row[time][what] for row in part) for part in panels] == expected
    with pymupdf.open(stream=pdf.read_bytes(), filetype="pdf") as doc:
        for i, ref in enumerate((8416, 8422, 8427)):
            im = pymupdf.Pixmap(doc, ref)
            a = np.frombuffer(im.samples, dtype=np.uint8).reshape(504, 629, 3)
            ticks = list(groups(np.where(a[449, :, 0] < 180)[0].tolist()))[1:-1]
            assert ticks == [(92, 92), (203, 204), (314, 315), (426, 426), (537, 538)]
            saturation = np.ptp(a[:440], axis=2)
            # Event strokes exceed the short (~7 px) censor marks. Check all
            # cutoffs and require non-overlap despite two extra pixels per side.
            for threshold, width in itertools.product([12, 15, 25, 40], [10, 11, 12]):
                v = saturation > threshold
                v[:, :92] = False
                tall = np.logical_and.reduce(
                    [v[j : j + 440 - width + 1] for j in range(width)]
                )
                xs = np.where(tall.any(axis=0))[0]
                # Month 12 lies near x226, month 24 near x359.
                assert set(xs) <= set(range(96, 180)) | set(range(237, 265)) | set(
                    range(306, 310)
                ) | set(range(327, 330))
                near = xs[(xs > 300) & (xs < 315)]
                assert 306 <= min(near) <= max(near) <= 309
                assert 327 <= min(xs[xs > 315]) <= max(xs[xs > 315]) <= 329
                assert max(xs[xs < 306]) + 2 < 270 - 2
                assert max(near) + 2 < 320 - 2 and 321 + 2 < min(xs[xs > 315]) - 2
            # Three censor strokes bracketed by event groups before the
            # median crossing. One more occurs between the two final drops.
            bands = [(29, 251), (95, 95), (207, 234)][i]
            for y, lo, hi, n in [(bands[0], 266, 305, 3), (bands[1], 311, 327, 1)]:
                mark = (saturation[y - 5 : y + 6, lo:hi] > 15).sum(axis=0)
                marks = list(
                    groups((np.where((mark >= 5) & (mark <= 10))[0] + lo).tolist())
                )
                assert len(marks) == n
                if n == 3:
                    assert 270 <= marks[0][0] and marks[-1][1] <= 283
                else:
                    assert 320 <= marks[0][0] and marks[0][1] <= 321
            # Cross-check risk remaining before any censor: subtract the
            # pooled counts implied by the heights at the x=266 plateau.
            for channel, n, t in [
                [(2, 4, 4), (1, 16, 8)],
                [(2, 12, 10), (0, 10, 2)],
                [(1, 20, 11), (0, 3, 1)],
            ][i]:
                y = round(424 - 395 * t / n)
                assert any(
                    saturation[j, 266] > 15 and a[j, 266].argmax() == channel
                    for j in range(y - 2, y + 3)
                )
    print("Source table, plotted heights, mark order and stroke-width checks passed.")


def pooled():
    for i, n in enumerate(starts):
        # The sole late step before 20 and the sole 20-30 event occur
        # on opposite sides of one censor mark. No earlier censors before
        # the first run of three. No events lie between month 10 and 12.
        pre = at20[i] + 1 + cens20[i]
        assert at20[i] - at30[i] - cens30[i] == 1
        s12 = F(at10[i], n)
        before = F(pre, n)
        after = before * F(at20[i], pre - cens20[i])
        s24 = after * F(at20[i] - 2, at20[i] - 1)
        assert before > F(1, 2) >= after
        print(
            "ABC"[i],
            n,
            "12m {:.2f}%, crossing {:.2f}% to {:.2f}%, 24m {:.2f}%".format(
                *tuple(100 * v for v in (s12, before, after, s24))
            ),
        )
    print(
        f"Median stroke center {40 * (307.5 - 92) / (537.5 - 92):.2f} months, conservative envelope {40 * (306 - 93) / (539 - 93):.2f} to {40 * (309 - 91) / (536 - 91):.2f} months"
    )


if __name__ == "__main__":
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
    pooled()
