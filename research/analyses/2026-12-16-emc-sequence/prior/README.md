---
id: DOC-EMC-PRIOR-MIX-20261216
title: Could the four EMC participants explain the earlier treatment comparison?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test whether an association in a mixed trial identifies the consequences of previous therapy.
scope: The 49-person initial IMMUNOSARC central efficacy group and the effect of removing EMC or accounting for subtype.
audience: [external reviewers, maintainers]
---

# The four EMC histories cannot explain the entire six-month gap

**Even removing all four, the gap would exceed 15 percentage points in the other diagnoses under the assumptions below.** This does not tell us which group did better within EMC. Even the direction of an analysis comparing people within the same cancer types can change with the unknown treatment histories.

[Martin-Broto et al., Tables 1 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/#T3) report an estimated 73% alive without progression at six months in people with prior antiangiogenic therapy versus 41% in the rest. The full progression-free survival comparison has P = 0.27. Neither the two percentages nor their difference is an estimate of the effect of giving one therapy before another. The [later EMC cohort](../recheck/README.md) addresses a different population.

## What follows without an individual key

Use ordinary Kaplan–Meier estimation from enrollment, a common central analysis of 49 people, complete prior-treatment classification, whole percentage rounding and the [published figure, PDF p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf#page=6). Treat arrows as end of follow-up without progression and other endings as events.

1. Two arrows occur before month six. Exactly 25 earlier events are compatible with the printed pooled estimate of 48%, regardless of where those two losses are placed. This also selects the later side of the borderline bar near month six. A different time convention or different censoring could invalidate this calculation.
2. Table 1 permits eight through eleven earlier antiangiogenic recipients in the 49. Enumerating both subgroups independently, **only eleven** can recover 73% and 41% simultaneously with those total counts. They experienced three events before any censoring, leaving an estimate of 8/11. Zero or one early censoring after those events is possible. All 11 exposed entrants therefore appear to have reached the efficacy analysis. This strengthens the [previous one-pixel sensitivity example](../../2026-12-15-emc-criteria/esmo/README.md) without needing the exact order of the early bars or the median link.
3. All four EMC bars pass month six. Removing any number of them from either subgroup can only lower that group's estimate or leave it unchanged. Even assigning all four to the previously exposed group before removing them leaves 4/7, about 57%. The other estimate stays below 41.5%. Allowing all orderings compatible with the subgroup counts gives a minimum difference of 15.66 percentage points before rounding. This is a one-sided bound. Some orderings in the enumeration might not reproduce the actual plot.

## A check for differences in the mix of diagnoses

We assigned the 11 exposure labels in **two hypothetical ways** to the [plotted rows](ranks.csv). Both retain the [proposed EMC responder](../../2026-12-15-emc-criteria/median/README.md) in the exposed group, match both six-month percentages and both medians (15.5 and 4.4 months), and give a two-sided log-rank P rounding to 0.27. Both have at least one person with and one without prior exposure in each of the eight diagnoses.

| Example | Exposed group events minus expected, pooled | Recalculated within each diagnosis and summed |
|---|---:|---:|
| A | −3.09 | −3.65 |
| B | −3.02 | +1.56 |

In the log-rank calculation each event contributes one expected event split according to who is still at risk. Fewer events than expected in the previously exposed group give a negative score. The change of sign between the two examples shows the missing information matters. **Neither example is a patient record or a treatment recommendation.** We sought opposite signs after observing the marginal results, assumed distinct times ordered by chart position, used the earlier one-pixel shift, and fit no confidence intervals, overall survival or joint distribution with other covariates. We did not test all possible subgroup models. See also the [sensitivity to how subtypes are grouped](../markers/README.md) and [previous line counts](../firstprior/README.md).

[Plan](plan.txt) · [Sources](sources.json). Run `python -B check.py` to reproduce the bounds and examples. With a raw directory, check source hashes, published summaries, marker positions against the earlier extract, and labels against the PDF. Times are approximate months. Moving the two axis marks and each bar end by up to three pixels leaves the same two early losses. A genuine comparison by diagnosis requires a cross-tabulation of prior exposure, disease type and outcomes. No individual drug or lung outcome can be inferred from this analysis. Human verification remains necessary.
