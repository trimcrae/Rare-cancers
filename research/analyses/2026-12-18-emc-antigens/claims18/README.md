---
id: DOC-EMC-ANTIGENS-CLAIMS18-20261218
title: Which sarcoma treatment results apply to EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Test clinical attribution in five secondary or contextual reports.
scope: Extraskeletal myxoid chondrosarcoma in mixed treatment evidence, eligibility and exclusions.
audience: [external reviewers, maintainers]
---

# Which treatment results apply to EMC?

Three papers carry clinical results from earlier work on extraskeletal myxoid chondrosarcoma (EMC). Two others describe eligibility or exclusion. None supplies additional EMC patients to count alongside the linked trials. Human review Pending.

## Who responded?

- [Immunotherapy review, p. 5, ref 50](https://pmc.ncbi.nlm.nih.gov/articles/PMC13203055/) correctly identifies EMC among partial responses. The [primary Results and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) show four EMC enrollments in phase II and one EMC partial response among 46 evaluable sarcomas. Three of 52 participants never received nivolumab. Individual exposure and evaluability for all four cannot be assumed. Six-month progression-free survival of 48% and median overall survival of 24 months describe a mixed cohort. The [registry](https://clinicaltrials.gov/study/NCT03277924) spans more cohorts.
- [Mesenchymal case report, pp. 2, 4–5, refs 8–9](https://pmc.ncbi.nlm.nih.gov/articles/PMC7453529/) describes the parent trial as single-arm while giving two randomized groups. Its later subgroup summary preserves the allocation. Both EMC patients received trabectedin and had stable disease with progression-free survival of 13.0 and 7.4 months. All three supportive-care controls and the sole partial responder had mesenchymal disease. The groups cannot estimate an EMC-specific treatment effect. [Morioka, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) reproduces the reported mixed medians after allowing for censoring. Two treated deaths leave estimated survival at 60%. Two subsequent censorings leave one person at risk at the last death, when median survival is reached at 26.4 months. The pictured pelvic case in Figures 1–2 of the citing paper is separate.
- [CREM case series, p. 5, ref 13](https://pmc.ncbi.nlm.nih.gov/articles/PMC10565213/) cites sunitinib in EMC carrying EWSR1::NR4A3. The [source abstract](https://pubmed.ncbi.nlm.nih.gov/24703573/) supports six partial responses among ten and the reported fusion in responders. Median follow-up of 8.5 months cannot establish individual response durations. Figures 1–4 and supplementary Image_1 concern CREM. Keep this audit open for the full response histories.

## Who was eligible?

[GPX-150, §2.1, Figures 1–2 and Tables 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6558450/) explicitly excludes EMC. [Registry inclusion criterion 3](https://clinicaltrials.gov/study/NCT02267083) embeds the exclusions. Reopen this scope control if a diagnostic revision identifies an EMC participant.

[Pazopanib case report, Figure 1 and p. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5837964/) shows conventional bone chondrosarcoma. Its EMC statement refers to [trial stratum 2](https://clinicaltrials.gov/study/NCT02066285). A [later trial abstract](https://pubmed.ncbi.nlm.nih.gov/31331701/) separately reports 26 starting treatment, 23 eligible for modified analysis and four responses among 22 evaluable. This contextual link adds no response to the citing paper.

## Limits and replay

[Coverage](coverage.csv) records main report materials, including the PMC file inventories. PubMed and Crossref snapshots yielded no linked correction. Historical registry versions and uncached primary supplements were outside these checks. [Checks](checks.csv) apply to the five main sources only. The first two secondary reports are candidates for completed EMC review subject to challenge. Treat the two eligibility records as targeted checks. Reassess attribution if revised histology or linked participant-level response data become public.

Run `python -B check.py` here to check the ledgers and numerical reconstructions. Add the path to the shared `courses18/raw` directory to verify [source receipts](sources.json), extract original rows and repeat the calculations.
