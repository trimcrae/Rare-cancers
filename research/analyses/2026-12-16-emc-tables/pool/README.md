---
id: DOC-EMC-TABLES-POOL-20261216
title: Why the same response review can report 30% and 33%
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Recheck the effect of an apparent unit error and inconsistent response denominators.
scope: The eight trials shown in Figure 3 of Dias e Silva et al. and their published sensitivity analyses.
audience: [external reviewers, maintainers]
---

# Why the same review can report 30% and 33%

**Keep the two mixed-sarcoma summaries separate.** The [2025 meta-analysis](https://doi.org/10.1093/oncolo/oyaf337) gives a 33% objective response rate in its abstract and discussion, and 30% in Results and Figure 3. Both estimates and their different uncertainty intervals can be reproduced from exactly the same eight sets of counts. A reader should ask which analysis was intended. Neither percentage describes EMC alone.

## Is the suspect table entry responsible?

The [original trial](https://doi.org/10.1136/jitc-2020-001561) reports 11.7 months of median progression-free survival in responders. The later review prints those numbers in a column for percentage responding. Its [actual forest plot](https://pmc.ncbi.nlm.nih.gov/articles/PMC12578506/figure/oyaf337-F3/) gives 6/50 for that trial. This equals 12% and does not require 11.7 as an input. The review's row denominator still needs explanation. See [direct source comparisons, versions and correction searches](../response/README.md).

With the other seven rows unchanged, using 6/46 for the original phase II central response assessment moves the modeled 29.60% to 29.85%. Counting all 52 entrants and implicitly treating the missing assessments as nonresponse gives 29.48%. These are one-row sensitivity tests. The denominator difference alone does not explain a gap of three percentage points. We have no basis for attributing the summary discrepancy to the units error.

## Reconstruction

Three AI readers extracted or checked [the eight plotted pairs](../response/forest.csv). Figure 3, page 5, totals 87 responses among 325 assessments. The individual proportions and exact binomial intervals agree after rounding. Keep the 332 participants mentioned in the abstract separate from the plotted denominator. A simple 87/325 would weight the trials differently.

| Analysis of the same eight fractions | Estimate | 95% interval | Comparison |
|---|---:|---:|---|
| DerSimonian–Laird on proportions | 33.12% | 17.17–49.07% | Rounds to abstract and discussion |
| DerSimonian–Laird on log odds | 30.05% | 15.46–50.23% | Upper limit rounds to 50%, variance differs from plot |
| Binomial logit mixed model, adaptive quadrature | 29.60% | 14.52–51.00% | Rounds to Figure 3 and Results |

The methods on pages 2–3 state DerSimonian–Laird throughout. Figure 3 labels a generalized linear mixed model (GLMM). These methods assign different weights and model differences between trials on different scales. The first reconstruction uses inverse variances based on each observed proportion and a moment estimate of between-study variance. The third integrates a normally distributed random intercept per study, then back-transforms the fitted intercept. The intervals use normal approximations on each fitting scale. Rounding in the table above is for display only.

The mixed model reproduces the plot's between-study variance (1.5325). The usual inverse-variance log-odds heterogeneity statistic gives Q = 61.34, I² = 88.6% as plotted. [All eight leave-one-out analyses](omissions.csv) match the estimates, interval endpoints and I² in [supplementary Figure S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12578506.1/oyaf337_supplementary_data.pdf) at printed precision. Four variance estimates differ in the last digit or two, all absolute differences below 0.00015. Omitting Broto gives 33% but with 16–57%, which fails to explain the abstract's interval.

**A limit on the reconstruction.** I² with raw fractions is 93.59% (93.6% to one decimal), versus 93.5% in the discussion. An exploratory second implementation shows that using proportions rounded to two decimals or using 46 for the first denominator can each produce 93.5% and the same rounded abstract interval. None of these matches identifies the authors' actual workflow. The trial populations vary widely. There is no new clinical effectiveness estimate here.

## Reproduce or challenge

Read the [plan](plan.txt), [source receipts](sources.json), [fits](fits.csv) and [tests](checks.csv). The first AI implementation, `python -B check.py`, uses 31 and 51 adaptive Gauss–Hermite nodes, a separate one-node approximation and finite differences for observed information. Pass a folder containing the two recorded files named paper and supp to verify the hashes. An independent AI implementation, `python -B crosscheck.py`, uses numerical integration and score equations. It also checks the plotted intervals. Both use NumPy and SciPy. Human review should transcribe Figure 3 and S3 afresh, reconcile all eight trial populations, and inspect available analysis code or archived model output before choosing a preferred summary. No linked correction was identified in the checks in the response packet.
