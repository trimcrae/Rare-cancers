"""Transcribed from tables in PMIDs 7590695 and 9781944. No event-time imputation."""

from math import erfc, sqrt
from statistics import mean, median

from scipy.stats import fisher_exact, ttest_ind

print(
    "7590695",
    mean([72, 69, 70, 16, 29, 53, 47, 64, 58, 61, 60]),
    mean([4.8, 4, 8.5, 5, 6, 2.5, 19, 2.5, 8, 9]),
)
s = [44, 25, 62, 54, 31, 45, 51, 70, 45, 32, 38, 60, 15, 40, 58, 66, 39, 43, 57, 21]
e = [63, 26, 77, 40, 44, 47, 53, 58, 61, 82, 24, 52, 75, 81, 21, 71, 57, 66, 47, 54]
sf = [50, 96, 148, 24, 32, 10, 73, 82, 31, 6, 49, 55, 180, 18, 47, 49, 31, 10, 168, 4]
ef = [67, 4, 8, 36, 68, 4, 4, 36, 8, 60, 136, 75, 79, 48, 28, 34, 60, 31, 79, 90]
print("9781944", mean(s), mean(e), ttest_ind(s, e), median(sf + ef), mean(sf + ef))
print(
    fisher_exact([[7, 2], [0, 6]]),
    fisher_exact([[7, 2], [0, 6]], alternative="greater"),
)
print(fisher_exact([[5, 1], [8, 6]]))


def lr(t, events, k):
    observed = variance = 0
    km = [1.0, 1.0]
    for x in sorted({t[i - 1] for i in events}):
        n = sum(y >= x for y in t)
        a = sum(y >= x for y in t[:k])
        d = sum(t[i - 1] == x for i in events)
        b = sum(t[i - 1] == x and i <= k for i in events)
        observed += b - d * a / n
        if n > 1:
            variance += a * (n - a) * d * (n - d) / (n * n * (n - 1))
        if a:
            km[0] *= 1 - b / a
        if n > a:
            km[1] *= 1 - (d - b) / (n - a)
        print(x, km)
    p = erfc(abs(observed) / sqrt(2 * variance))
    print("log-rank p", p)
    return p


assert sum(ef) == 955 and sum(sf) == 1163 and mean(ef + sf) == 52.95
assert median(ef + sf) == 47.5 and median(ef) == 42 and median(sf) == 48
dod = [3, 4, 6, 12, 15, 17, 18]
for extra, expected in [
    ([], 0.12862),
    ([1], 0.04296),
    ([10], 0.21736),
    ([1, 10], 0.08150),
]:
    print("Additional events among deaths with disease", extra)
    p = lr(ef, dod + extra, 6)
    assert abs(p - expected) < 0.00001
for extra in [[], [1, 10, 28]]:
    lr(ef + sf, dod + [26, 40] + extra, 20)
for removed in [
    [3, 4, 6, 12, 15, 17, 18, 26, 40],
    [3, 4, 6, 12, 15, 17, 18, 26, 40, 1, 10, 28],
]:
    t = ef + sf
    km = 1
    for x in sorted(set(t)):
        n = sum(y >= x for y in t)
        km *= 1 - sum(y == x and i + 1 not in removed for i, y in enumerate(t)) / n
        if km <= 0.5:
            print("Reverse KM median", x, km)
            break

    assert x == 55
