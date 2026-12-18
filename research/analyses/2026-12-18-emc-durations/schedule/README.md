---
id: DOC-EMC-DURSCHED-20261218
title: What do five trial registrations add to published EMC courses?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile schedules, populations and endpoint origins with clinical reports.
scope: Five ClinicalTrials.gov snapshots linked to reports identifying human extraskeletal myxoid chondrosarcoma.
audience: [external reviewers, maintainers]
---

# What do five trial registrations add to published EMC courses?

All five publications explicitly identify their registrations and establish participation. Only ImmunoSarc names EMC in its registration. None of the five snapshots supplies posted results or an attached document. **Add no participants.** Retain each as a Tier 1 clinical source linked to its existing article audit. Full coverage here concerns the public registry snapshot and applicable comparisons, subject to paired screening and adjudication. Human verification remains pending.

| Registry | Evidence of participation | Reading for clinical use |
|---|---|---|
| [KW-2450](https://clinicaltrials.gov/study/NCT00921336) | [Table 1 and clinical results](https://pmc.ncbi.nlm.nih.gov/articles/PMC4832855/) establish a treated EMC. | No individual dose, toxicity or response. |
| [Idasanutlin](https://clinicaltrials.gov/study/NCT01462175) | [Clinical activity](https://pmc.ncbi.nlm.nih.gov/articles/PMC8541972/) reports 696 days stable in TP53 wild-type EMC. | Five daily doses followed by 23 rest days fit the published cycle. The registry gives 13 rest days. |
| [AMXT 1501](https://clinicaltrials.gov/study/NCT03536728) | [Table 2 and immediately following text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12451337/) place EMC among 56 and account for combination treatment across all three parts. | Individual dose and scan eligibility remain unknown. |
| [Anlotinib](https://clinicaltrials.gov/study/NCT03792542) | [Table 1 note a and Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11443219/) identify stable disease despite ambiguous chondrosarcoma exclusion. | Both this record and idasanutlin invoke randomization as a time origin despite unrandomized designs. |
| [ImmunoSarc](https://clinicaltrials.gov/study/NCT03277924) | [Stage 1 Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) and [dedicated cohort abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) support separate EMC observations. | The later abstract reports age up to 83 and accrual through July 2024. The registry gives maximum 80 and completion June 2024. Verify versions, dates and age definitions before judging adherence. |

## ImmunoSarc cross-check by version

The [public CTIS files](../protocols/sources.json) include [v8](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download), [v11](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/af39e2b1-541d-43b6-89c1-055ea3532980/download), [v12](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/5d6465dd-b2e6-4a5e-a375-19a0763a4f68/download). Compare v8 p. 30, v11 printed p. 30 (PDF 13) and the v12 scan pp. 30 and 46, Stage 2 criterion 2. All three specify 12–80 for cohort 2. The 2025 abstract gives 42–83 without a reference date. After independent challenge we retain this as conditional. Age at later observation could differ from screening age. Effective amendments, exceptions and the individual record remain unknown.

The registry dates are labeled actual and end on June 30, 2024. The abstract describes accrual through July 2024. Keep the chronology mismatch visible. The December 2025 v12 calendar on pp. 7 and 18–19 forecasts June 2026. An estimate cannot resolve either actual date. Check the last enrollment, final visit and scope of the status update. Cohort 2 designs specify 22, with 24 accrued and 23 evaluable in the abstract. The registry-wide 197 does not resolve that gap. Earlier [cohort analysis](../../2026-12-17-emc-sunitinib/course/checks.csv) and current checks describe the same report.

## Limits and reproduction

[Checks](checks.csv) address the registry side. [Coverage](coverage.csv) records source sections and points to prior article checks. Their visual and supplementary reviews remain the basis for plot readings. The current pass reconciles the complete v2 protocol modules, derived indexing, result and document availability and publication references. Other histologies were checked for scope. No new claim about correction status or comprehensive publication retrieval is made. Reopen on recovered histories, amended protocols, posted data, revised abstracts or patient linkage. A printed conflict establishes a wording or numerical mismatch only. Study changes and individual exceptions remain possible.

Run `python check.py` here, optionally followed by the raw directory path as an argument. [Receipts](sources.json) preserve request URLs, capture times and SHA-256 digests. Registry responses and failed history requests came from the parallel protocols cache. Article XML and selected assets come from 2026-12-18-emc-antigens/courses18. The ImmunoSarc supplement and 2025 Crossref abstract come from 2026-12-17-emc-outcomes/kinase and 2026-12-17-emc-sunitinib/course respectively. The EU CTR lookup for the idasanutlin secondary identifier returned no public results. Raw files stay outside the repository.
