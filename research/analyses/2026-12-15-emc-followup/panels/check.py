"""Check approximate plot coordinates and same-panel controls. No patient reconstruction."""

import hashlib
import json
import sys
from pathlib import Path
from statistics import median


def digitize(path):
    import numpy as np
    from PIL import Image

    im = np.array(Image.open(path), dtype=int)
    assert im.shape == (962, 1575, 3)
    red = (im[:, :, 0] - im[:, :, 2] > 40) & (im[:, :, 2] < 120)
    blue = (im[:, :, 2] - im[:, :, 0] > 60) & (im[:, :, 0] < 120)

    def centers(v, start=0):
        pts = np.flatnonzero(v) + start
        return [
            float(group.mean())
            for group in np.split(pts, np.flatnonzero(np.diff(pts) > 1) + 1)
        ]

    # red axis ticks, then the blue step and blue marks below the plateau
    return {
        "x": centers(red[755:770, 255:].sum(axis=0) > 3, 255),
        "y": centers(red[:760, 252:267].sum(axis=1) > 3),
        "drop": centers(blue[56:154, 275:].mean(axis=0) > 0.7, 275),
        "plateau": centers(blue[:, 380:1454].mean(axis=1) > 0.75),
        "marks": centers(blue[181:189, 275:].mean(axis=0) > 0.7, 275),
    }


def analyze(g):
    x, y = g["x"], g["y"]
    assert len(x) == 7 and len(y) == 21

    def time(px):
        return (px - x[0]) * 30 / (x[-1] - x[0])

    def height(px):
        return (y[-1] - px) * 100 / (y[-1] - y[0])

    assert all(abs(time(v) - 5 * i) < 0.1 for i, v in enumerate(x))
    assert all(abs(height(v) - (100 - 5 * i)) < 0.4 for i, v in enumerate(y))
    [drop] = map(time, g["drop"])
    [level] = map(height, g["plateau"])
    marks = list(map(time, g["marks"]))
    assert abs(drop - 2) < 0.1 and abs(level - 80) < 0.2
    rounded = [round(v) for v in marks]
    assert (
        rounded == [3, 4, 6, 9, 12, 25, 28]
        and max(abs(v - round(v)) for v in marks) < 0.1
    )
    # A single simultaneous drop, all 10 entering at zero and each later mark a censor.
    # Enumerate possible numbers leaving before the step, events there and remaining censors.
    layouts = [
        (pre, d, 10 - pre - d)
        for pre in range(10)
        for d in range(1, 11 - pre)
        if 10 - pre - d >= len(marks) and abs(100 * (1 - d / (10 - pre)) - level) < 0.2
    ]
    assert layouts == [(0, 2, 8)]
    # Test full marking with a tie. Also bound one unseen exit anywhere after the step.
    exits = [sorted([2, 2, *rounded, v]) for v in rounded]
    assert sorted({median(r) for r in exits}) == [5, 6, 7.5]
    for cutoff, expected in [(6, [5, 6]), (12, [3, 4]), (24, [2, 3])]:

        def counts(rows, cutoff=cutoff):
            return sorted({sum(v >= cutoff for v in r) for r in rows})

        assert counts(exits) == expected
        assert counts([[2, 2, *rounded, v / 10] for v in range(20, 281)]) == expected
    return rounded


def screen(scores):
    pos = [s for k, s in scores.items() if k.endswith("-test")]
    cross = [
        s for k, s in scores.items() if not k.endswith("-test") and k[:2] != k[4:6]
    ]
    assert len(pos) == 11 and len(cross) == 38 and len(scores) == 66
    assert min(s[0] for s in pos) > 200 and min(s[2] for s in pos) > 0.94
    assert max(s[0] for s in cross) < 50 and max(s[2] for s in cross) < 0.5


if __name__ == "__main__":
    data = json.loads(Path("extract.json").read_text())
    print("Approximate mark positions", analyze(data["plot"]))
    screen(data["controls"])
    if len(sys.argv) > 1:
        from panels import run

        raw = Path(sys.argv[1])
        for k, meta in json.loads(Path("sources.json").read_text()).items():
            assert (
                hashlib.sha256((raw / k).read_bytes()).hexdigest() == meta["sha256"]
            ), k
        assert digitize(raw / "imggr4_lrg.jpg") == data["plot"]
        screen(run(raw))
