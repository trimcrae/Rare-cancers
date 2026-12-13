"""Verify subtype counts offline, optionally repeating PDF measurements."""

import argparse
import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
TYPES = ("conventional", "mesenchymal", "dedifferentiated", "clear cell", "myxoid")
ARTICLE = dict(zip(TYPES, [3, 1, 1, 0, 1], strict=True))
APPENDIX = dict(zip(TYPES, [4, 1, 1, 0, 2], strict=True))
SOURCES = json.loads((HERE / "sources.json").read_text())


def load(path, key):
    buf = path.read_bytes()
    assert hashlib.sha256(buf).hexdigest() == SOURCES[key]["sha256"]
    return buf


def read_figure(pdf, offset=0, threshold=200):
    import fitz
    from PIL import Image

    with fitz.open("pdf", pdf) as doc:
        image = Image.open(io.BytesIO(doc.extract_image(245)["image"])).convert("RGB")
    assert image.size == (4500, 3776)
    keys = dict(
        zip(
            TYPES,
            [(1194, 127), (3270, 127), (2423, 127), (1194, 210), (4032, 127)],
            strict=True,
        )
    )
    rgb = {k: image.getpixel(xy) for k, xy in keys.items()}
    # Tick marks at 0 and -100 percent.
    zero, bottom = 1887.5, 3737
    scale = (bottom - zero) / 100
    assert all(max(image.getpixel((411, y))) < 100 for y in (1887, 3737))
    records = []
    for i in range(33):
        x = 540 + 120 * i + offset
        ys = [
            j
            for j in range(950, 3300)
            if not 1884 <= j <= 1891 and min(image.getpixel((x, j))) < threshold
        ]
        if not ys:
            records.append((i + 1, x, "no visible bar", None, None))
            continue
        direction = 1 if max(ys) > 1891 else -1
        edge = max(ys) if direction == 1 else min(ys)
        # Estimate midpoint of a roughly seven-pixel stroke.
        center_y = edge - direction * 3.5
        val = round((zero - center_y) / scale, 2)
        fill = image.getpixel((x, round((zero + center_y) / 2)))
        distance = {
            t: sum((a - b) ** 2 for a, b in zip(color, fill, strict=True))
            for t, color in rgb.items()
        }
        assert min(distance.values()) < 25**2, i
        records.append((i + 1, x, min(distance, key=distance.get), edge, val))
    return records


def verify(rows):
    assert len(rows) == 33
    assert [i for i, _, _, _, v in rows if v is None] == [13]
    visible = [(v, t) for _, _, t, _, v in rows if v is not None]
    assert Counter(t for _, t in visible) == dict(
        zip(TYPES, [19, 4, 5, 1, 3], strict=True)
    )
    assert Counter(t for v, t in visible if v <= -30) == Counter(ARTICLE)
    assert Counter(t for v, t in sorted(visible)[:8]) == Counter(APPENDIX)
    assert [t for _, t in sorted(visible)[6:8]] == ["myxoid", "conventional"]
    assert min(abs(v + 30) for v, _ in visible) > 0.2
    assert sorted(round(v) for v, t in visible if t == "myxoid") == [-54, -28, -2]
    # The Table 2 conventional count plus Results for the other types.
    assert 4 + sum(v for k, v in ARTICLE.items() if k != "conventional") == 7


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", type=Path)
    parser.add_argument("--transcription", type=Path)
    args = parser.parse_args()
    with (HERE / "measurements.csv").open() as inp:
        rows = [
            (
                int(r["slot"]),
                int(r["x"]),
                r["legend"],
                int(r["edge"]) if r["edge"] else None,
                float(r["change_percent"]) if r["change_percent"] else None,
            )
            for r in csv.DictReader(inp)
        ]
    verify(rows)
    if args.pdf:
        buf = load(args.pdf, "xiepdf")
        assert read_figure(buf) == rows
        for offset in [-15, 0, 15]:
            for threshold in [175, 200, 225]:
                verify(read_figure(buf, offset, threshold))
        print("PDF measurements and nine settings agree on the subtype counts.")
    if args.transcription:
        data = json.loads(load(args.transcription, "transcription"))
        records = data["appendix_rows"]
        assert Counter(
            TYPES[int(r[1])] for r in records if r[10].strip() == "PR"
        ) == Counter(APPENDIX)
        assert Counter(r[10].strip() for r in records) == {"PR": 8, "SD": 22, "PD": 3}
        print("Verified all 33 rows of the archived transcription.")
    print(
        "Six target changes reach 30 percent. The next two are myxoid and conventional."
    )


if __name__ == "__main__":
    main()
