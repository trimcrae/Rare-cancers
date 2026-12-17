---
id: DOC-EMC-ERIBULIN-LATE-20261217
title: What happened to the single recorded EMC case in the final Japanese eribulin survey?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check the final surveillance report, its time limits, subgroup accounting, safety and downstream use.
scope: One eligible mixed cohort article with a single named EMC observation. AI review awaits independent human verification.
audience: [external reviewers, maintainers]
---

# What happened to the single recorded EMC case?

[The final Japanese survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC9092704/) records one person with extraskeletal myxoid chondrosarcoma (EMC). Their best reported response was **stable disease**. The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC9092704.1/12885_2022_9527_MOESM1_ESM.docx), diagnosis row 9, also gives 8.0 months to treatment failure. Treatment failure here means stopping for any reason. We cannot tell whether the cancer was growing before treatment, whether it grew by eight months, why treatment ended or what happened to any lung tumors.

Count this as one observation across two linked publications for synthesis purposes. The [interim paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6886464/) reports one such case and the same [registration](https://clinicaltrials.gov/study/NCT03058406). Patient-level linkage remains unproven. No molecular result accompanies the final entry. If the authors used the stated Kaplan–Meier method for a group of one, a finite median requires an observed treatment failure. A single censored observation cannot produce a drop in the survival estimate. The table gives no event indicator, so a directly tabulated duration remains possible.

[Checks](checks.csv) · [Coverage](coverage.csv) · [References](references.csv) · [Citing passages](passages.csv) · [Public receipts](sources.json)

## A survival estimate exceeds the stated follow-up

The [published PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC9092704.1/PMC9092704.1.pdf) gives three facts.

- The Methods on p 3 define overall survival from starting eribulin to death and specify up to two years of outcome follow-up after starting treatment.
- Discussion on pp 9–10 explicitly describes a two-year maximum for overall survival.
- Table 3 on p 7 lists **27.6 months** as median overall survival for the 12 patients with **myxoid liposarcoma**, with a 95% confidence interval of 4.1 to 27.6 months. This is a different cancer from EMC.

A Kaplan–Meier median requires an observed event at or beyond that time. A strict 24-month cutoff would rule this out. The whole study spanned more than two years, so some individuals could have had later visits or extended ascertainment. The article and registry also differ on calendar dates. Neither the date range nor the timing of registration establishes a strict cap in the underlying analysis. The [Japanese manufacturer's summary](https://www.info.pmda.go.jp/go/interview/1/170033_4291420A1022_1_008_1F.pdf) on printed pp 21–22 confirms the broad survival results but gives no separate myxoid estimate. The [earlier analysis](../../2026-12-17-emc-registry/eribulin/README.md) and the new checks give no reason to change the EMC row. Retain the discrepancy and request independent verification of the actual censoring rule and subgroup time units before using this median.

The registry lists adverse events and reactions as primary and year-two survival as secondary. The paper makes survival primary. A publication can prioritize a different question from a safety survey. Without a dated analysis plan the change in emphasis does not demonstrate selective reporting.

## What the supplement can account for

Tables 3 and 4 cover 110 patients outside leiomyosarcoma and liposarcoma for time outcomes, with 100 in the response table. The following reconciliation assumes mutually exclusive disease categories.

| Display | Time to treatment failure | Response table | Difference |
|---|---:|---:|---:|
| Six large remaining diagnoses | 69 | 65 | 4 |
| Supplement, all 28 rows | 40 | 35 | 5 |
| Combined | 109 | 100 | 9 |
| Article totals in this group | 110 | 100 | 10 |

The five differences in the supplement trace to phyllodes tumor, intimal sarcoma and three rows with only time data. The extra time record in the article could reflect an omitted label or a missing analysis value. The entire response distribution reconciles under the same disjoint assumption. **The labels raise a further question.** Undifferentiated pleomorphic sarcoma occurs in both the main tables and supplement row 20. That row has one progressive case and 0.5 months to treatment failure. If this person also appears in the main row, coverage drops to 108 time records and 99 response records. If separate, the identical label would give 20 time records against 19 in baseline Table 1. An imprecise diagnostic label could explain the mismatch. The extra row cannot close the time gap by removing an overlap. The interim exclusion of a bone tumor does not identify this case.

## Other checks and use by later authors

The [Japanese safety plan](https://www.pmda.go.jp/RMP/www/170033/a4741fae-ea56-4730-92d2-9b79eb1995e0/170033_4291420A1022_003RMP.pdf) on printed pp 16–17 supports the target of 160. Table 5 supports no statistically detectable age difference for reactions of any grade or grade 3 and above in the two main age groups. Different initial doses and observational selection limit interpretation. The 18.9% serious reaction figure and 70.5% grade 3 or worse figure refer to different classifications. Neither gives an individual or EMC-specific risk.

A potential arithmetic issue in Table 1 **can be reconciled**. For 238 known times from diagnosis to treatment, the two age-group counts are missing. Under conventional sample standard deviations, a common set of 238 and nearest-hundredth rounding, only the split 135 and 103 can reproduce both the combined mean and spread. This is a conditional algebraic check. The authors' actual age-group counts remain unknown.

The [2023 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10450752/) puts the survey's time-to-treatment-failure values under median progression-free survival in Tables 7–10. The footnotes explicitly define the column as median progression-free survival. Group this as one downstream endpoint problem involving the overall cohort and three other histologies. Eight of nine PubMed citing records had inspectable passages. The ninth reference entry is visible, but the citing passage remains unavailable. No public correction was identified in the retrieved PubMed and Crossref records. Recheck updates at synthesis.

## Scope and replay

Reviewed the 11 May 2022 article, five tables, sole flow figure, single Word supplement, the registry, prior and subsequent reporting, and all 45 reference links or entries. The [reference ledger](references.csv) distinguishes original text, abstracts, alternate sources and inaccessible context. No independently validated patient data were available. Clinical claims here are descriptive. This is an AI audit, with human review pending.

Run `python -B check.py` in this directory for the offline calculations. Add a directory of receipts named by [source key](sources.json) for the hash and original-source tests, including XML, PDF, Word and registry checks. That pass also needs PyMuPDF. Human reviewers should compare the exact time statements with the primary displays, inspect the repeated histology label and verify the Japanese source readings. Reopen the survival and subgroup interpretations if an amended article, censoring specification or diagnosis crosswalk becomes public.
