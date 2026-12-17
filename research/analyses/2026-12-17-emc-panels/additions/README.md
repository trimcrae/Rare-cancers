---
id: DOC-EMC-PANELS-ADDITIONS-20261217
title: Which records were added?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile candidate additions and linked public sources.
scope: Targeted searches and version links from the seven review sections.
audience: [external reviewers, maintainers]
---

# Which records were added?

The [discovery ledger](discovery.csv) records 451 connections, 294 new, 152 already indexed and five aliases for existing records. [Identifier updates](records.csv) include the five aliases. The tracker gains 294 records. Only retained discovery leads enter this screen. The [crosswalk](links.csv) maps 723 source rows by ledger and one-based data row. That includes 421 radiation citation hits resolving to 119 records, 78 Japanese hits to 70, 73 pulmonary hits to 68 and the review’s 142 references and nine forward leads. The groups can overlap. Many passages still require checks. Do not count them as endorsements, additional reports audited or a measure of prevalence.

Each file field gives the packet section and source key in its sources.json. Follow [paired readings](../screen/README.md) before recovery. Cross-link rank 45 with 160 as possible versions. Check Japanese article and conference links in [forearm](../forearm/README.md). Separate the [2009 pulmonary ablation series](https://pubmed.ncbi.nlm.nih.gov/19514086/) from later reports, the [newer cohort](https://pubmed.ncbi.nlm.nih.gov/41634171/) and its [commentary](https://pubmed.ncbi.nlm.nih.gov/41721153/). The earlier series has an ErratumIn entry for Cancer 115(17) p4041. An [erratum](https://doi.org/10.1002/cncr.24640) matches that page. The OpenAlex summary describes reversed figures and reference labels, but no explicit target identifier was recovered there. Check the actual page for multiple notices before assigning changes. No EMC-specific correction established.

Fifty-six new records have 2026 metadata. Dates available in the query responses precede the 15 December cutoff, including the December issue with PMC release 7 December. Index dates can be approximations. One CiNii project has no assigned year. Keep it undated, check first-publication dates before synthesis and retain later versions separately. No expansion of the original 2,930.

Run python -B check.py with optional additions/raw for archived discovery and date checks. Next reconcile the Japanese project with indexed outputs and the ablation reports with their original cohorts.
