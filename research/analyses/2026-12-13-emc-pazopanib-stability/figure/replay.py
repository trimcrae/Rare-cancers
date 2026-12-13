"""Replay the supplementary Figure 1 check, optionally against the original PDF."""

import hashlib
import itertools
import re
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

# Printed p5. The first vector is number at risk at months 0,10,20,30,40.
# The second is the four parenthesised interval counts after baseline.
rows = {
    "PR": ([4, 4, 1, 0, 0], [0, 3, 1, 0]),
    "SD": ([16, 13, 7, 2, 1], [0, 0, 4, 1]),
    "REF": ([2, 0, 0, 0, 0], [0, 0, 0, 0]),
    "TS": ([12, 12, 7, 1, 1], [0, 3, 5, 0]),
    "NTS": ([10, 5, 1, 1, 0], [0, 0, 0, 1]),
    "EWS": ([20, 16, 7, 2, 1], [0, 3, 5, 0]),
    "TAF": ([3, 1, 1, 0, 0], [0, 0, 0, 0]),
}


def blocks(risk, censor):
    events = [a - b - c for a, b, c in zip(risk, risk[1:], censor)]
    assert min(events + censor + risk) >= 0
    return events + censor + [risk[-1]]


def prefix():
    # Sensitivity to ignoring the late table. Enumerate only through month 20.
    feasible = {(0, 0)}
    for t in (0, 1, 2, 3, 4):
        vectors = {}
        for k, (risk, cens) in rows.items():
            seq = blocks(risk, cens)
            vectors[k] = (seq[0], seq[1], seq[4], seq[5], risk[2])[t]
        pr, sd, ref, ts, nts = (vectors[k] for k in ("PR", "SD", "REF", "TS", "NTS"))
        assert pr + sd + ref == ts + nts
        new = set()
        for p, s, r in itertools.product(*(range(1 + n) for n in (pr, sd, ref))):
            if p + s + r == ts:
                new.update((n + s, a + s * (t == 4)) for n, a in feasible)
        feasible = new
    print("With only 0-20 month tables, SD at risk / starting SD for TS vs NTS")
    for n, a in sorted(feasible):
        print(f"{a}/{n} vs {rows['SD'][0][2] - a}/{rows['SD'][0][0] - n}")


def partition():
    # Entries cover four intervals of PFS events, four intervals of censoring,
    # and those still at risk at 40. No ordering within intervals is needed.
    b = {k: blocks(*v) for k, v in rows.items()}
    sdts, sdnts = [], []
    for pr, sd, ref, ts, nts in zip(*(b[k] for k in ("PR", "SD", "REF", "TS", "NTS"))):
        assert pr + sd + ref == ts + nts
        assignments = [
            v
            for v in itertools.product(*(range(1 + n) for n in (pr, sd, ref)))
            if sum(v) == ts
        ]
        assert len(assignments) == 1, assignments
        p, s, r = assignments[0]
        assert p == pr and r == 0
        sdts.append(s)
        sdnts.append(sd - s)
    for name, v in [("SD with shrinkage", sdts), ("SD without shrinkage", sdnts)]:
        risk = [sum(v)]
        for e, c in zip(v[:4], v[4:8]):
            risk.append(risk[-1] - e - c)
        assert blocks(risk, v[4:8]) == v
        print(name, "risk", risk, "events", v[:4], "censored", v[4:8])


