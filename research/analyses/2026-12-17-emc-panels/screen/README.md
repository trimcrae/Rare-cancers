---
id: DOC-EMC-PANELS-SCREEN-20261217
title: What did the readers see?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Keep paired readings traceable without distributing full abstracts.
scope: Discovery records and Japanese rereadings, not a decision on article eligibility.
audience: [external reviewers, maintainers]
---

# What did the readers see?

Two of six AI readers separately screened every [new title](roster.csv), 239 with abstract or brief summary and 55 without. Neither was the worker supplying that lead. The assignments shared one workflow and readers may know previously seen papers. They did not receive each other's votes. Independent human review remains pending.

[Votes](votes.csv) retain P primary, S secondary, H both, L nonclinical material, C correction, D other and U uncertain. Y, ? and N mean indicated, possible or no signal of research material. [Routes](decisions.csv) preserve the 35 differences (12 in stream), including pulmonary differential diagnoses and broader sarcoma sources. No title exclusions. Empty body fields mean this step did not score full-text hits. Later coverage takes precedence.

Ranks 1–289 and 306–310 enter the tracker. Rank 308 first received U/N and C/? on title alone from interval and thorax respectively. Both then read the indexed text and assigned C/N. Connection to the parent must still be verified. [Ranks 290–305](reread.csv) add sixteen Japanese abstracts to existing records with [new pairs](additional_votes.csv) and [reconciliation](updates.csv), four differences. Keep 298 as possible dual stream and 299 and 302 as both clinical and material leads. Prior title screens stay intact.

Run python -B check.py with optional screen/raw folder in the external source archive. Digests use rank, dot, space, title, newline, supplied summary and newline in UTF-8. The initial concatenation covers 1–305. The final digest binds all ordered row hashes. The two Japanese transcription files in the external forearm folder only supply extracted text from the hashed search. Next check original full pages and possible overlapping series.
