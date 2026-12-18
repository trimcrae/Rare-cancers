---
id: DOC-EMC-SWEDISH27-20261218
title: Which EMC cases recur in the Karolinska sequencing papers?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile the Swedish diagnostic and inherited risk cohorts with the later fusion series.
scope: Two mixed diagnostic cohorts and selected related reports.
audience: [maintainers, external reviewers]
---

# Which EMC cases recur in the Karolinska sequencing papers?

**Three likely distinct EMC presentations, two with published fusion pairs.** The [expanded study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11592761/) cites the [earlier study](https://doi.org/10.1158/1078-0432.CCR-24-0384) as reference 7. Their supplements share 188 case numbers with two rare diagnoses matching at the same numbers. There is no formal patient crosswalk. The [later Haglund series](https://pmc.ncbi.nlm.nih.gov/articles/PMC13809833/) cites both as its source, and its S1 repeats case 44 with the same fusion. Count the family once in sensitivity analyses. Keep the reports separate for tracing claims.

All three women had primary, high-grade malignant soft-tissue tumors in the [expanded S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11592761.1/cancers-16-03816-s001.zip). Ages refer to operation. The earlier [S5](https://ndownloader.figshare.com/files/47044489) supplies the first two molecular findings, concordant between genome and RNA assays.

| Case | Age | Site recorded | Fusion |
|---|---:|---|---|
| 44 | 49 | Subcutaneous/intramuscular | TFG::NR4A3 |
| 107 | 80 | Soft tissue | EWSR1::NR4A3 |
| 263 | 36 | Intramuscular | Unreported |

The earlier [supplements](https://doi.org/10.1158/1078-0432.c.7285930.v1) show two confirmed diagnoses without reclassification. A search requiring exact spelling misses both in the expanded study because S2 spells myxoid as “myxiod”. None of the three appears among the 24 reported syndrome carriers. The two papers supply no attributable treatment benefit or follow-up in accessible material. Primary status alone cannot exclude later recurrence.

**Mixed findings.** The earlier paper's fusion tables disagree on cases 20 and 206. S4 supports 30 samples but S5 only documents positive results in 29. Its category II–III count and a perineuroma gene label also need reconciliation. The later abstract and conclusions substitute SDHC for SDHA in a GIST genetic finding. A separate methylation observation explains why both genes appear in the paper. These discrepancies do not change the three EMC observations.

## Scope and access

Recommend Tier 1 for both under [amendment 3](../../2026-12-16-emc-systematic/protocol.md) given the original clinical presentations. Independent human adjudication pending.

- **PMID 38573684**, online 4 April 2024 per Crossref, June issue. Partial AI review. Checked abstract and all ten AACR supplements. Publisher DOI and Crossref PDF links 3440223, 3447504 and 3460732 returned HTTP 403. OpenAlex and Semantic Scholar led to the same manuscript. KTH resolver reported an unavailable target and DiVA served a challenge. Main methods, tables, figures and discussion remain open.
- **PMID 39594770**, 13 November 2024. Full AI review of EMC evidence including XML, PDF, figures and supplemental PDF. The underlying individual data are private. Reopen either report on new versions, a case crosswalk, original assay evidence, changed diagnosis, treatment or follow-up linkage.

Europe PMC title phrase and DOI suffix search returned just the two records. Crossref and Europe PMC linkage disclosed no correction. The citing lists were screened by title with selected passages examined. [PMID 41320126](https://pmc.ncbi.nlm.nih.gov/articles/PMC12881299/) references both for Karolinska testing practice and the earlier paper for methods in 25 gynecologic cases. [PMID 41661217](https://pmc.ncbi.nlm.nih.gov/articles/PMC13133608/) cites the earlier report for diagnostic testing in references 5–8 and includes EMC in its Figure 1 legend. Keep this separate review lead open. Neither passage verifies individual overlap.

[Checks](checks.csv) and [coverage](coverage.csv) use the [manifest](sources.json). Shared public cache receipts retain their retrieval times. KTH and DiVA entries record access failures even though the response pages returned status 200. Run `python check.py` offline. Supply a directory of manifest items keyed by filename to verify digests and replay central table and age checks with openpyxl, SciPy and Poppler pdftotext. Figure readings are visual.
