import io

import numpy as np
import pymupdf
from PIL import Image
from scipy.ndimage import center_of_mass, label


def counts(pdf, threshold, offset=0):
    with pymupdf.open(stream=pdf, filetype="pdf") as doc:
        imgs = doc[6].get_images()
        assert len(imgs) == 1 and imgs[0][2:4] == (1347, 936)
        x = np.asarray(
            Image.open(io.BytesIO(doc.extract_image(imgs[0][0])["image"]))
        ).astype(int)
    rows = {(i + 1, j + 1): [0, 0] for i in range(7) for j in range(10 + (i == 6))}
    for c, d in enumerate((x[:, :, 0] - x[:, :, 2], x[:, :, 2] - x[:, :, 0])):
        L, k = label(d > threshold, structure=np.ones((3, 3)))
        assert np.bincount(L.ravel())[1:].min() >= 8
        for y, x1 in center_of_mass(d > threshold, L, range(1, k + 1)):
            i = int((y - 51 - offset) // 126)
            j = int((x1 - (13 if i == 6 else 73) - offset) // 120)
            rows[i + 1, j + 1][c] += 1
    return [[i, j, *v] for (i, j), v in rows.items()]
