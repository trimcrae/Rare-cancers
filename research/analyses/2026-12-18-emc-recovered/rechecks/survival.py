from math import erfc, log, prod, sqrt

age = [
    35,
    57,
    51,
    61,
    56,
    50,
    45,
    58,
    73,
    52,
    54,
    49,
    76,
    61,
    58,
    42,
    43,
    32,
    45,
    34,
    35,
    51,
    70,
    79,
    71,
    45,
    82,
    36,
    45,
    54,
    39,
    48,
    58,
    57,
    47,
    21,
    67,
    50,
    49,
    35,
    48,
    64,
]
sex = "MMMFMMM FMMMMFFMMFM".replace(" ", "") + "FFFMFFFFFMMFFFFMF" + "FMMFFMF"
size = [
    6,
    12,
    8.5,
    18,
    7,
    3,
    10,
    7,
    10,
    6,
    4,
    6,
    8,
    6,
    7,
    4,
    3,
    4,
    1.5,
    1.5,
    1.5,
    7,
    5,
    3,
    4,
    7,
    9.5,
    3,
    12,
    2.2,
    18,
    17,
    10,
    4,
    2,
    11,
    8,
    20,
    3,
    1.5,
    6,
    6,
]
fu = [
    37,
    13,
    3,
    72,
    24,
    128,
    42,
    103,
    17,
    3,
    18,
    148,
    7,
    4,
    42,
    140,
    102,
    48,
    54,
    38,
    42,
    54,
    9,
    12,
    46,
    216,
    35,
    316,
    171,
    112,
    249,
    213,
    62,
    128,
    169,
    122,
    84,
    12,
    97,
    260,
    212,
    62,
]
death = {4, 8, 32}
whole = set(range(1, 43))
sub = set(range(1, 36)) - {1, 4, 26, 27, 28}
for group in (whole, sub):
    print(
        len(group),
        *[sum(x[i - 1] for i in group) / len(group) for x in [age, size, fu]],
        sum(age[i - 1] >= 50 for i in group),
        sum(sex[i - 1] == "M" for i in group),
        sum(size[i - 1] >= 10 for i in group),
    )
print(sum(t >= 24 for t in fu))
for t in (72, 103, 213):
    print(t, sum(x >= t for x in fu))
for group in [whole]:
    for t in (60, 120, 214):
        print(
            t,
            prod(
                1 - 1 / sum(x >= fu[i - 1] for x in fu) for i in death if fu[i - 1] <= t
            ),
        )
for hr, l, h in [
    (12.7, 1.4, 115.3),
    (3.9, 1.1, 14.7),
    (1.156, 0.763, 1.752),
    (1.037, 1.023, 1.051),
    (1.009, 1.005, 1.012),
    (1.843, 1.013, 3.354),
    (4.235, 2.323, 7.721),
    (1.262, 0.693, 2.298),
    (0.286, 0.168, 0.486),
]:
    print(hr, erfc(abs(log(hr)) * 3.92 / log(h / l) / sqrt(2)))
rec = {
    7: 21,
    16: 48,
    24: 9,
    27: 5,
    29: 96,
    30: 57,
    31: 43,
    32: 144,
    33: 38,
    34: 120,
    35: 8,
    37: 60,
    39: 28,
    40: 132,
    41: 144,
    42: 35,
}
bad = {1, 37} | set(range(19, 36)) | set(range(39, 43))


def test(t):
    rec[28] = t
    e = v = 0
    km = 1
    out = []
    for m in sorted(set(rec.values()) | {60, 120}):
        risk = {i for i in whole if min(rec.get(i, 999), fu[i - 1]) >= m}
        events = {i for i in rec if rec[i] == m}
        km *= 1 - len(events) / len(risk)
        if m in {60, 120}:
            out.append(km)
        risk.discard(4)
        n = len(risk)
        p = len(risk & bad) / n
        e += len(events & bad) - p * len(events)
        if n > 1:
            v += len(events) * p * (1 - p) * (n - len(events)) / (n - 1)
    return *out, erfc(abs(e) / sqrt(2 * v))


result = [test(t) for t in range(1, 317)]
print([(min(x), max(x)) for x in zip(*result)])
print("Illustrative case 28 recurrence at month six", result[5])


# Brown original embedded 900-pixel-wide rasters. Manual axis and line centers.
def scale(bottom, top, values, maxval=100):
    return [round(maxval * (bottom - v) / (bottom - top), 1) for v in values]


bars = scale(633, 105, [626, 613, 554, 508, 329, 171, 224, 356, 521, 619], 80)
print("Fig 2", bars, sum(map(round, bars)))
for fig, bottom, top, y60, y120 in [
    (3, 347, 58, [187, 114, 103, 168], [207, 174, 132, 190]),
    (4, 434, 72, [81, 174, 226], [121, 243, 263]),
    (5, 402, 72, [258, 138], [323, 194]),
    (6, 382, 64, [117, 299], [179, 311]),
    (7, 398, 66, [216, 125], [238, 183]),
]:
    print("Fig", fig, scale(bottom, top, y60), scale(bottom, top, y120))
print("Table 4", sum([88, 75, 82, 100, 90, 91, 91, 94]) / 8)
from itertools import product

for den in product(*[range(x - 7, x + 1) for x in (32, 176, 26, 36)]):
    if sum(den) == 263 and all(
        round(round(x * p / 100) * 100 / x, 1) == p
        for x, p in zip(den, (20, 16.9, 0, 11.4))
    ):
        print("Table 2", den)
