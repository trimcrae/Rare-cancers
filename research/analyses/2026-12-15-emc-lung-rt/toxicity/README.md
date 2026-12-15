---
id: DOC-EMC-SINGH-TOXICITY-CHECK
title: Can rounding explain the two upper limits in the lung radiation review?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test whether a specified statistical method could reproduce the conflicting severe toxicity intervals.
scope: Conditional arithmetic for a mixed-sarcoma review. Individual treatment risk remains unknown.
audience: [external reviewers, maintainers]
---

# Why the upper limit needs clarification

[Singh et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/) report an estimated frequency of severe side effects of 0.1%. Their abstract gives a 95% interval extending to **0.5%**. The Results and [Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/#F3) give an upper limit of **0.1%**. That difference matters to a reader asking how uncertain the estimate is.

**Ordinary rounding alone cannot explain the narrower interval under the model tested below.** A constructed example can reproduce the wider interval. The authors describe a weighted random effects analysis using DerSimonian and Laird. Their exact inputs, treatment of zero events, transformation and interval method are unresolved. We cannot identify the right interval from this exercise.

## A check that does not require guessing the extra study's size

Assume that each row uses a patient proportion p, patient count n, and variance p(1 − p)/n. Assume inverse variance weighting with a nonnegative between-study variance and a normal 95% interval using 1.96 times the standard error. Use positive working rates for displayed zeros. These are model assumptions. The bound also assumes that the row denominators sum to the 533 patients in the text.

1. The largest study estimate shown is 0.04. Rounding to the nearest hundredth puts every underlying proportion below 0.05.
2. Each weight w is at most n/[p(1 − p)]. Therefore w × p is at most n/0.95. Adding across the rows, the pooled estimate times the total weight is at most 533/0.95.
3. A pooled estimate displayed as 0.001 to three decimal places must be at least 0.0005. Its standard error, the inverse square root of the total weight, must then be at least √(0.0005 × 0.95 / 533).
4. Even this minimum gives an upper endpoint of at least 0.002350, or **0.235%**. A displayed upper endpoint of 0.001 would require a value no greater than 0.0015. Substituting the smaller 512 treatment subtotal makes the bound stronger.

Adjusted denominators, transformed rates, different weights or other interval methods can invalidate this calculation. The review's denominators also require separate checking. See the [source audit](../us/README.md) and [transcribed rows](../us/table.csv).

## How zero handling can change the calculation

The [program](check.py) uses the patient counts in [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/#T1) with the printed treated subgroup for Dhakal. It calculates the heterogeneity statistic Q, the DerSimonian–Laird variance and the resulting weights. Each scenario gives zero fitted between-study variance. The examples are arithmetic checks on mixed studies. They provide no revised patient risk and no EMC-specific estimate.

| Scenario | Working rate assigned to displayed zeros | Calculated mean | Upper endpoint |
|---|---:|---:|---:|
| 13 known rows, positive rates as printed | 0.05% | 0.072% | 0.302% |
| Same rows | 0.10% | 0.142% | 0.467% |
| Same rows | 0.20% | 0.279% | 0.734% |
| Same rows, alternative correction | 0.5/(n + 1) as a proportion | 1.178% | 2.110% |
| 13 rows, one event each for Lee, Soyfer and Lindsay only | 0.10% | 0.125% | 0.431% |
| 14 rows, positive rates as printed, hypothetical extra count | 0.10% | 0.140% | 0.455% |

The three-event scenario uses Table 1's explicit grade 3 entries, treating all others as zeros for this test only. The table does not uniformly document every severe event type. The alternative correction changes the working rates only, keeping the same n in the variance. These deliberately different scenarios illustrate sensitivity. They are not all compatible with the printed study intervals.

### One way to match the printed study intervals and abstract

The 14th row labeled Gutkin 2022 has no matching Table 1 count. Assigning the entire difference of 533 − 512 = 21 to that row is an **unverified hypothetical**. It tests whether a numerical explanation exists. It does not identify the study or establish 21 additional patients.

Using the displayed positive rates literally gives Q = 3.670 and a heterogeneity p-value of 0.9942. For a second check we deliberately chose rates inside the published rounding ranges after examining the plot. In proportions, take Lee 0.027, Soyfer 0.042, Lindsay 0.019 and Asha 0.020, with all ten remaining rows at 0.001. All 14 individual points and upper limits round to those in the plot if negative lower limits are clipped to zero. This gives Q = 3.548, a heterogeneity p-value of 0.9951, a mean of 0.1394% and an upper endpoint of 0.4552%. The last two round to the abstract's 0.1% and 0.5%. The ten rows printed as zero receive 98.2% of the weight in this example.

The constructed rates are continuous values. They cannot be interpreted as recovered integer counts. In particular, one event in 22 for Soyfer would round to 0.05, while Figure 3 shows 0.04. Reproducing selected rounded outputs cannot establish the authors' calculation.

[Exploratory question](plan.txt) · Run `python -B check.py` offline with the sibling US analysis present. Figure endpoints were transcribed visually by AI. No human review has occurred. The next decisive evidence is the list of studies with event counts and denominators, any zero correction, the statistical command and unrounded output. Until then keep this as a request for clarification and leave the clinical letter unchanged.
