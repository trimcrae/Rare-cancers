---
id: DOC-EMC-LUNG-DRUG-DESIGN
title: Pazopanib cross-check design
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Record the primary panel and secondary comparisons before scoring.
scope: Public human data on biopsy location, metastasis and pazopanib response in sarcoma.
audience: [external reviewers, maintainers]
---

# Design recorded before viewing expression or score results

12 December 2026. The GEO study summary and sample label metadata are known. This is a local prospective specification for an exploratory check, not a registered protocol. Use all 23 GSE156344 FFPE tumor profiles as labeled by GEO, exclude cell lines. Compare the authors' responders against nonresponders. Confirm the response definition separately. No case relabeling, model fitting, cutpoint selection, clinical, EMC or site-specific inference.

Primary panel uses all ten positive Figure 2C genes. Secondary checks use tables 2-1, 2-1 excluding normal lung peaks from the parent GTEx mapping, 2-4, 2-7, signed as supplied. Use exact GPL21185 gene symbols and unique probe identifiers. Do not remap aliases by examining outcomes. Use processed values, combine multiple probes by sample median before computing per-gene percentile ranks across all tumors (average ties), dropping genes lacking complete coverage. For each case take the mean positive rank minus mean negative rank, or mean positive rank alone if no negatives. Report the fraction of R vs NR pairs favoring R, giving ties half weight. Check the primary panel by dropping one sample or gene at a time. Describe exact shared histologies separately using full-cohort ranks. Record missingness and inconsistencies. No inferential test or novel classifier.
Sat Dec 12 21:55:34 UTC 2026
