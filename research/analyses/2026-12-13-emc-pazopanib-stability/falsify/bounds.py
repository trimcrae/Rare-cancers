"""Reproduce the GEIS-32 aggregate sensitivity analysis with Python 3, offline."""

from math import comb

# Response, stable, progression/refractory. See challenge.md for provenance.
EARLY = (1, 17, 2)
LATE = (4, 16, 2)
E, L = sum(EARLY), sum(LATE)
TOTAL = 26


def possibilities(overlap):
    """All binary transition tables consistent with both aggregate margins."""
    for retained_pr in range(EARLY[0] + 1):
        for gain in range(LATE[0] + 1):
            for loss in range(EARLY[0] + 1):
                unchanged_other = overlap - retained_pr - gain - loss
                outside_early_pr = EARLY[0] - retained_pr - loss
                outside_late_pr = LATE[0] - retained_pr - gain
                if (
                    unchanged_other >= 0
                    and 0 <= outside_early_pr <= E - overlap
                    and 0 <= outside_late_pr <= L - overlap
                ):
                    yield gain, loss


def subset_limits(pool, subset):
    """How many of the four recorded PRs must or could be included?"""
    return max(0, LATE[0] - (pool - subset)), min(subset, LATE[0])


def rejection(p, require_stage):
    """Unconditional probability of meeting the specified rule under iid outcomes."""

    def mass(n, k):
        return comb(n, k) * p**k * (1 - p) ** (n - k)

    return sum(
        mass(9, a) * mass(15, b)
        for a in range(int(require_stage), 10)
        for b in range(16)
        if a + b >= 3
    )


def main():
    # Conditional on the 24 entrants being among the 26 and the same early death
    # absent from both evaluable sets, their union can contain at most 25.
    for shared in range(E + L - (TOTAL - 1), E + 1):
        pairs = set(possibilities(shared))
        gains = [g for g, _ in pairs]
        print(
            "Shared",
            shared,
            "new PRs in common set",
            min(gains),
            max(gains),
            "unchanged response flags possible",
            (0, 0) in pairs,
        )
    # Two witnesses also preserve the counts of stable and refractory cases.
    # Each row holds shared categories before and after, then exits and additions.
    for before, after, exits, additions in [
        ((1, 16, 2), (1, 16, 2), (0, 1, 0), (3, 0, 0)),
        ((1, 17, 2), (2, 16, 2), (0, 0, 0), (2, 0, 0)),
    ]:
        assert sum(before) == sum(after)
        assert tuple(a + b for a, b in zip(before, exits)) == EARLY
        assert tuple(a + b for a, b in zip(after, additions)) == LATE
    for pool, subset in [(L, 21), (23, 21), (TOTAL, 24), (L, 9)]:
        print("Recorded PRs in", subset, "of", pool, subset_limits(pool, subset))
    for p in (0.05, 0.25):
        print(
            f"p={p:.2f} two stages {rejection(p, True):.6f} "
            f"final count alone {rejection(p, False):.6f}"
        )


if __name__ == "__main__":
    main()
