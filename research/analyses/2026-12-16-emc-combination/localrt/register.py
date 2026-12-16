"""Check spatial correspondence of displayed fields. Requires OpenCV and NumPy."""

import hashlib
import sys
from pathlib import Path

import cv2
import numpy as np

JPEG = "a2462c2c2c55a89c6cba5e6784f5aac6348ca5b1e1e1171ae3e5faabbc561a84"


def pdf_jpeg(data):
    """Extract the published JPEG stream (corroborated with pdfimages -j page 3)."""
    start = data.index(b"\xff\xd8\xff", data.index(b"730 0 obj"))
    end = data.index(b"\xff\xd9", start) + 2
    jpg = data[start:end]
    assert hashlib.sha256(jpg).hexdigest() == JPEG
    return jpg


def test(name, data, control=False):
    gray = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_GRAYSCALE)
    h, w = gray.shape
    # Same cut on each version and comparison. Exclude bottom labels and borders.
    left = gray[5 : h // 2 - 24, 5 : w // 2 - 5]
    right = gray[5 : h // 2 - 24, w // 2 + 5 : -5]
    sift = cv2.SIFT_create()
    a, x = sift.detectAndCompute(left, None)
    b, y = sift.detectAndCompute(right, None)
    pairs = cv2.BFMatcher().knnMatch(x, y, k=2)
    keep = [m for m, n in pairs if m.distance < 0.65 * n.distance]
    print(name, w, h, "retained", len(keep))
    if control:
        assert len(keep) < 10
        return
    src = np.float32([a[m.queryIdx].pt for m in keep])
    dst = np.float32([b[m.trainIdx].pt for m in keep])
    fit, mask = cv2.estimateAffine2D(src, dst, ransacReprojThreshold=1.5)
    print("inliers", mask.sum(), "scale", fit[0, 0], fit[1, 1])
    assert mask.sum() > 300
    assert np.allclose(fit[:, :2], [[0.98, 0], [0, 0.95]], atol=0.01)
    # Sensitivity check after seeing the full result. Refit only from left 45%.
    train = src[:, 0] < 0.45 * left.shape[1]
    half, _ = cv2.estimateAffine2D(src[train], dst[train], ransacReprojThreshold=1.5)

    def compare(matrix, cutoff):
        aligned = cv2.warpAffine(left, matrix, right.shape[::-1])
        cols = slice(int(cutoff * right.shape[1]), -20)
        x = aligned[15:-15, cols].ravel()
        y = right[15:-15, cols].ravel()
        return np.corrcoef(x, y)[0, 1]

    full = compare(fit, 20 / right.shape[1])
    distant = compare(half, 0.60)
    print(
        "correlation inside margins", full, "right region after restricted fit", distant
    )
    assert full > 0.90 and distant > 0.85


def compare_fields(root):
    cv2.setRNGSeed(0)
    cv2.setNumThreads(1)
    print(cv2.__version__, np.__version__)
    test("PMC Fig 1", (root / "Fig1").read_bytes())
    test("PDF Fig 1", pdf_jpeg((root / "paper").read_bytes()))
    test("PMC Fig 2", (root / "Fig2").read_bytes(), control=True)


if __name__ == "__main__":
    compare_fields(Path(sys.argv[1]))
