---
id: DOC-EMC-BOUNDARIES-TRABECTEDIN
title: Does the mixed phase I trial support changing the EMC result?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate a reported EMC observation from problems in reporting on a mixed trial.
scope: Public reporting of ET-743-USA-2 through 15 December 2026.
audience: [external reviewers, maintainers]
---

# Keep the 15-month observation

[Von Mehren and colleagues](https://doi.org/10.1007/s00280-015-2705-z) describe **15 months of stable disease** in extraskeletal myxoid chondrosarcoma (EMC) on trabectedin plus docetaxel. This explicitly establishes enrollment. Their [response paragraph](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#P26) distinguishes the 12-month entry with unspecified chondrosarcoma and a second 15-month entry with leiomyosarcoma. The same paragraph describes prior growth, with a single exception in small cell lung cancer. It supplies no serial EMC sizes. RECIST assessments were planned every two 21-day cycles and at termination.

The study gives no molecular confirmation for this observation, separate EMC denominator, evidence of lung shrinkage, personal toxicity history, progression-free survival estimate for EMC or causal effect. The sole complete response was in peritoneal carcinoma. The Discussion's statement about no objective responses makes sense in its sarcoma context. There is no basis for changing the EMC observation.

## What readers can correct or qualify

All findings below concern the **mixed population**. P numbers in [checks.csv](checks.csv) identify paragraphs of [PMC4978949.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/), the author manuscript.

- **Correct the description of the pooled group.** [Table 2](https://link.springer.com/article/10.1007/s00280-015-2705-z/tables/2) labels the 12 participants receiving 0.6/60 mg/m² as unrestricted for prior chemotherapy, including note a. [P17](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#P17) puts four before and eight after the restriction. Their severe neutropenia counts also reconstruct that column exactly (4 + 6 = 10). The label may preserve the original rule for the first four. Applying it to all 12 conflicts with the amendment history. This concerns eligibility rather than how much chemotherapy each participant had.
- **Report both counts.** [Table 4](https://link.springer.com/article/10.1007/s00280-015-2705-z/tables/4) has 11 of 49 with at least six months of stability. The [narrative list](durations.csv) has 13 qualifying durations if taken literally. Excluding two entries printed as six yields 11, but drops the sarcoma subtotal from nine to seven. Eleven distinct labels represent eight sarcoma labels. The Discussion also gives a lower limit of six months for liposarcoma and leiomyosarcoma together. Rounding, repeat entries and dates near the cutoff remain unresolved. The 15-month EMC entry survives both thresholds.
- **Keep the treated denominator.** The [Table 1](https://link.springer.com/article/10.1007/s00280-015-2705-z/tables/1) diagnosis list totals 48. It may be partial. Its sarcoma subtotal checks out at 21, including three grouped chondrosarcomas. All 49 are accounted for by response category. The three unevaluable cases include one clinical progression without radiographic progression. Disease control was 31/49 (63%).
- **Avoid comparing severe neutropenia by treatment history from these summaries.** [P18](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/#P18) gives 5/23 with limited prior treatment and growth factor support versus 5/8 with multiple prior therapies and support. Table 2's corresponding dose columns give 7/23 and 4/8 drug-related cases. Relatedness alone cannot explain more drug-related cases than total cases if the same 23 people were assessed alike. Actual prophylaxis, exposure history and coding could define different groups. A separate febrile case could bridge the 4-to-5 gap only if distinct and included. There is no patient crosswalk. All displayed count rows and corresponding percentages in Tables 1, 2 and 4 reconcile internally across the nine dose columns.

## Coverage and decision

Targeted calibration, previously known duration issue, AI review only. [Plan](plan.txt) and [source records](sources.json) preserve the scope, exact URLs, dates and hashes. Evaluated on 16 December 2026 against PMC and the public publisher abstract and four tables. Publisher full prose remains unverified. No supplement was flagged by Europe PMC or linked in the PMC XML. No correction surfaced on the public landing page, in Crossref DOI updates or in the Europe PMC search for erratum, correction or corrigendum with both drugs in the title. PubMed direct access returned a cookie page. Negative searches cannot exclude subsequent changes.

Verified evaluation reused from [14 December](../../2026-12-14-emc-japan/voncheck/README.md), including all protocol-code searches and [ASCO 2006 abstract 2068](https://doi.org/10.1200/JCO.2006.24.18_suppl.2068). This likely interim report is unsuitable for identifying EMC or pooling patients. A further ClinicalTrials.gov search using trabectedin, Yondelis or ET743 with docetaxel or Taxotere and start through 2006 returned zero matches. No matching participant-level dates were obtained.

A separate [forward search](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/25791363/citations?format=json) returned five reviews. The only explicit [citation 59](https://pmc.ncbi.nlm.nih.gov/articles/PMC6010871/#cam41467-bib-0059) in El Bairi et al. concerns general tolerability and drug interactions. That passage does not repeat the implicated counts. No assessment of the review's overall accuracy is implied. The remaining four abstracts (PMIDs 28140689, 27615729, 26592307 and 25989948) are unsuitable for judging citation use. Their full texts are outside PMC and remain pending.

**Shelve the standalone paper** on this trial. Retain it for calibration of the broader review. Before promotion, check the publisher's full text against P17–18 and P26, inspect the four remaining citing texts, and seek independent human verification. A dated correction or participant-level linkage could resolve the discrepancies.

Run `python -B check.py` for offline calculations or `python -B check.py DIRECTORY` with lxml and the original files listed with hashes. Search outputs and publisher HTML may change. Inputs remain outside the repository.
