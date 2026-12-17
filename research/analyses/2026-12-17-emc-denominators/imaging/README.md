---
id: DOC-EMC-DENOMINATORS-IMAGING-20261217
title: Are the missing trabectedin subgroups identifiable?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check disease attribution, paired scans, treatment denominators and overlap.
scope: Seven report versions from the treatment follow-up. Mixed cohorts. AI review only.
audience: [external reviewers, maintainers]
---

# Are the missing trabectedin subgroups identifiable?

**No individual EMC treatment response could be assigned from these sources.** Five full texts were obtained and two related versions were compared by abstract. Only the two reports limited to other diagnoses were excluded.

* [Rome series](https://pmc.ncbi.nlm.nih.gov/articles/PMC11368780/), Tables 1–3. Six of 37 had unspecified other histologies. The RECIST and Choi imaging rules each give two partial responses, 13 stable and 22 progressive. Table 3 reveals two switches in each direction between stable and progressive. Thus 33/37 agree. The diagonal counts 2, 11 and 20 and expected agreement (2² + 13² + 22²)/37² recover kappa 0.792. A test of agreement beyond chance cannot establish interchangeable assessments. The paired two-sided exact sign test of two versus two gives 1. Overlapping place, years and a citation to TrObs do not demonstrate patient overlap. Keep the date, cycle and line discrepancies open.
* [YON-SAR](https://pmc.ncbi.nlm.nih.gov/articles/PMC9653615/), Tables 1, 4, 5 and Supplementary Table S2. [Registry](https://clinicaltrials.gov/study/NCT02367924) actual enrollment and safety population agree at 130. Two exclusions leave 128 for efficacy. Twenty-three other diagnoses remain untyped. Table 4 gives 43 stable and 32 unevaluable or missing, S2 gives 42 and 33. Disease control therefore differs by one (58 vs 57 of 128), while objective responses agree at 15. Among those reaching at least six cycles, the components give 47/52 or 90.4%, printed 89.4%. Continuing treatment selects the population. The registry snapshot has no posted results to settle the discrepancy.
* [Greek cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC9031293/), Table 1. Nine named categories account for all 14 other cases among 64. Myxoinflammatory sarcoma is a separate diagnosis. Three unclassified cases still preclude a definitive exclusion.
* [332 cases](https://pmc.ncbi.nlm.nih.gov/articles/PMC12361930/) and [251 cases](https://pmc.ncbi.nlm.nih.gov/articles/PMC11821830/). All are leiomyosarcoma or liposarcoma. Two strong readers separately checked the histology totals and supplements. Relative dose intensity and first versus best response checks stay as context only.
* The [preprint](https://doi.org/10.1101/2025.08.22.25334220) links to the [journal article](https://doi.org/10.1002/ijc.70403) via Crossref. Both describe 68 treated patients. Keep both records and one likely study. The abstracts give different years for a French reimbursement change, possibly different events. The full versions remain unavailable on attempted routes. Seek a complete histology breakdown and compare cardiac citations before using either.

[Checks](checks.csv) · [Version questions](versions.csv) · [Coverage](coverage.csv) · [Source receipts](sources.json). Run `python -B check.py` here. With an external raw directory argument, pdftotext also checks the archived PDFs and supplementary counts. The negative string check supplements direct review of the tables, figures, notes and disease names.
