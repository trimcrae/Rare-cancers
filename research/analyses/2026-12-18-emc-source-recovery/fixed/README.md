---
id: DOC-EMC-FIXED36-20261218
title: How much of the fixed-panel result depends on sequencing year?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check a public RNA reanalysis against its source measurements and citations.
scope: Research Square version 1 and all three attachments. AI review only.
audience: [external reviewers, maintainers]
---

# Four distinct EMC patients contributed to the matched comparisons

The [preprint](https://doi.org/10.21203/rs.3.rs-10959636/v1) reports a CSPG4 pair-ordering score of 0.81111 across three matched comparisons. All three reuse the two EMC specimens sequenced in 2019. Without that year, two patients remain across the comparisons and the score falls to 0.43333. The article shows this reversal. Its descriptive conclusion survives, with no evidence here of therapeutic efficacy, tumor-cell localization or normal-tissue sparing.

## What the records support

[Hofvander](https://pubmed.ncbi.nlm.nih.gov/41661217/) and the [release](https://doi.org/10.5281/zenodo.17866629) support the nine original-diagnosis specimens. Prior sw28-16 through sw28-21 cover the molecular exceptions. A reference to a previously reported fusion in S3 lacks a patient identifier linking it to the [earlier report](https://pubmed.ncbi.nlm.nih.gov/28383167/). Omitting 3372-22 leaves the matched result unchanged. Keep historical overlap open.

[GSE24369](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE24369) also underlies the [Dulken](https://pubmed.ncbi.nlm.nih.gov/38447752/) discovery analysis. Prior assay26-15 and assay26-17 checked the abstract and citation. [GSE28866](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE28866) uses [peak measurements](https://doi.org/10.1186/gb-2012-13-8-r75). [Atlas staining](https://v25.proteinatlas.org/ENSG00000173546) and [Cammareri](https://pubmed.ncbi.nlm.nih.gov/37477762/) provide separate context. Verified the five negative rows against the original workbook and reused the September 6 PUB-SURFACE-TARGETS ultra-review's assay definition.

The [earlier posting](https://aixiv.science/abs/aixiv.260907.000003) is a linked lead from the public reuse note. Do not pool postings. The supplied v1 and attachments contain no correction notice. The frozen citation snapshot lists zero citations. Coverage of subsequent versions, notices and uses remains open. No direct conflict or standalone correction identified. Seek human review of the patient linkage and report family before synthesis. Reopen on a patient crosswalk or revised source.

## Verification

Run `python check.py` for ledger and summary checks or supply a directory containing the five files keyed in sources.json for archive verification with NumPy and openpyxl. This checks public measurements independently and reads ZIP members in memory. No downloaded program was run. Historical execution and first-access claims are limited to archived receipts. No new clinical endpoint or independent cohort was added.
