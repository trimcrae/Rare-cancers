---
id: DOC-EMC-PAZOPANIB-REGRESSION-CHECK
title: Can the published toxicity count reproduce the regression table?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test the consistency of the reported denominators, labels and uncertainty intervals.
scope: Conditional reanalysis of aggregate data in the 2022 mixed soft-tissue sarcoma cohort from Paris.
audience: [external reviewers, maintainers]
---

# Can the published toxicity count reproduce the regression table?

**Keep 39 patients as the published count and request the actual model totals before reusing the estimates.** [Minot-This et al., §3.5](https://pmc.ncbi.nlm.nih.gov/articles/PMC9231369/) report 54 occurrences of side effects severe enough to limit dosing in 39 of 95 people over the first three months. More than one event per person is possible. The binary comparisons in Table 4 are hard to reconcile with 39 people under the conventional statistical model. This concerns a mixed sarcoma population. No diagnosis-specific toxicity rate or dosing advice follows.

## Reconstructing the safety comparisons

For each of eight unadjusted binary comparisons, we enumerated positive integer tables up to 95 people. Assume one record per patient, logistic regression with an intercept, no weights, an ordinary two-sided 95% Wald interval on the log scale and nearest rounding at the precision shown. We tested odds ratios and interval endpoints, setting aside the BMI lower limit and both albumin limits for the reasons below. No p-value was used to select counts. The six fully legible, unflagged contrasts alone give the same two common solutions. These operations use the published aggregate values only.

* Only 95 people with **41 or 54** positives fit all the comparisons with the same total and event count. Swapping both the group and outcome labels preserves an odds ratio and its interval. The 54-positive solution reverses the group sizes relative to Table 1 for sex, dose, performance status and other factors. A numerical match to 54 occurrences does not establish their use as 54 people.
* The 41-positive reconstruction below is closer to the stated group sizes. Even this solution conflicts with two sizes. The arm for albumin uses the Table 1 size to resolve three candidates. Seven two-sided p-values round as printed, but the sex comparison gives 0.63452 versus 0.64. The grading of side effects, time window, availability of measurements, alternative intervals and actual model coding need confirmation.
* These are independent possible margins. No joint records, adjusted model or corrected incidence can be recovered. The 41 in this reconstruction and the 41 possible progression events in [Table 2](../minot/README.md) describe separate questions.

| First group in Table 4 | Table 1 size | Possible affected / group size | 95% interval computed |
|---|---:|---:|---:|
| Women | 46 | 21/46 | 0.54–2.75 |
| Age ≥70 | 12 | 7/13 | 0.51–5.34 |
| Initial dose below 800 mg | 41 | 15/41 | 0.27–1.42 |
| Performance status ≥2 | 24 | 15/24 | 1.11–7.51 |
| BMI >25 | 45 at ≥25 | 25/45 | 1.15–6.13 |
| Albumin ≥35 | 81 | 36/81 | 0.44–4.68 |
| Neutrophil to lymphocyte ratio ≥3.5 | 40 | 18/40 | 0.50–2.59 |
| SGOT or SGPT >40 | 17 | 8/16 | 0.47–4.09 |

[PDF pp. 7–8](https://pmc-oa-opendata.s3.amazonaws.com/PMC9231369.1/PMC9231369.1.pdf#page=7) and XML agree. The printed albumin interval reads “0.444.68”. The BMI lower limit reads 1.5 and the upper 6.13. The computed lower limit 1.15 is a possible explanation for the discrepancy. Treat it as a hypothesis.

## Which intervals are too narrow for a two-group comparison?

We checked all 55 coefficients across Tables 2–4. Four use a continuous scale. The damaged albumin interval is unreadable. Of the other 50, two fail a conservative width check even if each endpoint moves half a printed unit outward. Passing this necessary condition cannot validate a model.

For a binary covariate each death in an ordinary model-based Cox analysis contributes at most 1/4 to the information, the maximum variance of a binary variable in a weighted risk set. This applies with Breslow or Efron ties. With at most 95 deaths the log hazard ratio standard error is at least 2/√95. For logistic regression, each observation has weight at most 1/4. After accounting for the intercept the weighted sum of squared deviations for a binary predictor is at most 95/16. The corresponding standard error is at least 4/√95. Adjustment for other covariates cannot improve these bounds. Fewer observations tighten them. Weighted, penalized, alternative-variance and non-Wald analyses need separate checks.

- **Age and survival, Table 3.** The minimum upper-to-lower ratio is exp(2 × 1.96 × 2/√95) ≈ 2.24. The printed 0.99–1.02 reaches at most 1.025/0.985 ≈ 1.04. The label ≥70 versus <70 needs checking. A continuous-age coefficient could produce the row. For example, 0.0054 with standard error 0.00975 yields 1.01, 0.99–1.02 and p=0.58 after rounding. This example cannot identify the unit actually fitted.
- **BMI and toxicity, Table 4.** The minimum ratio is about 5.00. Even 6.135/1.45 gives only 4.23.

## Does the three-person gap explain away the exposure result?

No, under a specific sensitivity test. Fixing Figure 3's starting groups at 40 and 52, only 24/40 versus 17/52 reproduces Table 2's crude day-15 result including the p-value. Figure 3 concerns overall survival, so applying its groups to the three-month outcome is an assumption. If those 92 observations stay fixed and three additional patients each occupy one of the four cells, **all 20 allocations** give crude odds ratios from 2.59 to 3.47 for the lower level group, with event proportions differing by 23.1 to 30.1 percentage points. A three-person omission alone would not reverse this association. The calculation cannot address other definitions, selection for surviving to sampling, confounding, time-varying exposure or the adjusted model. This outcome allows progression or death, without measuring lung shrinkage.

A separate comparison deserves checking. If §3.2 gives raw means and sample standard deviations for 54 and 41 independent patients (31.5 ± 15.1 and 28.5 ± 12.4 mg/L), the two-sided Student test in §2.5 gives p=0.304 and Welch gives 0.291. Figure 2 and the text show 0.03. Even allowing rounding, the difference is at most 3.1 and either standard error is at least 12.35 × √(4/95), giving a two-sided p above 0.22 for any split. The meaning of ±, the scale tested and the actual test need verification. This is the **starting dose versus concentration** comparison. It is separate from **concentration versus outcome**.

Run `python -B check.py` with SciPy for [all coefficients](coefficients.csv) and the sensitivity calculations. Supply a cache directory with the [two originals](sources.json) to verify their hashes and re-extract the table entries. Figure 3 counts require visual review. This was a post hoc AI check. A human reviewer should first verify Tables 1–4 and Figures 2–3, then seek the number of people, events and coding in each fitted model, including how exact cutoff values were handled.
