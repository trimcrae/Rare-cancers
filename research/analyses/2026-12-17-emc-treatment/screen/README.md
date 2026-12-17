---
id: DOC-EMC-TREATMENT-SCREEN-20261217
title: Screening the additional records
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Record the reading pairs and recovery queue.
scope: Titles and available abstracts from each discovery route.
audience: [external reviewers, maintainers]
---

# Screening the additional records

Two of six AI readers independently screened each of [160 entries](roster.csv), with 86 abstracts. Neither was the reader whose folder first supplied the record. The final editorial was read from its own PubMed record. Readers did not receive each other's votes. They share one workflow and may know some literature already. Human screening remains outstanding.

[Votes](votes.csv) use P for primary, S for secondary, H for both, L for nonclinical, C for correction, D for other and U for uncertainty. Y, ? and N mark explicit, possible and unindicated research material. [Decisions](decisions.csv) route the retrieval, leaving full-text hit fields blank. 23 pairs differed on at least one dimension. Keep every material disagreement open for body review. The two stream disputes concern an Ewing differential at 76 and possible original diagnostic material at 111. Rank 118 is a public erratum by PubMed type despite the repeated parent title. Subsequent full-paper checks in [notice](../notice/README.md) resolved its scope. No vote resolves eligibility.

Next retrieve the Japanese lung diagnosis versions and the editorial and notice family. Run python -B check.py with the optional screen/raw directory to replay input assembly.
