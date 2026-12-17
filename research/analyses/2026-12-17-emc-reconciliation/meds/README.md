---
id: DOC-EMC-RECONCILIATION-MEDS-20261217
title: Which treatment and follow-up estimates can the public evidence support?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Test response, survival, pathology and safety denominators and resolve competing readings in six previously partial reports.
scope: Six public reports with primary EMC data, disputed disease attribution or substantive secondary EMC claims.
audience: [maintainers, external reviewers]
---

# Four early times challenge a reported median

[Jones et al., Tables 1–2 and Efficacy](https://pmc.ncbi.nlm.nih.gov/articles/PMC5574947/) describe eight patients with conventional or clear cell chondrosarcoma. The **22.6 months** quoted for progression-free survival (PFS) excludes both rare extraskeletal diagnoses. The earlier [exposure review](../../2026-12-16-emc-recurrence/exposure/README.md) explained why neither plot for the entire series can establish that subgroup median. Here the subgroup table itself supplies a test.

| Table 2 values in the eight, months | What they can tell us |
|---|---|
| 1, 2, 5, 8, 23 | If the unprefixed times are events measured from the same starting point, four events have occurred by the displayed eight months. |
| >6, >6, >13 | Each is a lower bound. Earlier censoring could only lower survival after the fourth event. |

With ordinary equally weighted Kaplan–Meier estimation, survival after four such events can be at most 4/8. The first time survival reaches or falls below half would be at or before the fourth event. Rounding those times to whole months cannot bridge the gap to 22.6. **There is no defensible replacement median yet.** For example, treating the eight-month observation as censored instead and using the three lower bounds as approximate censor times permits a first crossing near 23. That sensitivity example retains earlier observation time. The table labels time to progression, the graph labels time on treatment, and event indicators and time origins are missing. Check the combination row, which overlaps Katz, before adjudicating. Both rare rows have lung disease and stable disease overall. Lung lesions were never measured separately in these tables.

A suspected miscitation also fell away. [Italiano et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3811906/) give 6.5 as the upper confidence limit in their abstract and whole-population table and 6.4 in the PFS paragraph. Jones reproduces that paragraph. Six unknown subtypes in Italiano Table 1 also reconcile the apparent gap in the 180 cases. The comparative 4.7-month median comes from a separate historical cohort.

## Why two TrObs comparisons need their own denominators

[Palmerini et al., Table 3 and Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9780071/) give two useful controls. We tried to recover the six-month percentages **and both interval endpoints** for each group. The age and treatment-history pairs fit 34 people. Surgery status and prior radiation fit 32 each under the same assumptions. Those may be different subsets. Neither comparison identifies an EMC-specific effect.

| Group order as published | Estimated starting group sizes | Failures by six months | Group with the single earlier censor and number of prior failures in that group |
|---|---|---|---|
| Age ≤60, >60 | 25, 9 | 17, 4 | Second after 2 |
| Prior lines one, more | 22, 12 | 13, 8 | Second after 4 |
| Non-surgically free, surgically free | 11, 21 | 9, 11 | Second after 6 |
| No prior radiotherapy, prior radiotherapy | 22, 10 | 13, 7 | First after 7 |

This is a conditional reconstruction. Assume no delayed entry, no event exactly at the six-month boundary, 34 at baseline and 12 at six months. With zero censors survival would be 12/34. With two or more censors survival would be at least 12/32, even if censored first. Only one censor permits 36.9% and this fits after 11 events. The [earlier graph reconstruction](../../2026-12-16-emc-survival/posthoc/README.md) gives the same result. We used Greenwood variance with complementary log-log limits, two-sided 95%, treating percentages printed without decimals as ending in .0. We enumerated all splits compatible with baseline counts and 21 early failures, then allowed missing covariates. Each pair fit only the sizes above with one early censor retained. A pair omitting that censor would have no censor and cannot fit the noninteger estimates under these constraints.

Other interval methods, rounding, missingness, data versions or an inaccurate graph could change the reconstruction. The pooled upper limit itself differs by one percentage point under this method. Report the original univariate tests, avoid claiming an effect and request the analysis sizes and interval method. The response groups are defined during follow-up, so the three-group P value of .0002 cannot be assigned to responders alone versus progression (.0027).

## Safety and attribution

[Agarwal and Mangla](https://www.spandidos-publications.com/10.3892/mco.2024.2734) call the tumor EMC in the Introduction. As the [earlier exposure check](../../2026-12-15-emc-drug/exposure/README.md) noted, the biopsy is unclassified and subsequent pathology does not resolve subtype. Keep the report in the review of claims. Do not count it as a confirmed EMC response.

* Table I day 28 supports a grade 3 ALT increase under the [CTCAE v5 investigations criteria](https://dctd.cancer.gov/research/ctep-trials/for-sites/adverse-events/ctcae-v5-5x7.pdf). AST falls in grade 2. The approximate fivefold comparison uses upper limits of normal. Both ratios to baseline exceed ten. This external grading check does not establish the cause or a separate clinical liver injury grade.
* Figure 1 and Table I appear one week apart on the second laboratory pair. The last high sample after stopping medication was on day 35 and the first tabulated normal one on day 49. The intervening normal date may be unreported. The reported two-year postoperative observation also appears rounded at best. Even assuming immediate treatment at the start of February 2022, two weeks to radiation, five weeks of radiation and four more to surgery precede a second anniversary in April 2024. The online article appeared in March 2024.
* The restart was at a lower dose with altered supplement exposure. The authors explicitly propose a hypothesis. [Related phase II evidence](https://pubmed.ncbi.nlm.nih.gov/34554030/) documents liver enzyme elevations during combined therapy, and [phase I pharmacology](https://pubmed.ncbi.nlm.nih.gov/19509175/) cannot exclude individual dose effects. A later [AI evaluation, Methods, refs 32–51](https://pubmed.ncbi.nlm.nih.gov/41226960/) describes the cause as diagnosed in each case. This group wording is stronger than the source. It cannot tell us how any model scored on this case.

## Three linked reports

* [Sugita et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4828789/) support 95% among 66 informative retained cases. The denominator excludes three reclassifications and seven unreadable results. Yield is 63/73 after review or 63/76 among site diagnoses. One of two EMC cases was positive. The written first-reading categories leave exactly half uncovered, with no evidence of a resulting case change. This shares the [Japanese trial](../../2026-12-16-emc-recurrence/trial/README.md) cohort.
* [Verma et al., Table 2 and Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8460345/) support the four-month median visually. Even granting benefit to every unassessed patient, response plus stabilization reaches at most 14/20 against 80% in Discussion. The [earlier trabectedin check](../../2026-12-16-emc-safety/trab/README.md) covers the grade ambiguity and the pooled external comparison. The local long-treated chondrosarcoma was mesenchymal.
* [Subbiah et al., Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5130597/) and the [later trial, Tables 2 and 4 and reference 43](https://pubmed.ncbi.nlm.nih.gov/33994796/) probably describe the same gastrointestinal tumor. The regimen, dose, fusion, bowel origin and trial match. Over two years of clinical benefit and a reported 1.5 years of partial response can coexist with 207 weeks on treatment. Local interventions complicate attribution. The trial Methods and Table 4 differ on the RECIST version. Keep the [sunitinib counting and fusion problems](../../2026-12-17-emc-transfer/meeting/README.md) separate from this clinical course.

## Reproduction and limits

[Checks](checks.csv), [coverage](coverage.csv), [linked passages](passages.csv), [plan](plan.txt) and [receipts](sources.json) cover AI review only. Human verification is pending. Shared roots include jones-22 and verma-benefit. The additional TrObs stratification test concerns the same analysis as posthoc-19. Repeated wording and compatible alternatives are not independent errors.

Five PMC PDFs and the public Subbiah author manuscript with all three figures were available. PMC file listings and article links yielded no distinct supplementary result files for these versions. The TrObs parent supplement was examined separately. PubMed linked notices were absent in the six snapshots. Crossref update queries returned zero for Jones, Palmerini, Agarwal and Subbiah. The other two Crossref queries failed. Citation checks used OpenCitations and selected Europe PMC and full-text matches. Both citation indexes returned zero for Verma. Passage selection is targeted and incomplete. Absence from an index cannot establish absence of a correction or downstream use.

Separate retrieval attempts for ASCO [11059](https://doi.org/10.1200/jco.2016.34.15_suppl.11059) and [11513](https://doi.org/10.1200/jco.2025.43.16_suppl.11513) via publisher, meeting search, OpenAIRE and Semantic Scholar yielded no usable original presentation. Both remain open. Retry with a direct meeting archive or poster identifier.

Run `python -B check.py` here, then add the raw receipt directory as an argument for source and hash checks. The replay checks figure transcriptions and arithmetic without recovering individual records. Next prioritize a public Jones event ledger and TrObs group denominators. Independently verify the rare subtype abbreviations, censor indicators and the dated safety timeline against the published pages before proposing a correction.
