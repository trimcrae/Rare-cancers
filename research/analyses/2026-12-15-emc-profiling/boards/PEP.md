---
id: DOC-EMC-MASTER-PEP-REANALYSIS
title: Does the pazopanib score separate outcomes within the same diagnosis?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Reproduce the published association and test how much evidence remains within types of sarcoma.
scope: Exploratory reanalysis of the 62 training and 43 validation entries from the public MASTER supplement.
audience: [external reviewers, maintainers]
---

# Does the pazopanib score separate outcomes within the same diagnosis?

**The published comparison across sarcomas reproduces. The validation data give little information about the same comparison within a diagnosis.** Of the 43 people in the validation group, six scored zero and five scored three. Only synovial sarcoma has anyone at both extremes, with one at zero and two at three. No row names extraskeletal myxoid chondrosarcoma (EMC). A prospective study intended for EMC would need its own diagnostic confirmation, a fixed scoring rule, pretreatment samples and a comparison that can distinguish drug benefit from baseline differences in prognosis.

This updates the [earlier access note](../../2026-12-13-emc-response/sarcoma/sarcoma-review.md). The [Heilig et al. abstract](https://pubmed.ncbi.nlm.nih.gov/35763870/) describes the pazopanib efficacy predictor (PEP), a three-gene score. The publisher provides [tables](https://ars.els-cdn.com/content/image/1-s2.0-S0959804922003045-mmc1.pdf), [figures](https://ars.els-cdn.com/content/image/1-s2.0-S0959804922003045-mmc2.pdf) and [supplementary methods](https://ars.els-cdn.com/content/image/1-s2.0-S0959804922003045-mmc3.docx). These supply individual treated-group outcomes and three expression measurements but leave other patient data unresolved. The main publisher text was inaccessible here. All analyses below use published values and explicitly stated reconstruction assumptions.

## What the public numbers establish

- **Treatment and diagnosis.** Table S7 (PDF pp. 7–10) gives 105 distinct IDs. Only SARC102 has an explicit chondrosarcoma label. Its subtype is unspecified. Tables S8–S10 pair that ID with “CS” and pretreatment sampling. The sequencing quality tables also label SARC08 and SARC30 as CS with post-treatment samples. Neither has a score in S7. The codes cannot establish EMC. There is no public key here joining these IDs to the [earlier board workbook](README.md). No lung measurements or pretreatment growth rates are given in S7.
- **Score.** Count one point for KDR above 30.505504, NTRK3 above 0.9439745 and IGF1R below 11.836481. These are training medians in the printed expression scale. There are no ties at these cutoffs. The reconstruction matches **all 105 scores**, including all 43 validation scores without re-estimating the cutoffs. The medians demonstrate reproducibility on this dataset. Other cutoffs between observations may give the same assignments.
- **Endpoint.** Progression-free survival (PFS) records time until progression or death or the end of observation. We use the printed time values, with 1 in “PFS censor” interpreted as event and 0 as censored. This convention recovers the published comparisons. Reading 1 as censored would leave no events in training. The table header gives no time unit. Overall survival (OS) and response of individual lung lesions are different endpoints.

| Score | Training, events / people | Validation, events / people |
|---|---:|---:|
| 0 | 9/9 | 5/6 |
| 1 or 2 | 43/43 | 27/32 |
| 3 | 10/10 | 5/5 |

These counts check the inputs. The comparison uses **when** events occurred and who remained under observation. The ordinary three-group log-rank test gives p=0.000052 in training and **p=0.0196** in validation. The abstract gives p<0.0001 and p=0.02. The authors selected the genes in the training data. That makes validation the more useful place to ask how much the mixture of diagnoses matters.

## Changing the comparison

We compared the same three published score groups in the validation cohort. Only six diagnosis labels contain more than one score group. They contribute 33 of 43 people. The remaining ten cannot compare score groups within their recorded diagnosis.

| Printed diagnosis, with wrapped words joined | Zero | One or two | Three |
|---|---:|---:|---:|
| Desmoplastic small round cell tumor | 0 | 3 | 1 |
| Leiomyosarcoma | 2 | 7 | 0 |
| Not otherwise specified | 0 | 6 | 1 |
| Rhabdomyosarcoma | 2 | 2 | 0 |
| Synovial sarcoma | 1 | 3 | 2 |
| Solitary fibrous tumor | 0 | 2 | 1 |

The stratified log-rank test compares people at risk within each diagnosis and then adds the results. It gives χ²=1.196 with two degrees of freedom, p=0.550. In an exact check, **631,928 of 1,088,640 possible assignments (58.0%)** gave a statistic at least this large after shuffling the three groups only among people with the same diagnosis. Omitting the broad “Not otherwise specified” label leaves 26 informative people and gives 86,218/155,520 (55.4%).

The results leave both disease mix and low power as explanations. Stratifying removes comparisons and changes the question. A difference between p-values is not a test for confounding. The data cannot establish that the score lacks value or that sarcoma subtype explains the published association.

## Sensitivity and uncertainty

- **Sparse groups.** Recomputing the ordinary pooled log-rank statistic after 100,000 random reassignments of group labels gives p≈0.044 across everyone and p≈0.071 when reassignments must respect diagnosis. The latter still compares risk sets across diagnoses. It differs from the fully stratified analysis above. Approximate Monte Carlo standard errors are 0.0007 and 0.0008, respectively.
- **Alternative variance.** With fixed permutation covariance for log-rank scores, the corresponding unstratified unrestricted randomization gives p≈0.168. Exact within-diagnosis testing with stratified scores gives 748,581/1,088,640 (68.8%). The pooled result is sensitive to the choice of statistic in this small sample. The permutation calculations assume exchangeability of observed follow-up, including censoring, under the null within the chosen groups. These observational data cannot guarantee that assumption.
- **Two times need checking.** Table S7, p. 10, prints PFS and OS as 3.04 and 1.79 for SARC150 and 4.30 and 3.01 for SARC152. Both have OS flag 0. Earlier administrative censoring or different time origins may explain the ordering. Neither row establishes a death before progression. Both belong to the five-person top group. Removing these two as a stress test gives ordinary pooled p=0.0219 and stratified exact p=0.363, with just 22 informative people. Separately removing each person in turn gives pooled ordinary p-values from 0.0103 to 0.0465.
- **Scope.** No comparison here uses outcomes from an untreated group. The authors also describe two comparator cohorts. Their reported lack of association elsewhere cannot by itself show that this marker predicts differential benefit. Testing that question would require comparable treatment groups and a treatment-by-score interaction. The full model specification, treatment lines, missing-data handling, genetic subtypes and case overlap need verification.

## Separate interval check

A Cox model on the three above-median indicators in training, using Efron ties and ordinary two-sided log-Wald intervals, reproduces the final Table S4 estimates, intervals and p-values to the displayed precision. The single-gene IGF1R model gives 1.92 (1.13–3.28), p=0.016. Table S3 prints 1.92 (**1.013**–3.28), p=0.016. In [all 40 single-gene rows](univariate.csv), only IGF1R, LTK and NTRK1 fail a log-symmetry check after allowing endpoint and estimate rounding. We checked whether the squared estimate could equal the product of the endpoints. Only IGF1R among these three has individual expression values in S7. Confirm the interval method and original model output before calling these reporting errors. This does not change the reproduced score or supply a diagnosis-specific effect.

## Reproduction

[Scores and outcomes](scores.csv) · [analysis code](check.py) · [source receipts](sources.json) · [dated analysis decisions](plan.txt). The stratified statistic sums observed minus expected event counts and their usual finite-risk-set covariance over diagnosis strata before taking the two-dimensional quadratic form for scores 0 and 3. In the fixed-covariance check each person contributes their event flag less the sum of events divided by people at risk through their follow-up time, within diagnosis for the stratified calculation. Covariance under random assignment equals the sum over strata of squared score norms times sample covariance of the two group indicators. Exact tests include ties. The simulated checks use seed 121526 and add one to both numerator and denominator.

This was a post hoc AI-assisted reanalysis. Separate AI calculations reproduced the pooled and stratified ordinary statistics and the stratified fixed-covariance count. Independent human review remains pending. Do not apply the score to EMC clinical decisions. Next verify the time origins and interval calculations in the full report and seek explicit diagnosis and response labels for the three CS entries.
