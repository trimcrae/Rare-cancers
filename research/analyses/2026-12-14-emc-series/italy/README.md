---
id: DOC-EMC-ITALY-JOINT
title: How much follow-up could support the ten-year lung-only survival figure?
kind: memo
date: 2026-12-14
last_verified: 2026-12-14
status: live
audience: [external reviewers, maintainers]
scope: Sensitivity analysis of Figure 4 in Chiusole et al. and three survival medians.
purpose: Test the compatibility of published summaries and the strength of evidence behind the plotted plateau.
---

# How many people could still be under observation at ten years?

**The reported 70% is consistent with the graph.** In one interpretation of [Chiusole et al., Figure 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC7308468.1/fonc-10-00828-g0004.jpg), as few as three or four people with disease confined to the lungs could still be under observation at ten years. These are possibilities under explicit assumptions. The paper does not print the actual count. A person whose last visit was six years after the starting date contributes information through that visit. Their later survival is unknown.

[Results, PDF p. 4 and Discussion, pp. 5–6](https://pmc-oa-opendata.s3.amazonaws.com/PMC7308468.1/PMC7308468.1.pdf) report a median of 76 months in metastatic disease, no median reached for lung alone, 73 months for lung plus other sites and 62 months elsewhere only. The three curves have P = 0.137. Table 4 is labeled univariate and uses no metastases as reference. It cannot by itself verify the adjusted comparison mentioned in the Discussion. The paper lists survival from diagnosis, detection of metastasis or chemotherapy initiation without clearly assigning a clock to Figure 4. Site classification over time is also unclear. These data cannot establish a survival advantage from treatment or a prognosis starting at lung spread.

## What the plateau can mean

The [earlier analysis](../../2026-12-13-emc-trials/italy/README.md) found a minimum starting split of 10, 12 and 4 under a standard unweighted Kaplan–Meier model with no late entry. The series reports 26 people with metastases. Under this split the lung-only curve falls after two deaths and then one, reaching 7/10. It stays flat because no further deaths are plotted in that group. Seven people leave observation at four later marks. One to four could leave at year six, leaving **three to six** at year ten on the graph alone. The conditional 95% interval for survival, using Greenwood variance on the log-log scale with sum 3/(10 × 7), is about **33% to 89%**. This is our calculation assuming independent censoring. It omits uncertainty about the reconstruction and is particularly approximate in a small group.

The blue mark at time zero is unexplained. If it represents one additional early withdrawal before any deaths, 27 people would be needed. The subsequent risk sets and survival calculations would be unchanged in that scenario. The reported totals and the competing counts of 22 or 23 people with any lung involvement remain unresolved.

## Can the medians and the reported P value coexist?

Yes, if the display summarizes times within years. This extends the [prior timing test](../../2026-12-13-emc-trials/italy/results.json) by imposing the medians jointly. We rechecked the plot against the [original image](https://pmc-oa-opendata.s3.amazonaws.com/PMC7308468.1/fonc-10-00828-g0004.jpg). Assume the same cohort and clock throughout, integer months displayed to the nearest year with half years rounded up, exactly the stated monthly medians, and an ordinary three-group log-rank test. Use the midpoint of a flat stretch at exactly 50% per [one contemporary R implementation, minmin](https://github.com/cran/survival/blob/3.1-8/R/print.survfit.R#L112-L123). The actual software choices are unknown.

| Allowed event order within years | Patterns tested | P rounds to 0.137 | Also fit all medians | Lung-only still followed at year ten in joint fits |
|---|---:|---:|---:|---|
| Distinct times | 3,780 | 17 | 4 | 4 in all four |
| Allow ties, including distinct times | 2,112,000 | 17,504 | 480 | 3 in 32 patterns, 4 in 448 |

These counts are feasibility checks. The patterns have no assigned probabilities. Neither the size of the fitting subset nor the number of solutions for a particular count identifies what actually happened.

- Retain the previous deaths and withdrawals by group and year. For all 20 ways to allocate seven lung withdrawals over years 6, 12, 14 and 20 with at least one at each, vary event order and ties within years 1, 2, 4 and 6. Keep mixed withdrawals after or simultaneous with their group's deaths that year. At ties count deaths before withdrawals. Later groups of withdrawals without intervening deaths can be collapsed.
- In the mixed group, survival first falls below half at the second of three year-six deaths, which can share a time with another death. Require that step at month 73. In the other-only group the second death takes survival to half. Its time and the third death time must sum to 124, allowing months 35–41 and 83–89 respectively. The lung-only curve stays above half.
- Test all ordered assignments of months 66–77 to the distinct year-six times for the pooled median of 76. Allow for the pooled curve first reaching exactly half and use the next death to evaluate the midpoint. A synthetic example in [check.py](check.py) uses months 37 and 87 for the other-only plateau boundaries and 72, 73 and 76 for the three mixed deaths. It yields P = 0.137191. These times are invented to test compatibility.

Run `python -B check.py` offline. Supply a directory of files named by [receipt keys](sources.json) to verify the four source hashes. [Analysis question](plan.txt). A second AI calculation with a different enumeration reproduced the counts. No independent human review has occurred. Other clocks, rounding, event assignments or analysis sets can change the results. Obtain the original risk table, time origin and site assignment rule before using the ten-year estimate in a clinical summary.
