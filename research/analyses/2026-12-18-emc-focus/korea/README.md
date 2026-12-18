---
id: DOC-EMC-KR31-20261218
title: How many patients developed metastases in the Korean cohort?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile Korean cohort outcomes and an independent masticator case history.
scope: Two eligible Tier 1 reports with partial AI audits. Independent human verification pending.
audience: [external reviewers, maintainers]
---

# How many patients developed metastases in the Korean cohort?

[Kong et al.](https://jkoa.org/DOIx.php?id=10.4055/jkoa.2022.57.4.300) report 15 distant metastases in both abstracts. [Table 2](https://jkoa.org/ArticleImage/0043JKOA/jkoa-57-300-i002-l.jpg) records **six baseline and six later metastases** among 17 patients. Eleven rows specify lung. One lists only an inguinal site whose classification needs checking. Fifteen patients had either local recurrence or metastasis. That distinction matters when counseling about risk after localized disease.

The Korean abstract gives mean local recurrence time as eight months. The 12 dated recurrences average 27.5 months, consistent with the body. The six later metastatic entries average 22.8 months. Even assigning zero to all six initial cases fails to reproduce the abstract's seven months. Referral after recurrence and follow-up differences preclude using these means as predictions.

[Figure 1](https://jkoa.org/ArticleImage/0043JKOA/jkoa-57-300-g001-l.jpg) first drops around month 39. Table 2 gives seven months of follow-up for case 13 who died of disease. If follow-up runs from diagnosis to death or last contact, Kaplan–Meier survival at five years is (16/17)(4/5) = **75.3%**. The figure supports the reported 73%. Keep both readings qualified until the origin, death indicators, dates and uncertainty calculation can be verified. Only four rows reach five years. No survival advantage from observation or surgery follows.

## A distinct case and an earlier report

[Jung et al., S101–105](https://www.jpatholtm.org/upload/pdf/kjp-45-S1-101.pdf) describe a woman of 69 in the text and 68 in the table. The [parotid review, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6933961/) follows the prose. Three postoperative months without recurrence is the available outcome. Negative EWS testing leaves molecular identity unresolved. Asan Medical Center, site and presentation distinguish this case from Kong's cohort. [Murugan et al., 2007](https://amjcaserep.com/abstract/index/idArt/476535) describe dedifferentiation in a 55-year-old woman, challenging the literature age range under a morphology-based definition. This lead is already tracked as W2254408240.

## Remaining work

Recheck the [initial size and stage annotations](https://jkoa.org/ArticleImage/0043JKOA/jkoa-57-300-i001-l.jpg) in print. The Korean full HTML and enlarged figures were accessible, the PDF links returned loading pages. Jung's full publisher PDF was accessible despite a blocked article page. Neither Crossref record showed an update-to notice and neither OpenAlex record indicated retraction. OpenAlex indexed zero and three citations respectively. This limited screen cannot exclude separate notices. Obtain the [third citation](https://doi.org/10.1016/j.ajoms.2015.12.004), original Table 1 case timelines, Paioli and Ogura subgroup text and historical source passages. Verify Korean readings and table transcription independently. Neither study qualifies for a confirmed molecular subset. These checks support a correction catalogue only.

[Checks](checks.csv) distinguish internal discrepancies from interpretation and unavailable evidence. [Receipts](sources.json) include failed requests. Run `python check.py` with an optional raw directory argument to verify file hashes. The calculations use transcribed published aggregates and case rows.
