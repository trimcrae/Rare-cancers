"""Independent event extraction and dynamic enumeration for the conditional bound."""

import math
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from PIL import Image

img = Image.open(Path(sys.argv[1]) / "peerj-14-21497-s005.png")
a = np.asarray(img)
rows = []
for x in np.rint(np.arange(12) * 29.5 + 768).astype(int):
    m = np.asarray(a[290:500, x - 1 : x + 2, :3], dtype=float).mean((1, 2))
    obs = 290 + np.flatnonzero(m < 215)
    death = a[547, x, 0] < 140
    rows.append((np.median(obs), death))
rows.sort(reverse=True)
print(rows)
d = [bool(t) for y, t in rows]
pair = [(i, j) for i in range(12) for j in range(12) if i < j and d[i]]
K = len(pair)
assert K == 37
paths = {0: 1}
for _ in range(12):
    nxt = Counter()
    for m, c in paths.items():
        for i in range(12):
            nxt[m | 1 << i] += c
    paths = nxt
dist = Counter()
for m, c in paths.items():
    h = sum(bool(m & 1 << i) and bool(m & 1 << j) for i, j in pair)
    dist[h] += c
N = 12**12
assert sum(dist.values()) == N
eh = F(sum(k * v for k, v in dist.items()), N)
u = 1 - eh / 66
z = F(90125, 100000) - u
assert z > 0
bound = math.exp(-2000 * float(z) ** 2)
tight = math.exp(-2000 * float(z * F(66, 37)) ** 2)
print(
    "EH",
    float(eh),
    "upper E",
    float(u),
    "bound",
    bound,
    "tighter",
    tight,
    "P(H=0)",
    dist[0] / N,
)
assert abs(float(u) - 0.771180004) < 1e-8 and bound < 2.1e-15
