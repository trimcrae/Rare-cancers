---
id: DOC-EMC-VERSIONS-GEIS-20261218
title: Which six-month estimate did GEIS-52 cite?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile the trial rationale with original endpoints and compare public protocol versions.
scope: Partial AI audit of CTIS 2024-514776-40-00. Independent human verification pending.
audience: [external reviewers, maintainers]
---

# Which six-month estimate did GEIS-52 cite?

[Drilon et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/#F3) report both values in one Results paragraph. The Kaplan–Meier estimate at six months is **40%**. Eight of 32 courses assessed for response had stable disease for at least six months, giving **25%**. Three of the 32 lack progression timing. The 32 are courses among 21 treated people despite the article's patient wording. Neither dividing eight by 29 nor dividing eight by 21 recovers the survival estimator.

| Passage | What matches | What changed |
|---|---|---|
| [English v8](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download) PDF 64 and 88, ref 37 | Correct 5.2-month median | 25% labeled six-month PFS |
| [English v12 file](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/5d6465dd-b2e6-4a5e-a375-19a0763a4f68/download) PDF 106 and 138, ref 71 | Same median and same cited study | Same endpoint discrepancy as v8 |
| Adjacent refs 38/72 and 39/73 | [Sunitinib](https://pubmed.ncbi.nlm.nih.gov/24703573/) median unreached and [2017 pazopanib](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062) median 13 months | 8.6 vs 8.5 months of sunitinib follow-up needs full-text verification |

The citation difference is 15 percentage points. It concerns the historical comparison only. Both versions use a 50% null and 80% alternative for EMC. No evidence ties the discrepancy to the chosen null. This is one secondary problem in a trial record. The earlier [2013 comparison](../../2026-12-16-emc-systematic/evidence.csv) instead used the percentage 40 with a median label. Transmission through that paper is unproved.

## What can be checked in the new trial?

[Abstract 11513](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) reports 24 enrolled, 23 evaluable and response categories adding to 22. The written analysis populations on PDF 107 differ. The mapping remains unknown. The six-month clock starts at enrollment. PDF 107 allows both frequencies and product-limit estimation. The crude proportion 16/23 is 69.6%. The reported 77% could be an estimate with censoring. See [course-22–24](../../2026-12-17-emc-sunitinib/course/checks.csv), [registry](https://clinicaltrials.gov/study/NCT03277924) and [exact calculations](check.py). Stopping treatment does not erase observation before censoring. Seek the statistical analysis plan and event table before judging the actual test.

## What might a participant read?

* **Biopsy.** Compare v12 PDF 6 amendment 11 and PDF 80 Table 11 note 12 with PDF 115 §12.4. The first two and the [adult](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/e13ec93e-0372-4243-ae97-5f9f0b8d794f/download) and [minor](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/368ee556-94f1-4442-bdff-a75a5e2496fb/download) Spanish forms p2 support an optional third tumor sample in Stage 2 cohorts 1–6. Section 12.4 retains mandatory wording. The earlier required tissue and separate blood requirements could otherwise obscure this difference.
* **Weight.** The [Spanish v12 synopsis](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/b6420143-b15d-4e30-9970-f3d38a0d3f91/download) p4 omits the exception below 40 kg in the English file of the same date. The separate inequality at exactly 40 kg was identified in [uk33-11](../../2026-12-18-emc-trialdata/uk/checks.csv). The EMC abstract describes adults aged 42–83.
* **Eligibility.** The [Italian participant form](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/35d4bea7-d1e0-4686-baf5-323ebfd7b879/download) and [synopsis](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/79839693-1ce1-4dc4-a1d6-794ab2fc36a8/download) differ on prior therapy. Stage and local version matter. The synopsis also needs disease-name and strength checks.

These comparisons are for source verification only. No individual exposure, procedure, site error, harm or published correction is established. PDF numbers count from the beginning of each file. Some later v12 pages retain v11 footers. Check versions in force at each site, remaining tables and product documents before closure. [CTIS snapshot](https://euclinicaltrials.eu/ctis-public-api/retrieve/2024-514776-40-00) and [receipts](sources.json) cover all 23 public attachments. The 23 include duplicates, translations and placeholders.
