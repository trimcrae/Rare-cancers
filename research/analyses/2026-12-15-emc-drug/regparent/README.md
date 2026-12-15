---
id: DOC-EMC-REGOSARC-COHORTS
title: What the REGOSARC trial can establish about EMC
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test whether eligibility can be connected to a treated participant and an outcome.
scope: REGOSARC parent trial, related reports and extension through 15 December 2026.
audience: [external reviewers, maintainers]
---

# Does REGOSARC establish a response in EMC?

**Leave EMC enrollment unresolved.** The [Mir appendix](https://ars.els-cdn.com/content/image/1-s2.0-S1470204516305071-mmc1.pdf), printed page 5 (PDF 6), lists one “Soft tissue chondrosarcoma” under regorafenib and zero under placebo in the mixed “Other Sarcomas” cohort D. The [published protocol](https://ars.els-cdn.com/content/image/1-s2.0-S0959804919308524-mmc1.pdf), Appendix C, p. 54, permits both extraskeletal myxoid and soft tissue mesenchymal chondrosarcoma. This version (v6, December 2017) postdates D enrollment. It illustrates why the broad label cannot settle the diagnosis. No retrieved row establishes EMC, administered treatment, or a link to a response.

## What happened in the two relevant groups?

The [EU results](https://www.clinicaltrialsregister.eu/ctr-search/trial/2012-005743-24/results) posted 7 November 2025 report best overall response after central review. Each pair below gives regorafenib first, then placebo. CR means complete response and PR means partial response. These are trial arms across multiple diagnoses.

| Cohort and EU notes | Started | Assessed | CR | PR | Stable | Progression |
|---|---|---|---|---|---|---|
| D, other sarcomas [30–31] | 28 / 27 | 26 / 27 | 0 / 0 | 1 / 0 | 12 / 9 | 13 / 18 |
| E, prior chemotherapy and pazopanib [36] | 18 / 19 | 18 / 19 | 0 / 0 | 0 / 0 | 13 / 8 | 5 / 11 |

Two in D lacked central review because of quality control. One PR in D and one broadly labeled diagnosis do **not** establish that they belong to the same person. E's zero PRs still allow smaller or site-specific changes. The [CT schedule](https://ars.els-cdn.com/content/image/1-s2.0-S0959804919308524-mmc2.docx) includes baseline thoracic CT and reassessment at days 30, 60, 90 and 120. [US eligibility](https://clinicaltrials.gov/study/NCT01900743) requires recent progression. Neither provides individual measurements of lung lesions or a pretreatment growth rate.

## Which reports overlap?

- [Mir 2016](https://pubmed.ncbi.nlm.nih.gov/27751846/) reports 182 randomized across A–D. Prior pazopanib was a stratification factor. The [2017 crossover abstract](https://doi.org/10.1200/jco.2017.35.15_suppl.11052) and [2018 follow-up](https://pubmed.ncbi.nlm.nih.gov/29902612/) revisit non-adipocytic cohorts B–D. The latter reports 139 participants and 55 crossovers. Its [supplement](https://ars.els-cdn.com/content/image/1-s2.0-S0959804918308487-mmc1.docx) tabulates adverse events.
- [Penel 2020](https://pubmed.ncbi.nlm.nih.gov/31918233/) reports the separate E extension, 37 randomized in 2015–17 and 13 crossovers. The [2019 meeting abstract](https://doi.org/10.1200/jco.2019.37.15_suppl.11021) reports 24 leiomyosarcoma, one synovial and 12 other sarcomas, without subtyping those 12. Its printed arm splits sum to 19 / 18, reversing the stated 18 / 19 totals. Avoid inferring subtype assignment.
- **Denominators differ.** The [16 D rows](subtypes.tsv) sum to 31 / 24 versus the printed 29 / 27. Published A–D plus E gives 219, matching ClinicalTrials.gov. EU flow totals 218, with D at 28 / 27. The [2022 pooled analysis](https://doi.org/10.1200/jco.2022.40.16_suppl.11555) describes central rereview and reports B–E counts 56, 27, 55, 37 matching EU totals. Its 43 prior pazopanib exposures exceed E's size. The count differences cannot identify a missing diagnosis or explain why denominators changed.

## Separate reporting question for human review

Penel's indexed abstract and the EU prespecified adjusted Cox analyses [13, 33] report the same hazard ratios and 95% confidence intervals for E. Both abstract p-values are tenfold smaller. For overall survival, the numbers fall on opposite sides of 0.05.

| Endpoint | Adjusted hazard ratio (95% CI) | Abstract p | EU p | Approximate two-sided Wald p |
|---|---|---|---|---|
| Progression-free survival | 0.33 (0.15–0.74) | 0.0007 | 0.007 | 0.0065 |
| Overall survival | 0.49 (0.23–1.06) | 0.007 | 0.07 | 0.0672 |

Reconstructing a standard error from the log interval width divided by 3.92 allows p ranges 0.0046–0.0089 and 0.0589–0.0763 after independent rounding by ±0.005. Only the registry values fit this particular calculation. Protocol §13.3.3 specifies a one-sided stratified logrank test and 80% interval for progression-free survival. Tests, adjustment and analysis dates could differ. The 2019 abstract has different estimates. Crossref update queries found no linked correction to either paper. **Do not declare an error or change EMC effect estimates.** Next compare the publisher's abstract, main tables and methods for each endpoint and cutoff. A public pathology breakdown linked to treatment and response would reopen the EMC question.

## Coverage and replay

AI extraction and rendered-page check on 15 December 2026, awaiting human verification. [Plan](plan.txt), [URLs, hashes, search queries and access results](sources.json), [aggregate inputs](observations.json), [conference metadata](meetings.json).

- **Evaluated** the cited abstracts, appendices, registry and protocols, including the [original study design](https://pmc.ncbi.nlm.nih.gov/articles/PMC4369830/). PubMed REGOSARC OR NCT01900743 returned eight records. Crossref title and DOI searches traced meeting updates. DataCite trial identifiers and Figshare by both main DOIs returned no deposits. BioStudies returned 14 article records, including four direct trial reports. The biomarker, quality and pooled interaction reports are covered separately.
- **Demonstrably unsuitable measurement** for a subtype response in the [toxicity methods abstract](https://pubmed.ncbi.nlm.nih.gov/29722789/) and aggregate adverse events. **Unavailable evidence** includes publisher bodies for Mir, Penel and the 2018 follow-up through tested routes. Zenodo and Europe PMC searches timed out. No inference of zero enrollment.
- Run `python -B check.py` offline. With original files named by the required keys in sources.json, `python -B check.py /path/to/cache` verifies hashes and checks the underlying rows, methods and indexed results using lxml and pdftotext. Updated web pages may differ from the dated bytes.

A [HAL lookup by DOI](https://api.archives-ouvertes.fr/search/?q=doiId_s:%2210.1016/j.ejca.2019.12.001%22&fl=halId_s,uri_s,files_s,linkExtUrl_s) identifies a [repository copy](https://amu.hal.science/hal-03623680/document) and an external accepted manuscript link. [Access checks](access.json) returned 403 for the document and publisher manuscript. This is an access limitation. A reader with the deposited PDF can verify the statistical comparison without a new search.
