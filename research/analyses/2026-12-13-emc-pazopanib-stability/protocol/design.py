"""Operating characteristics for the EMC rule in the ClinicalTrials.gov record.

Assume independent Bernoulli responses with a common probability, a fixed
first stage of nine, continuation after at least one, and at least three
responses in total. N=21 is hypothetical under this first-stage rule.
"""

from fractions import Fraction
from math import comb


def mass(n, k, p):
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def rejection(n, p):
    second = n - 9
    total = sum(
        mass(9, x, p) * mass(second, y, p)
        for x in range(1, 10)
        for y in range(second + 1)
        if x + y >= 3
    )
    # Alternative derivation subtracts paths blocked by a first-stage stop.
    unrestricted = sum(mass(n, x, p) for x in range(3, n + 1))
    stopped = (1 - p) ** 9 * sum(mass(second, x, p) for x in range(3, second + 1))
    if total != unrestricted - stopped:
        raise ArithmeticError("Two calculations disagree")
    return total


if __name__ == "__main__":
    print("total,Pr(reject at p=0.05),Pr(reject at p=0.25)")
    for n in (24, 21):
        a, power = (rejection(n, p) for p in (Fraction(1, 20), Fraction(1, 4)))
        print(f"{n},{float(a):.6f},{float(power):.6f}")
