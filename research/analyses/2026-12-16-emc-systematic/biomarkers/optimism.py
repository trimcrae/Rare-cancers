"""Secondary sensitivity diagnostic only, Chaiboonchoe et al. 10.7717/peerj.21497.

Tests one precise interpretation of Methods, conditional on Figure S3C.
Reads no files. Run with python -B optimism.py. No model or replacement
performance estimate. AI-derived, pending independent statistical review.
"""

from fractions import Fraction
from math import comb, exp

n = 12
replicates = 1000
reported = 0.9013
min_rounded = reported - 0.00005
# Subjects indexed by S3C observed time from shortest to longest.
# The first, second, third, eighth and ninth observations end in a death.
pairs = [(i, j) for i in (0, 1, 2, 7, 8) for j in range(i + 1, n)]
K = len(pairs)
max_boot_pairs = comb(n, 2)
assert (K, max_boot_pairs) == (37, 66)

# For any given bootstrap fit, every original comparable pair present
# in-bag receives mass >=1/66 there and mass 1/37 in the original data.
# Its concordance credit (0, 1/2 or 1) must be identical in the two
# evaluations. If H distinct comparable pairs are represented in-bag,
# at least H/66 of the two pair distributions overlaps. Hence for this
# fit in-bag C minus original C <= U = 1-H/66. This is an upper bound,
# not an equality. It holds for any model, including a poor fit.
both = 1 - 2 * Fraction(n - 1, n) ** n + Fraction(n - 2, n) ** n
mean_H = K * both
mean_U = 1 - mean_H / max_boot_pairs

# Independent exact check by grouping the 12**12 ordered bootstrap
# draws by the subset of original patients present in each. Each subset
# of size s has the same number of surjective ordered draws onto it.
weights = [
    sum((-1) ** (s - j) * comb(s, j) * j**n for j in range(s + 1)) for s in range(n + 1)
]
total = exact_H = 0
for mask in range(1, 1 << n):
    represented = sum(1 for i, j in pairs if mask & (1 << i) and mask & (1 << j))
    mass = weights[(mask).bit_count()]
    total += mass
    exact_H += mass * represented
assert total == n**n and Fraction(exact_H, total) == mean_H
max_mean_H = max_boot_pairs * (1 - min_rounded)

# Independent draws make the U values iid in [0,1]. The Hoeffding bound
# applies to U, not to raw differences of concordances in [-1,1].
tail = exp(-2 * replicates * (min_rounded - float(mean_U)) ** 2)
assert mean_U < min_rounded and tail < 2.1e-15
print("Comparable original pairs:", K)
print("Chance both members appear per bootstrap draw:", round(float(both), 6))
print("Expected distinct comparable pairs represented:", round(float(mean_H), 6))
print(
    "Upper bound on mean represented pairs needed to round to 0.9013:",
    round(max_mean_H, 6),
)
print("Upper bound on expected optimism under assumptions:", round(float(mean_U), 6))
print("Hoeffding upper bound for mean at least 0.90125:", format(tail, ".6g"))
