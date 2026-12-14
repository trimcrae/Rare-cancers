---
id: DOC-EMC-VON-MEHREN-COUNT
title: How to interpret the 15 months of stable disease reported in EMC
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Check whether earlier reports or trial records explain the discrepancy in prolonged stable disease.
scope: Public reports of von Mehren and colleagues on trabectedin plus docetaxel and protocol ET-743-USA-2.
audience: [external reviewers, maintainers]
---

# What do the 15 months mean?

The [2015 Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#P26) explicitly report **15 months of stable disease in extraskeletal myxoid chondrosarcoma (EMC)** on trabectedin plus docetaxel. A separate entry gives 12 months for chondrosarcoma without a subtype. The authors describe increasing tumor volume at baseline in all listed cases except the small cell lung cancer case. They provide no serial measurements for estimating the change in growth rate in EMC.

[Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#S11) specify RECIST assessments after every two 21-day cycles and at treatment termination. Efficacy analysis included everyone who received trabectedin. [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#T1) reports 21 people with sarcoma among 49 treated and groups three under chondrosarcoma. It gives no EMC denominator. The single observation cannot establish tumor shrinkage, an EMC response rate, progression-free survival for the subtype or the effect of either drug.

## Can the prolonged stable disease counts be reconciled?

The [abstract](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#P3), Results and [publisher’s Table 4](https://link.springer.com/article/10.1007/s00280-015-2705-z/tables/4) report 30 with stable disease and 11 with stability for at least six months. The nine cohort counts for the latter are 0, 2, 0, 0, 1, 1, 1, 2 and 4. These are reports from the same trial.

| Reading of the [Results list](../../2026-12-13-emc-trials/mixed/durations.csv) | All | Sarcoma |
|---|---:|---:|
| Durations of at least six months as printed | 13 | 9 |
| Durations strictly over six months | 11 | 7 |
| Distinct diagnostic labels | 11 | 8 |

The text names **nine sarcoma patients** and refers to prostate cancer patients in the plural. Liposarcoma and prostate cancer each have two durations. Omitting the two six-month entries drops liposarcoma and alveolar soft part sarcoma observations and conflicts with the inclusive threshold. The [Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#P31) even gives a six-month lower bound for leiomyosarcoma and liposarcoma together. Counting labels conflicts with Table 4’s patient counts. Neither explanation resolves the discrepancy. Both leave the 15-month entry intact. Linking each duration to a distinct patient and verifying dates and rounding would be needed to settle the count.

## Earlier report and trial records

A Crossref title search found [ASCO 2006 abstract 2068](https://doi.org/10.1200/JCO.2006.24.18_suppl.2068). The [deposited abstract](https://api.crossref.org/works/10.1200/JCO.2006.24.18_suppl.2068) reports 31 treated, two sarcoma cases with stability of 20+ and 10+ months, prostate cancer at 8+ months and gastric cancer at 8 months. The first and last authors, dosing sequence, introduction of filgrastim and peritoneal cancer complete response strongly suggest an interim report. It lacks a protocol code and sarcoma subtypes. No individual can be matched to EMC. Do not add these observations to the later counts.

On 14 December 2026 the [protocol code in the acknowledgments](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#S20) returned only this paper in Europe PMC. ClinicalTrials.gov returned zero records for ET-743-USA-2, ET743-USA-2 and ET743USA2. [Searching both drug names](https://clinicaltrials.gov/api/v2/studies?query.term=%22ET-743%22+AND+%22docetaxel%22&countTotal=true&pageSize=100) returned six trials, all starting in 2008 or later. The combination trial [NCT00569673](https://clinicaltrials.gov/study/NCT00569673) was a phase II gynecologic study. These checks found no matching public results table to settle the count.

Run `python check.py` for the offline recount or `python check.py DIRECTORY` for checks against the original files named in [sources.json](sources.json). The latter requires matching hashes. Live search responses can change.
