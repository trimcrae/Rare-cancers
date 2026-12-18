---
id: DOC-EMC-SUP30-20261218
title: Which sarcoma marker was positive in 65%?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Trace the mixed sarcoma marker percentages and check two incomplete Tier 2 reports.
scope: Two partial audits and one targeted contextual verification. Independent human review pending.
audience: [external reviewers, maintainers]
---

# Which sarcoma marker was positive in 65%?

[Kim et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3859621/) report **tumor PD-L1 in 68/105 (65%)** and lymphocyte PD1 in 61/105 (58%). The abstract reverses the percentages. The Results, Discussion, Figure 2 and separate sums by diagnosis and sex support the assignment above. [The citing study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5505649/) follows the abstract in its Introduction and the Results in its Discussion. Both passages cite reference 16. Count sup30-kim once in mixed context. No explicit EMC group appears among the 105. Reopen on diagnostic revision, specimen linkage or public correction.

Two Tier 2 audits stay open. In PMID:25540867 a single event can yield the printed median after earlier censoring. Do not allocate the death to EMC. Resolve the baseline synovial count separately and recover the second NIHMS871512 Word attachment. In [PMID:18855877](https://pmc.ncbi.nlm.nih.gov/articles/PMC4429309/) repeated gene names do not resolve the directional probe totals. Obtain both original spreadsheets, legends and Figure S1 and reconcile the historical fusion series.

The PMC conversion service lists one version each. Neither manuscript has attachments in the S3 prefix listing. Alternative PMC and Europe PMC links yielded HTML or errors. Publisher requests did not recover the missing files. The earlier [perisurg](../../2026-12-18-emc-antigens/perisurg/README.md) GIST document and images and [lineages](../../2026-12-18-emc-antigens/lineages/README.md) images were reused with receipts. Crossref update searches found no linked correction for these three articles. This does not exclude unindexed revisions.

Run `python check.py` for offline arithmetic or supply the raw directory to verify hashes and recalculate from XML.
