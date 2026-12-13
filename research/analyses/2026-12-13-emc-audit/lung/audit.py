"""Sensitivity analysis of published aggregate salvage data in Bishop et al."""

from itertools import combinations, pairwise
from math import erfc, sqrt


def audit(keep_last):
    # A bit represents an ordered end of observation. Events are deaths of disease.
    groups = [sum(1 << j for j in group) for group in combinations(range(13), 5)]
    pairs = set()
    for deaths in combinations(range(12 if keep_last else 13), 5):
        died = sum(1 << j for j in deaths)
        # Reuse group of size five to represent either surgery or unexposed
        # to systemic therapy. Complementing a group preserves two-sided P.
        surgical = []
        nonsystemic = []
        for mask in groups:
            d = (mask & died).bit_count()
            u = d
            v = 0
            for j in deaths:
                f = (mask >> j).bit_count() / (13 - j)
                u -= f
                v += f * (1 - f)
            if v <= 0:
                continue
            p = erfc(abs(u) / sqrt(2 * v))
            if 0.145 <= p < 0.155:
                surgical.append((mask, d, "higher" if u > 0 else "lower"))
            if 0.235 <= p < 0.245:
                nonsystemic.append(mask)
        for s, d, sign in surgical:
            for m in nonsystemic:
                pairs.add((d, sign, (s & ~m).bit_count()))
    return sorted(pairs)


def compute():
    """Conditional mathematical possibilities. No observed individual data."""
    scenarios = []
    for last_censor in (False, True):
        pairs = audit(last_censor)
        by_deaths = {}
        for d, sign, overlap in pairs:
            by_deaths.setdefault(str(d), {}).setdefault(sign, []).append(overlap)
        assert set(by_deaths) == set("01234" if last_censor else "012345")
        assert all(
            x == [1, 2, 3, 4, 5] for row in by_deaths.values() for x in row.values()
        )
        scenarios.append(
            {
                "require_last_censored": last_censor,
                "surgery_deaths_then_observed_minus_expected_sign_to_overlap_counts": by_deaths,
            }
        )

    # Any intersection between 12 lung-involved and 5 surgical cases among 13.
    possible = sorted(n for n in range(6) if 12 + 5 - n <= 13)
    assert possible == [4, 5]
    # 4 strictly descending segments in the 'Other' step curve.
    steps = (1.0, 0.75, 0.5, 0.25, 0)
    minimum = sum(x > y for x, y in pairwise(steps))
    assert 26 - 23 < minimum <= 26 - 22
    return {
        "Bishop": {
            "inputs": {
                "distant_relapses": 13,
                "lung_involved": 12,
                "resection_any_site": 5,
                "systemic_salvage": 8,
                "disease_deaths": 5,
                "surgery_p": 0.15,
                "chemotherapy_p": 0.24,
            },
            "possible_lung_involved_with_any_resection": possible,
            "conditional_logrank_scenarios": scenarios,
            "interpretation": "Compatibility of reported margins and rounded P values only. No event assignments observed or inferred.",
        },
        "Chiusole": {
            "metastatic": 26,
            "lung_table": 23,
            "lung_text": 22,
            "other_only_curve_approximate_levels": steps,
            "other_only_minimum_events": minimum,
            "locoregional_categories": [23, 8, 14, 2],
            "category_total": sum((23, 8, 14, 2)),
            "reported_locoregional_people": 17,
        },
        "Fice": {
            "synchronous_died_by_month_in_text": 17,
            "died_from_disease_followup_months_table_sorted": [10.5, 26],
        },
    }


if __name__ == "__main__":
    import json

    print(json.dumps(compute(), indent=2))
