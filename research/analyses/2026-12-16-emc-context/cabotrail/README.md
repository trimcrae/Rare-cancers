---
id: DOC-EMC-CABO-TRAIL-20261216
title: Can another cabozantinib report settle the NCI trial's numbers?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check the adverse event figures and the treatment duration against other public reports.
scope: NCI single-agent trial, its indexed versions, the early thyroid report and the Stanford cohort.
audience: [external reviewers, maintainers]
---

# Where the percentages appear

**The abstract discrepancy is visible in two major public records.** Both the [PubMed abstract](https://pubmed.ncbi.nlm.nih.gov/34716194/) and the [Crossref abstract](https://api.crossref.org/works/10.1158/1078-0432.CCR-21-2480) report grade 3/4 hypertension at 7.4% and neutropenia at 16.7%. They reproduce the same publication. Neither provides independent event counts. If a correction is warranted after human verification, check the abstract metadata as well as the article.

## Two reports that could be mistaken for follow-up

- **Earlier observations in the same trial, evaluated.** [Yavuz et al., pp. 1224–1226, Table 1](https://europepmc.org/articles/PMC4106376?pdf=render) studied thyroid findings through September 2013. They identify the NCI sarcoma trial and a separate bladder cancer trial. The ten sarcoma rows list 4–196 days of therapy, with no EMC designation or common patient key. The 196-day entry has a case description of high-grade soft tissue sarcoma. These observations do not set the maximum exposure for the later 54-person analysis. Even the longest early entry falls short of ten nominal 28-day cycles. No inference about any specific EMC patient or the later grade 3/4 counts is possible.
- **Stanford, full report evaluated.** [Li et al., pp. 2–5, Tables 1 and 3](https://www.nature.com/articles/s44276-026-00257-3.pdf) report 105 patients treated in 2017–2025 with cabozantinib alone or with immunotherapy. On p. 5 they discuss the 54 evaluable NCI participants as a separate comparison, reference 22. They list six under unspecified chondrosarcoma and one separate dedifferentiated case. Two stable disease entries under chondrosarcoma have 6.1 and 14.5 months of progression-free survival. Neither is labeled EMC. The NCI study also involved Stanford, so individual overlap cannot be excluded. The [2026 ASCO abstract](https://api.crossref.org/works/10.1200/JCO.2026.44.16_suppl.11551) shares investigators, eligibility details, 105 participants, 31 histologies, eight partial responses, 42 stable outcomes and 3.3 months median progression-free survival. Treat these as likely overlapping Stanford reports despite median age 55 vs 56. Neither extends the published NCI responder's history.

## Search scope and decision

[Plan](plan.txt) · [Searches, records and hashes](sources.json). On 16 December 2026 we screened three targeted PubMed searches covering author and drug, disease aliases and toxicity. Seven distinct records included the NCI trial, the two reports above, a review and three other studies (pediatric, bone sarcoma and temozolomide combination). We also checked 31 OpenAlex citations, 24 author-search returns, 70 trial, disease and safety phrase returns, 66 indexed references of a 2020 review and 320 ranked Crossref results including conference material. These are overlapping discovery screens of titles and metadata, with focused full-text checks above. Reused the [earlier trial-number and supplement search](../../2026-12-16-emc-sequence/switches/README.md). No additional primary source was identified that independently supplies the NCI toxicity percentages, pretreatment growth or an EMC response end date.

Coverage is incomplete. Some Crossref and Europe PMC queries and the full 2020 review were unavailable. The NIH clinical studies page no longer displayed the protocol. Unindexed meeting materials could be missed. Reopen if a separate primary report provides dates or grade-specific counts. Do not count abstract copies as independent evidence or pool these reports.

Run `python -B check.py` for receipt totals and the deposited abstract extract. Add a raw directory argument to verify source hashes, both abstract texts, the early duration table and the Stanford comparisons using lxml and pdftotext.
