---
id: DOC-EMC-PATH29-20261218
title: What the chromosome image and staining tables establish
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check diagnostic labels, scoring and clinical interpretation in two EMC reports.
scope: AI review of a Tier 1 case and a Tier 2 pathology series. Human review pending.
audience: [external reviewers, maintainers]
---

# What the chromosome image and staining tables establish

[Yasuda et al.](https://www.spandidos-publications.com/10.3892/ol.2011.526) report **55 months without recurrence or metastasis** after resection of a thigh EMC. Figure 2 puts the chromosome 17 breakpoint at q12. The case description gives q11. Both versions of the article preserve that disagreement. Retain t(9;17) pending review of the original banding and leave the fusion partner unconfirmed.

The cited [survival estimates](https://pubmed.ncbi.nlm.nih.gov/10366145/) match. Local recurrence and metastasis had different evaluable populations. The 50-case cytogenetic summary lacks the case list needed to verify independence. [Reference 19](https://pmc.ncbi.nlm.nih.gov/articles/PMC1868116/) explicitly reuses specimens and includes two tumors from one patient. Whether Yasuda counted anyone twice remains unknown. [Reference 9](https://pubmed.ncbi.nlm.nih.gov/8539235/) leaves EWS involvement open. [Labelle et al.](https://pubmed.ncbi.nlm.nih.gov/8634690/) provide direct transcript evidence.

[Hisaoka et al.](https://www.nature.com/articles/3880790) report **10 of 25 tumors positive for both markers**. [Individual rows](https://www.nature.com/articles/3880790/tables/2) reproduce that result. Methods assign exact thirds to the higher category, whereas the [table note](https://www.nature.com/articles/3880790/tables/1) leaves both boundaries open. Raw scores are unavailable. The effect on classification is unknown. The 14 tumors with named fusions include six double positives. The study provides no prognostic estimate.

Run `python check.py` for the transcribed calculations or pass a cache directory for hashes and public source checks. The manifest records failed requests too. Bibliographic differences in checks 11, 12, 26 and 27 affect retrieval. Check 23 concerns citation support. None changes an observed patient outcome. See coverage.csv for limits of the source comparisons.
