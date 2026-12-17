---
id: DOC-EMC-REGISTRY-MARGINS-20261217
title: Could surgical margins alone reverse the observed recurrence comparison?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Bound recorded outcome fractions with the published group totals and challenge the bounds under alternative assumptions.
scope: New aggregate sensitivity analysis of Masunaga Tables 2–4. No treatment effect or patient records inferred.
audience: [external reviewers, maintainers]
---

# Could surgical margins alone reverse the observed recurrence comparison?

**Within the 134 operated patients who had no distant spread at diagnosis, the radiation group had a lower fraction of recorded local recurrences.** The difference stays in that direction even if both groups are given the same distribution of surgical margins as the whole cohort. A difference in follow-up, the timing and choice of treatment or other differences in disease could still explain it.

[Original article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/) · [Publisher PDF](https://link.springer.com/content/pdf/10.1186/s13018-025-06245-6.pdf) · [Original tests](../../2026-12-16-emc-systematic/registry/README.md) · [Checks](checks.csv) · [Source log](sources.json)

## What can be learned from counts alone?

R0 means the surgical edge was clear. R1 and R2 refer to microscopic and visible residual tumor, respectively. The Results on page 3 give the following totals for radiation just before or after surgery.

| Group | R1 or R2 | R0 | Recurrences observed |
|---|---:|---:|---:|
| Radiation | 10 | 14 | 2 of 24 (8.3%) |
| No perioperative radiation | 20 | 90 | 14 of 110 (12.7%) |

There are three ways to split two recurrences between the two margin groups in the first row. There are 15 ways to split 14 in the second. All [45 allocations](splits.csv) respect the counts above. They are hypothetical and need not fit the survival curves. For each group, multiply its R1/R2 recurrence fraction by 30/134 and its R0 fraction by 104/134, then sum. Subtract the second group's result from the first. **The difference ranges from −11.19 to −0.99 percentage points.** This range describes missing cross-tabulation. It has no statistical confidence level.

[Stress tests](bounds.csv) use each group's own margin mix as the common target. Both preserve the direction, hence so does any weighted average of those mixes. A target with 50% positive margins could reverse the comparison. So could **one more** hypothetical recurrence in the radiation group with the original pooled weights. For example, if all three and all 14 occurred in R0, the two R0 fractions would be 3/14 and 14/90. These sensitivity examples relax other study results and are not claims about missed events.

The fractions include unequal observation time and omit the timing of death or loss to follow-up. They cannot estimate recurrence at a common year. Figure 2 and Table 2 use time from surgery and yield an imprecise univariable hazard ratio, 0.50 (95% interval 0.11–2.25). Margin can also be influenced by preoperative treatment. It need not be a pretreatment confounder. The study cannot identify the effect of radiation from these comparisons.

## Additional check using the precision of the estimates

The following test has stronger assumptions. Use only univariable Cox fits with a single fixed binary predictor, the full 134 observations, ordinary unweighted partial likelihood, Breslow or Efron handling of ties and model-based log-Wald intervals. Under those conditions, each of D event contributions has a fitted probability p of falling in the positive group. For an untied event, this is the risk-weighted fraction of that group just before the event. Tied events contribute repeated fractions or Efron fractions with the tied risk gradually removed. If K events are in that group, the derivative of the log partial likelihood at its finite maximum gives sum(p) = K. Its negative second derivative gives information I = sum(p × (1 − p)). Because sum(p²) ≥ K²/D, **I ≤ K(D − K)/D**. With an ordinary Wald interval, I equals the inverse squared standard error. A necessary lower bound on I follows by widening the displayed limits outward by 0.005 before measuring the log interval width.

[Nine tests](models.csv) include the three splits that the Results give directly. All three pass. The local recurrence margin interval requires at least 3.701 units of information. Five events or fewer in one margin group would allow at most 5 × 11/16 = 3.4375. This leaves six to ten R1/R2 recurrences and 15 candidate allocations. The information test restricts what could work. It cannot show that any specific arrangement fits all estimates.

**Keep the death endpoint separate.** The two Table 4 intervals imply at least 2.175 units each, more than the 2 allowed with three of nine events in one group. Each binary split would need four versus five deaths in either order. The treatment and margin splits can overlap. Across 20 remaining allocations the recorded disease-death difference would point the opposite way from local recurrence. This is an assumption check only. Disease-specific survival starts at diagnosis. Table 4's final stepwise model retains site and size. Neither a cause of death nor an effect of radiation can be inferred from the marginal estimates. Robust standard errors, another interval method, different analysis sets or weighting could invalidate these extra bounds. A separate AI reading confirmed the algebraic extrema and the information bounds. No group death count should be substituted for the missing table.

Run `python -B check.py` to enumerate all splits, or add a receipt directory containing the two files from the source log to check the nine inputs against the article XML. Verify Tables 2–4, treatment and margin definitions, time origins, at-risk counts and the actual variance method independently. Ask for aggregate events and observation time by radiation timing and margin before interpreting any standardized results. AI work only.
