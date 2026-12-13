"""Check the published aggregate counts or repeat the two plot measurements."""

import argparse
import hashlib
import json
import math
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def classify(image, points, legend, radius):
    swatches = {key: image.getpixel(point) for key, point in legend.items()}
    labels = []
    for point in points:
        pixel = image.getpixel(point)
        nearest = min(swatches, key=lambda key: math.dist(pixel, swatches[key]))
        labels.append(
            nearest if math.dist(pixel, swatches[nearest]) <= radius else "unknown"
        )
    return labels


def measure(pdf):
    from PIL import Image

    sources = json.loads((ROOT / "sources.json").read_text())["requests"]
    digest = next(item["sha256"] for item in sources if item["id"] == "pdf")
    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == digest
    with tempfile.TemporaryDirectory() as folder:
        prefix = str(Path(folder) / "plot")
        subprocess.run(
            ["pdfimages", "-f", "6", "-l", "6", "-png", str(pdf), prefix], check=True
        )
        first = Image.open(prefix + "-000.png").convert("RGB")
        second = Image.open(prefix + "-001.png").convert("RGB")
    assert first.size == (1636, 901) and second.size == (1264, 1151)

    # Manual coordinates relative to upper left. Sample bar interiors near zero.
    legend2 = {
        "UPS": (510, 76),
        "FS": (510, 175),
        "AS": (510, 275),
        "LMS": (510, 371),
        "SS": (892, 75),
        "CCS": (892, 165),
        "EMC": (890, 263),
        "ASPS": (1220, 75),
        "ES": (1220, 165),
        "LPS": (1220, 264),
    }
    points2 = [
        (round(236 + (1599 - 236) * i / 38), 506 if i < 24 else 521) for i in range(39)
    ]
    legend3 = dict(
        zip(
            ["CCS", "UPS", "FS", "LPS", "SS", "AS", "ES", "ASPS", "EOS", "LMS"],
            [(851, y) for y in [380, 418, 456, 494, 542, 578, 615, 647, 692, 730]],
        )
    )
    points3 = [(76, round(21 + (1039 - 21) * i / 38)) for i in range(39)]
    result = {}
    for radius in [30, 40, 50]:
        labels2 = classify(first, points2, legend2, radius)
        labels3 = classify(second, points3, legend3, radius)
        assert "EMC" not in legend3
        bars = []
        for index, label in enumerate(labels2):
            if label != "EMC":
                continue
            x, _ = points2[index]
            # The printed scale gives zero at row 515 and +30 at 433.
            rows = [
                y
                for y in range(100, 515)
                if math.dist(first.getpixel((x, y)), first.getpixel(legend2["EMC"]))
                <= radius
            ]
            assert len(rows) > 35
            bars.append(
                {
                    "position": index + 1,
                    "x": x,
                    "top": min(rows),
                    "approximate_percent": round(30 * (515 - min(rows)) / (515 - 433)),
                }
            )
        result[str(radius)] = {
            "figure2": Counter(labels2),
            "figure3": Counter(labels3),
            "emc": bars,
        }
    return result


def verify(results):
    assert len(results) == 3
    for row in results.values():
        assert sum(row["figure2"].values()) == sum(row["figure3"].values()) == 39
        assert [(x["position"], x["approximate_percent"]) for x in row["emc"]] == [
            (10, 18),
            (12, 18),
        ]
        assert row["figure2"]["unknown"] == 2
        assert row["figure3"]["EOS"] == 2 and "EMC" not in row["figure3"]
    # Table 2 Others column, partial response + stable + progressive.
    total = 2 + 11 + 3
    assert total == 16 and total > 15


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", type=Path)
    args = parser.parse_args()
    saved = json.loads((ROOT / "measurements.json").read_text())
    verify(saved)
    if args.pdf:
        assert measure(args.pdf) == saved
    print("Checked two candidate EMC bars in Figure 2. No EMC key in Figure 3.")
