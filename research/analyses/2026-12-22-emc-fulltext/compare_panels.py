"""Optional check for copy81-05. No images are distributed or retained."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.optimize import minimize


def compare(panel, candidate):
    """Explore scale and position, preserving orientation. Scores are descriptive."""
    yy, xx = np.mgrid[7:137:2, 7:121:2]
    estimate = [2.12, 152, 2.05, candidate.shape[1] / 2]
    for blur in (5, 2, 0.5):
        source = gaussian_filter(panel, blur)[yy, xx].ravel()
        target = gaussian_filter(candidate, blur * 2)

        def loss(params):
            sy, cy, sx, cx = params
            matched = map_coordinates(target, [(yy - 72) * sy + cy, (xx - 64) * sx + cx], order=1)
            return -np.corrcoef(matched.ravel(), source)[0, 1]

        result = minimize(loss, estimate, method="Powell",
                          bounds=[(1.55, 2.9), (100, 200), (1.55, 2.9), (85, 175)])
        estimate = result.x
    return -result.fun, estimate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("article", type=Path)
    parser.add_argument("review_figure", type=Path)
    args = parser.parse_args()
    for path, digest in [
        (args.article, "229219057e4e5f56dc28d54af8b12517a6683465a5deda106a17021fa28b30fe"),
        (args.review_figure, "782fc6c8d5115bc32d2b51ee6644ba9b46e3132488fa24180a5eb5d4961d6d37"),
    ]:
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Different source version for {path.name}")
    with tempfile.TemporaryDirectory() as folder:
        prefix = Path(folder) / "case"
        subprocess.run(["pdfimages", "-j", args.article, prefix], check=True)
        with Image.open(Path(folder) / "case-002.jpg") as raw:
            # The PDF draws this embedded JPEG bottom to top.
            case = np.array(raw.transpose(Image.Transpose.FLIP_TOP_BOTTOM).convert("L"), float)
    with Image.open(args.review_figure) as raw:
        review = np.array(raw.convert("L"), float)
    for pair, row, col, left, right in [
        ("1a/A", 0, 0, 0, 265), ("1b/A", 0, 128, 0, 265),
        ("1d/B", 144, 0, 269, 524), ("1e/C", 144, 128, 528, 800),
    ]:
        score, best = compare(case[row:row + 144, col:col + 128], review[:, left:right])
        print(pair, round(score, 4), best.round(4))


if __name__ == "__main__":
    main()
