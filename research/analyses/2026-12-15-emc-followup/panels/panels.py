import itertools

import cv2 as cv
import numpy as np

files = {
    "x11_2.jpg": dict(
        zip(
            ["12" + c for c in "ABCDE"],
            [
                (0, 0, 192, 136),
                (202, 0, 400, 136),
                (410, 0, 600, 137),
                (111, 212, 287, 348),
                (346, 212, 525, 349),
            ],
        )
    ),
    "imggr3_lrg.jpg": {"14a": (3, 2, 1065, 685), "14b": (1327, 3, 2363, 667)},
    "x12_1.jpg": dict(
        zip(
            ["20" + c for c in "CDEF"],
            [
                (39, 21, 335, 251),
                (455, 21, 750, 251),
                (33, 327, 328, 558),
                (455, 327, 750, 558),
            ],
        )
    ),
}


def compare(x, y):
    cv.setRNGSeed(12)
    sf = cv.SIFT_create()
    a, b = sf.detectAndCompute(x, None)
    c, d = sf.detectAndCompute(y, None)
    cand = [
        m
        for m, n in cv.BFMatcher().knnMatch(b, d, k=2)
        if m.distance < 0.7 * n.distance
    ]
    if len(cand) < 3:
        return (0, 0, 0)
    A, inl = cv.estimateAffine2D(
        np.float32([a[m.queryIdx].pt for m in cand]),
        np.float32([c[m.trainIdx].pt for m in cand]),
        ransacReprojThreshold=2,
    )
    if A is None or np.linalg.det(A[:, :2]) < 0.4 or np.linalg.det(A[:, :2]) > 2.5:
        return (0, 0, 0)
    w = cv.warpAffine(x, A, (y.shape[1], y.shape[0]))
    mask = (w > 23) & (y > 23)
    if mask.sum() < 0.12 * y.size:
        return (0, 0, 0)

    def hi(im):
        im = im.astype(float)
        return (im - cv.GaussianBlur(im, (0, 0), 1.7))[mask]

    return (
        int(inl.sum()),
        round(float(np.corrcoef(w[mask], y[mask])[0, 1]), 3),
        round(float(np.corrcoef(hi(w), hi(y))[0, 1]), 3),
    )


def run(raw):
    cv.setNumThreads(1)
    panels = {}
    for f, rs in files.items():
        x = cv.imread(str(raw / f), 0)
        for k, (a, b, c, d) in rs.items():
            panels[k] = cv.resize(
                x[b:d, a:c],
                (320, round(320 * (d - b) / (c - a))),
                interpolation=cv.INTER_AREA,
            )
    out = {}
    for i, j in itertools.combinations(panels, 2):
        out[i + "-" + j] = compare(panels[i], panels[j])
    for k, v in panels.items():
        aug = cv.imdecode(
            cv.imencode(
                ".jpg",
                cv.resize(v[3:-3, 7:-7], (275, round(275 * (v.shape[0] - 6) / 306))),
                [cv.IMWRITE_JPEG_QUALITY, 80],
            )[1],
            0,
        )
        out[k + "-test"] = compare(v, aug)
    return out
