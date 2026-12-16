"""Independent size check for PMID 36326382. Optional argument is the original XML file."""

import hashlib
import math
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction as Q
from itertools import combinations

# Three numeric columns transcribed from PDF Table 1 p. 1185, sorted by follow-up.
# Each row gives months, Ex indicator and size in cm. No direct identifiers.
ROWS = [
    (14, 1, 11),
    (19, 0, 11),
    (27, 1, 12),
    (32, 1, 14),
    (37, 0, 9),
    (39, 0, 10),
    (42, 1, 8),
    (42, 0, 7),
    (46, 1, 17),
    (47, 0, 9),
    (51, 1, 13),
    (74, 1, 9),
    (86, 0, 5),
]
T, E, X = zip(*ROWS)
ALL = set(range(len(ROWS)))
D = {i for i in ALL if E[i]}


def validate_xml(path):
    with open(path, "rb") as f:
        raw = f.read()
    assert (
        hashlib.sha256(raw).hexdigest()
        == "ba8c2d516db47c10329309963befddf3e1a4fa5be4931a0331b593370a2fe3de"
    )
    rows = ET.fromstring(raw).findall(".//table-wrap")[0].findall(".//tr")[1:]
    assert sorted(
        (int(row[8].text), int(row[9].text == "Ex"), int(row[3].text)) for row in rows
    ) == sorted(ROWS)


def test(group, censor_first=False):
    # One death at each distinct failure time. Hypergeometric variance per failure.
    assert len({T[i] for i in D}) == len(D)
    score = var = Q()
    for i in D:
        risk = {
            j
            for j in ALL
            if T[j] > T[i] or (T[j] == T[i] and (not censor_first or E[j]))
        }
        prob = Q(len(group & risk), len(risk))
        score += (i in group) - prob
        var += prob * (1 - prob)
    return score**2 / var


def survival(group, offset=0):
    s = s3 = s5 = Q(1)
    med = None
    for i in sorted(group & D):
        size = sum(T[j] >= T[i] for j in group)
        s *= Q(size - 1, size)
        month = T[i] + offset
        if month <= 36:
            s3 = s
        if month <= 60:
            s5 = s
        if med is None and s <= Q(1, 2):
            med = month
    return round(100 * float(s3), 1), round(100 * float(s5), 1), med


def main():
    if len(sys.argv) > 1:
        validate_xml(sys.argv[1])
    for k, expected in [(11, 0.01419815), (12, 0.08034778)]:
        g = {i for i in ALL if X[i] >= k}
        stat = test(g)
        p = math.erfc(math.sqrt(stat / 2))
        assert abs(p - expected) < 1e-7
        print(
            k,
            len(g),
            len(g & D),
            float(stat),
            p,
            math.erfc(math.sqrt(test(g, True) / 2)),
        )
        for offset in (0, 10):
            print(
                "month offset", offset, survival(g, offset), survival(ALL - g, offset)
            )
    # Distance to the ideal ROC point and Youden's J, using integer sizes.
    criteria = []
    for k in sorted(set(X))[1:]:
        g = {i for i in ALL if X[i] >= k}
        sens = Q(len(g & D), len(D))
        spec = Q(len(ALL - g - D), len(ALL - D))
        criteria.append((k, (1 - sens) ** 2 + (1 - spec) ** 2, sens + spec - 1))
    assert min(criteria, key=lambda v: v[1])[0] == 11
    assert max(criteria, key=lambda v: v[2])[0] == 12
    print("Nearest ideal cutoff 11, maximum Youden index cutoff 12")

    def area(cases):
        return sum(
            2 * (X[i] > X[j]) + (X[i] == X[j]) for i in cases for j in ALL - cases
        ) * Q(1, 84)

    a = area(D)
    assert a == Q(69, 84)
    tail = sum(
        abs(area(set(c)) - Q(1, 2)) >= abs(a - Q(1, 2)) for c in combinations(ALL, 7)
    )
    assert tail == 95
    print("AUC", float(a), "exact two-sided tail", tail, "of", math.comb(13, 7))
    for n in (13, 14):
        print(
            "normal approximation under null variance",
            n,
            "/504",
            math.erfc(abs(float(a) - 0.5) / math.sqrt(2 * n / 504)),
        )


if __name__ == "__main__":
    main()