def check_original(pdf):
    import pymupdf

    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == (
        "d4c465946c1a167b0e142835e362d2b69fd9936d3b869684b3ae5215ec423b7d"
    )
    txt = subprocess.check_output(
        ["pdftotext", "-layout", "-f", "6", "-l", "6", str(pdf), "-"], text=True
    )
    tab = [
        list(map(int, re.findall(r"(\d+)\s*\(", line)))
        + list(map(int, re.findall(r"\((\d+)\)", line)))
        for line in txt.splitlines()
        if "(0)" in line
    ]
    assert tab == [a + [0] + c for a, c in rows.values()]
    # Figure 1A/B/C use the same 629 x 504 pixel axes. Read original embedded
    # images, without page scaling. Test line heights at every tick with
    # positive risk and count short vertical strokes across the flat segments.
    with pymupdf.open(stream=pdf.read_bytes(), filetype="pdf") as doc:
        pix = [pymupdf.Pixmap(doc, ref) for ref in (8416, 8422, 8427)]
        data = [p.samples for p in pix]
        assert all((p.width, p.height, p.n) == (629, 504, 3) for p in pix)

    def saturated(i, x, y):
        j = (629 * y + x) * 3
        rgb = data[i][j : j + 3]
        return max(rgb) - min(rgb) > 15

    # Map the displayed 1.0 and 0.0 to rows 29 and 424. Allow two pixels.
    # The combinations below encode the order of steps and tick marks read
    # from the plateaus, independently of the transcription of the risk table.
    heights = {
        "PR": (0, [1, 1, None, None]),
        "SD": (0, [F(13, 16), F(7, 16), F(7, 16) * F(5, 6), F(7, 16) * F(5, 6)]),
        "REF": (0, [None] * 4),
        "TS": (1, [1, F(10, 12), F(10, 12) * F(5, 6), F(10, 12) * F(5, 6)]),
        "NTS": (1, [F(5, 10), F(1, 10), F(1, 10), None]),
        "EWS": (2, [F(16, 20)] + [F(11, 20) * F(7, 8)] * 3),
        "TAF": (2, [F(1, 3), F(1, 3), None, None]),
    }
    for k, (i, hs) in heights.items():
        for x, r, h in zip((203, 314, 426, 537), rows[k][0][1:], hs):
            assert (h is None) == (r == 0)
            if h is not None:
                y = round(424 - 395 * h)
                channel = {"PR": 2, "SD": 1, "TS": 2, "NTS": 0, "EWS": 1, "TAF": 0}[k]

                def ink(t, i=i, x=x, channel=channel):
                    j = (629 * t + x) * 3
                    rgb = data[i][j : j + 3]
                    return saturated(i, x, t) and max(rgb) == rgb[channel]

                assert any(ink(t) for t in range(y - 2, y + 3)), (k, x)
    # Check the order and the counts of marks. The short stroke on the
    # no-shrinkage plateau is green, so use saturation rather than line hue.
    # Ranges below exclude tall event strokes and cover all visible tick runs.
    bands = {
        "PR": [(29, 146, 420)],
        "SD": [(251, 311, 327), (280, 335, 580)],
        "REF": [],
        "TS": [(95, 266, 327), (150, 335, 580)],
        "NTS": [(384, 311, 450)],
        "EWS": [(207, 266, 305), (234, 311, 580)],
        "TAF": [],
    }
    ticks = {}
    for k, segments in bands.items():
        i = heights[k][0]
        marks = []
        for y, left, right in segments:
            xs = [
                x
                for x in range(left, right)
                if 5 <= sum(saturated(i, x, t) for t in range(y - 5, y + 6)) <= 10
            ]
            marks.extend(
                max(g for _, g in run)
                for _, run in itertools.groupby(
                    enumerate(xs), key=lambda p: p[1] - p[0]
                )
            )
        ticks[k] = sorted(marks)
        counts = [
            sum(a < x <= b for x in marks)
            for a, b in zip([92, 203, 314, 426, 537], [203, 314, 426, 537, 580])
        ]
        print(k, "visible censor marks in four intervals and beyond 40", counts)
        expected = rows[k][1] + [rows[k][0][-1]]
        delta = [v - w for v, w in zip(counts, expected)]
        assert delta == ([0, 0, 0, 1, 0] if k == "EWS" else [0] * 5)
    assert (
        sorted(ticks["PR"] + ticks["SD"])
        == sorted(ticks["TS"] + ticks["NTS"])
        == ticks["EWS"]
    )
    print(
        "A and B censor marks align. C has one additional mark vs its printed 30-40 count."
    )


if __name__ == "__main__":
    if len(sys.argv) > 1:
        check_original(Path(sys.argv[1]))
    partition()
    prefix()
