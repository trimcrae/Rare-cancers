---
id: DOC-EMC-RESPONSE-SIMON
title: "Checking the interim decision rule for EMC in GEIS-52"
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test whether the public cohort-specific rule matches its stated design targets.
scope: Deterministic two-stage binary rules, without patient outcome claims.
audience: [external reviewers, maintainers]
---

# Thirteen or fourteen of the first twenty?

**One outcome changes which rule meets the stated design targets.** The trial protocol describes a decision about whether to study the combination further. The actual interim count and analysis plan are missing from the public records we found. This calculation concerns the rule as written. It cannot establish what trial staff did or how effective the drugs are.

## Question and sources

The [GEIS-52 protocol and abstract audit](README.md) identified the full text in [CTIS](https://euclinicaltrials.eu/ctis-public-api/retrieve/2024-514776-40-00). The EMC paragraph in version 8, page 64, predates the 2025 outcome abstract. The English version 11 synopsis and the later files repeat the thresholds. Use the EMC-specific Simon paragraph rather than assuming the generic survival design applies across cohorts.

Under an ordinary Simon two-stage design, each eligible participant supplies a yes or no outcome at the landmark. Here success means alive and progression-free at six months. Assume independent outcomes with a common probability, complete classification, no early declaration of success, and a mandatory stop if the first stage falls short. No rule about how to classify incomplete follow-up is inferred.

## Reproduction

For the first *m* of *N*, call the interim success requirement *a* and the final requirement *b*. At each success probability *p*, sum the probability of exactly *i* successes in the first *m* times the probability of at least *b − i* successes among the remaining *N − m*, for every *i* from *a* through *m*. Both counts follow binomial distributions. Type I error is the chance of recommending further study at the unpromising rate (50%). Power is that chance at the promising rate (80%). The maximum acceptable error was 5% and the desired power at least 90%.

| Scenario | Continue with | Recommend further study with | Type I error | Power |
|---|---:|---:|---:|---:|
| Literal wording | ≥13/20 | ≥15/22 | 6.69% | 94.39% |
| Reconstructed minimax | ≥14/20 | ≥15/22 | 4.84% | 90.89% |
| Fixed 22, no interim decision | — | ≥15/22 | 6.69% | 94.39% |
| Fixed 23, hypothetical | — | ≥16/23 | 4.66% | 92.85% |

The arithmetic is particularly simple. A first stage with 12 successes or fewer can never reach 15 with only two people left. Stopping there saves enrollment but leaves every eventual positive decision possible. Requiring 14 eliminates exactly one additional passing path, **13 in the first 20 followed by two successes**. At 50% its probability is 77,520 divided by 2²², or 1.85 percentage points. This accounts for the entire change in type I error.

[Exact calculation](design.py) · [Full precision](design.csv) · [Independent implementation](../review/replay_design.py)

The minimax criterion first minimizes *N*, then expected enrollment at the unpromising rate. We checked every *N* from 2 to 22, every first-stage size from 1 through *N − 1*, every continuation minimum from zero through *m* and every final minimum from 1 through *N*. Only one of 33,649 parameter combinations satisfied both constraints. The search uses integer probability weights and exact fractions. It includes redundant rules, such as proceeding unconditionally. An output giving 13 as the **largest count at which to stop** would be consistent with the reconstructed rule. The protocol instead says “at least 13” to proceed. We cannot tell whether a convention for recording stopping boundaries accounts for the difference.

### Internal comparison

As a check after finding the discrepancy, we repeated the same calculation on [all six cohort paragraphs in version 8, pp. 63–65](cohorts.csv). Applying the printed inclusive thresholds reproduced the minimax solutions for cohorts 3–6, including the 12-month endpoint in cohort 5. These rules also appear in the later full file, PDF pp. 106–107. A uniform change to the meaning of “at least” would break these matches. Earlier cohort 1 also failed this check, with 83.3% power at its stated alternative. Its population and method changed in subsequent documents. We do not apply the old rule to the revised cohort. No inference about error rates across the whole trial follows from these per-cohort calculations.

## What the abstract leaves open

The [2025 abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) gives 16/23 and 77%. These are two separate issues.

1. **Counting successes.** If 16 of 23 were complete binary successes in enrollment order, any subset of 22 would contain at least 15. Any 20 would contain at least 13, possibly exactly 13. The final count would clear either final threshold if the study reached that stage. It cannot resolve the interim question. The last row in the table calculates a fixed-sample tail area under hypothetical conditions. It is inappropriate to report it as the trial’s p-value.
2. **Estimating survival.** For illustration, start with 23 at risk and suppose 16 are still observed and event-free at six months. One censor leaves 22 under observation, five events leave 17, and another censor leaves 16. Kaplan–Meier gives 17/22, or 77.3%. Of [128 possible exit orders](../note/bounds.csv) for seven exits before six months, 13 round to 77%, all with two censors. This assumes no delayed entry or event at the landmark. The abstract does not say that 16 equals that risk count or identify the estimator. Its 18-month median follow-up (reported as 8–29) does not establish when progression assessments stopped. This is a compatibility example only.

The [historical source](README.md) cited for chemotherapy also distinguishes a crude fraction from a survival estimate. The protocol refers to the 25% figure. Drilon reports Kaplan–Meier six-month PFS of 40%. No numerical derivation of the 50% null was established. The [separate Italian series](../benchmark/README.md) cannot supply that missing link by numerical coincidence.

### What would settle the issue

A dated statistical analysis plan or trial report could specify the interim stopping inequality, first-stage count, allocation of the additional evaluable participant, handling of early censoring for the binary endpoint and estimator for 77%. The generic protocol permits extra recruitment and distinguishes analysis populations. It defers interim details to a statistical analysis plan. There is no basis here to claim a protocol deviation, reverse a clinical finding, or select a treatment. Recheck these details when full cohort results appear.
