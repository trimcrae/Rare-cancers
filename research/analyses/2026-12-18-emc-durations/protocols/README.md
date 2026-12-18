---
id: DOC-EMC-DURATION-PROTOCOLS-20261218
title: What can be reproduced about the pazopanib response interval?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check the precision and meaning of published treatment responses against registry definitions.
scope: Three registry snapshots and selected publication results. Human review pending.
audience: [external reviewers, maintainers]
---

# How precise is the pazopanib estimate?

**Four of 22 evaluable patients responded.** The [2019 phase II abstract](https://pubmed.ncbi.nlm.nih.gov/31331701/) reports 18% with 95% limits of 1% and 36%. The [GEIS-32 registration](https://clinicaltrials.gov/study/NCT02066285) specifies exact 95% intervals for response. It does not identify which exact method. The [linked review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) reproduces both limits in the targeted therapy paragraph citing reference 111. The correct transmission of the published numbers is a useful control. It supplies no new estimate.

## Recalculation

| Underlying question | Result | Limit on interpretation |
|---|---|---|
| How many responded among those assessed? | 4/22 or 18.18%. Ordinary two-sided Clopper–Pearson limits 5.19% to 40.28%. | A fixed sample is a comparison assumption. |
| What if the one early death is counted as no response? | 4/23 or 17.39%, exact limits 4.95% to 38.78%. | This sensitivity uses the molecularly confirmed modified analysis set. It changes where the lower limit falls relative to 5%. |
| What if all starters are used? | 4/26 or 15.38%, exact limits 4.36% to 34.87%. | This further sensitivity includes everyone outside the primary analysis. |
| Could ordinary rounding alone reconcile the primary result? | No for the conventional exact and Wilson calculations. A Student t interval for a mean of zeros and ones gives 0.68% to 35.68%, rounding to the printed limits. | This last method is approximate. Numerical agreement cannot establish what was done. |

A stronger diagnostic uses a true response probability of 36.6%. With 22 independent patients, the probability of four or fewer responses is **5.308%**. If upper endpoints increase or stay constant as the count increases, an upper endpoint rounding to 36% at four would miss 36.6% for every one of those outcomes. This alone exceeds the 5% total error allowance. The printed interval therefore cannot give uniform 95% coverage under these ordinary fixed-size binomial assumptions. Different stopping rules, analysis populations, adjustments or reporting conventions require separate examination.

The registry's two-stage EMC rule continues with at least one response among nine and rejects with at least three among 24. Summing the joint probability of passing both gates gives 9.313% at the 5% null and 90.284% at 25%. Both meet the stated design targets. Four responses clear the numerical threshold. We cannot check the first nine or handling of the difference between 24 planned and 22 evaluated. A 95% interval and the trial's decision rule answer different questions.

[Calculations](intervals.csv) include illustrative two-stage limits. Rank early futility below all completions, then order completions by number of responses. Solve for probabilities giving a 2.5% chance of passing the first gate and reaching at least the observed count, and a 97.5% chance of passing and exceeding it. Holding the first gate and assuming a final 22 yields 5.34% to 41.43%. These are hypothetical comparisons. The actual analysis could use different ordering and missingness rules. Rounding uses unrounded results throughout.

## Why the companion papers matter

The registration's 96 enrollees reconcile with 26 EMC, 36 [malignant or dedifferentiated solitary fibrous tumors](https://pubmed.ncbi.nlm.nih.gov/30578023/) and 34 [typical solitary fibrous tumors](https://pubmed.ncbi.nlm.nih.gov/32066540/). The latter two Choi responses were 18/35 and 18/31. Both abstracts give 34% to 69%. Conventional exact limits round to that range for 18/35. For 18/31 they round to 39% to 75%. With a true probability of 70%, the chance of exactly 18/31 is 5.355%, already above 5%. A fixed deterministic interval using only the count cannot exclude 70% there and keep exact 95% coverage. Do not infer copying, pool diagnoses, or apply the registry's original 46-person design separately to those reports.

**Keep the uncertainty question open.** The registered text is a later snapshot. Obtain the full methods, final analysis plan and amendments, supplements and the text of the [linked correction](https://pubmed.ncbi.nlm.nih.gov/31579002/). The public index establishes the relationship only. Independent AI calculations agreed. This is a post hoc check, pending independent human review. It changes neither the response count nor evidence of benefit in a particular organ. The registry also requires duration and symptom improvement for clinical benefit. Simply adding 16 stable cases to four responders cannot establish that endpoint.

## Two mixed-cohort examples

- [Fruquintinib registration](https://clinicaltrials.gov/study/NCT06202599), [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11456709/) and [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC11456709.1/OS-16-2380-s001.docx). Registration followed completion. Main Table 1 lists measured target lesions in lung alone for 37, bone alone for six and both for 29. Table S6 groups these 72 as 14 on one drug and 58 on combinations. If the same patients are grouped by the same sites, even assigning all 14 to lung leaves **23 to 37 of 37** on combination. The earlier [regimen discrepancy](../../2026-12-18-emc-antigens/casecourses/checks.csv) matters. Using only the main total of 18 on one drug leaves **19 to 37**. A patient can have unmeasured disease elsewhere. Neither the treatment preference for isolated pulmonary spread nor the target-site table identifies the EMC patient's regimen, lesions or response.
- [TNT registration](https://clinicaltrials.gov/study/NCT03886311) and [report](https://pmc.ncbi.nlm.nih.gov/articles/PMC10206273/). The 40-person narrative, current estimated 200, 50 who received at least one drug, and 39 assessed for efficacy serve different purposes. No assignment of the one EMC patient to the last group is established. The [2018 doublet abstract](https://doi.org/10.1200/JCO.2018.36.15_suppl.e23568) predates the registered triplet. Keep the journal citation with the same title separate pending comparison.

See [checks](checks.csv), [coverage](coverage.csv) and [receipts](sources.json). The three full reviews apply only to the returned registry snapshots. Historical records, protocols, journal articles and individual data have their own limits. The receipts also include protocol versions supporting [the schedule comparison](../schedule/README.md). Reproduce with Python and SciPy using `python -B check.py`. Append the raw cache path to verify digests and source anchors. The t limits use the sample standard error of a binary mean, the square root of p(1−p)/(n−1) with p equal to the observed proportion.
