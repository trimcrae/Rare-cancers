"""Count possible symptom outcomes for illustrative rules. No patient data imputed."""

from graph.check import bounds, rows


def compatible(n, k):
    # Exhaust every four-cell table of imaging and symptom outcomes.
    possible = {"both": set(), "either": set(), "imaging": set()}
    for both in range(n + 1):
        for scan in range(n - both + 1):
            for relief in range(n - both - scan + 1):
                # 'scan' and 'relief' here count the two single-outcome cells.
                if both + scan > 18:
                    continue  # only one PR and 17 stable among the 20 assessed
                for rule, count in (
                    ("both", both),
                    ("either", both + scan + relief),
                    ("imaging", both + scan),
                ):
                    if count == k:
                        possible[rule].add(both + relief)
    return possible


def compare():
    assert 100 * 13 / 20 == 65
    assert compatible(20, 13) == {
        "both": set(range(13, 21)),
        "either": set(range(14)),
        "imaging": set(range(21)),
    }
    print(
        "13/20 illustration. Possible symptom counts by definition: both 13–20, either 0–13, imaging 0–20."
    )
    cohort = {
        name: (total, strokes)
        for panel, name, _, total, _, strokes in rows()
        if panel == "A"
    }
    total = sum(n for n, _ in cohort.values())
    group = ["Partial response", "Stable disease"]
    best = sum(cohort[g][0] for g in group)
    assert (best, total) == (20, 22)
    assert round(100 * best / total) == 91
    exits = [bounds(t) for g in group for t in cohort[g][1]]
    minimum = sum(end < 6 for _, end in exits)
    maximum = sum(start <= 6 for start, _ in exits)
    assert (minimum, maximum) == (1, 2)
    assert (best - maximum, best - minimum) == (18, 19)
    assert [round(n * 100 / total, 1) for n in range(18, 21)] == [81.8, 86.4, 90.9]
    print(
        "Of 20 with PR or SD in panel A, 1–2 had an event by six months. Neither count measures symptoms."
    )


if __name__ == "__main__":
    compare()
