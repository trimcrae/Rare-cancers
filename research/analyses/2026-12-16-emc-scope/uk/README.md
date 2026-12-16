---
id: DOC-EMC-UK-GEIS-52-20261216
title: UK recruitment dates for ImmunoSarc 2
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Distinguish UK recruitment plans from listed closure and actual enrollment dates.
scope: GEIS-52 extension and the EMC expansion.
audience: [external reviewers, maintainers]
---

# Can UK recruitment explain the July 2024 date?

**The UK listing also ends before July.** [Hindi et al., ASCO 2025](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) describe 24 EMC participants accrued from May 2020 to July 2024 across nine centres in Spain, Italy and the UK. The sources below leave the actual date and country of the last EMC enrollment unresolved.

| Source | What the date describes |
|---|---|
| [Cancer Research UK, trial 17861](https://www.cancerresearchuk.org/about-cancer/find-a-clinical-trial/a-trial-of-sunitinib-and-nivolumab-for-sarcoma-immunosarc2-0) | Closed. Recruitment 6 October 2021 to **28 June 2024**. Reviewed 3 June 2026, results pending on this page. Geographic scope of dates unspecified. |
| [European trial events](https://euclinicaltrials.eu/ctis-public-api/retrieve/2024-514776-40-00) | End of recruitment in Italy on 7 February 2024 and Spain on 30 June 2024. No corresponding UK event in this record. |
| [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT03277924) | Study completion 30 June 2024, a different event. Lists one UK site. See [prior comparison](../../2026-12-16-emc-context/landmark/README.md). |

The [UK Health Research Authority summary](https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/immunosarc-2-protocol-version-7/) connects IRAS 276789, EudraCT 2016-004040-10 and NCT03277924. It **plans** recruitment until January 2025 and UK participation in cohorts 1–6 only. The favourable opinion dated 10 December 2020 (20/LO/0978) does not date every statement on the page, which refers to version 11.0. The [sponsor protocol v11, pp. 1 and 8](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/af39e2b1-541d-43b6-89c1-055ea3532980/download#page=8) identifies University College London Hospitals and assigns EMC to expansion group 2. The Cancer Research UK page names the hospital and contains both matching IRAS and EudraCT identifiers alongside EMC in its embedded search keywords. These establish linkage only. The HRA summary's six-month 50% figure concerns earlier mixed soft tissue sarcoma research ([published estimate 48%](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/)).

Differences in coverage, updates or timing conventions could explain the dates. Seek a cohort-specific last accrual date by country, definition of accrual (consent, registration or first dose) and cutoff for analysis. None of these records establishes an individual participant's treatment status at six months.

## Verification

[Plan](plan.txt) and [source receipts](sources.json), 16 December 2026. Five HRA searches converged on one summary. Two Cancer Research UK sitemaps yielded one ImmunoSarc trial URL. Sampled London Sarcoma Service pages and four Sarcoma UK sitemap sections yielded no additional named record. Legacy UK/GB registry paths returned no record. NIHR and ISRCTN retrieval was limited. Archived or differently named material may exist.

Run `python -B check.py` for manifest and date checks or add the directory of original files keyed by receipt name for hash and source checks using lxml and PyMuPDF. Both modes checked by AI. Human review pending.
