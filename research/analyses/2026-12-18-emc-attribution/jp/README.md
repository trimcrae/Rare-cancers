---
id: DOC-EMC-JR30-20261218
title: How many pediatric deaths had a reported interval?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check Japanese pediatric case overlap, historical outcome counts and a hemorrhagic brain presentation.
scope: Two complete Tier 1 AI audits and one partial Tier 1 audit. Human verification pending.
audience: [external reviewers, maintainers]
---

# How many pediatric deaths had a reported interval?

[Hara, Table 1, p. 402](https://doi.org/10.11164/jjsps.28.2_398) lists **six deaths among nine earlier children, five with intervals of two to seven months**. One untreated child has no interval. Another child has unknown vital status. The abstract counts months from diagnosis and the Japanese discussion uses treatment start. The [later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6485760/) supplies additional timing claims but also uses time after surgery. These accounts cannot establish a common survival endpoint. Historical diagnostic labels include congenital embryonal chondrosarcoma.

The [1991 meeting abstract, item 37](https://doi.org/10.11164/jjsps.27.6_1073_2) maps to W606068179. The operative history and Hara’s acknowledgment link it to the tenth child. The meeting report describes ongoing chemotherapy. Hara reports no recurrence or metastasis ten months after the second operation. Count one likely patient. A separate presentation at the 19th Tokai pediatric cancer meeting remains unlocated.

The orbital case in row 6 has a bibliographic discrepancy. Reference 14 and the [print record](https://doi.org/10.3109/01676838509014435) support 1985. Changing the table year from 1984 would leave clinical counts unchanged.

## What the brain case establishes

[Kobayashi, pp. 1–4](https://doi.org/10.11452/neurooncology2005.17.1_1) reports emergency ventricular drainage the next day and tumor surgery on hospital day nine. Thigh and brain histology supported the authors’ diagnosis. Lung involvement was radiographic and the order of spread remains uncertain. Four negative fusion targets leave other variants untested. The article supplies no source for the 20% estimate. [Omote, Introduction, reference 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831112/) uses this report for typical size and growth, which cannot be estimated from this presentation.

## Source limits and replay

The [dossier](coverage.csv) and [comparisons](checks.csv) distinguish the complete meeting abstract and brain case from Hara’s partial review. Hara’s references 3 and 11 match W380268211 and [Morinaga](https://cir.nii.ac.jp/crid/1571980074290678528) by bibliographic details. Year-specific CiNii searches did not establish references 5, 6 or 9. Recover original pages and the source of the Dehner row. The [Skin Cancer passage](https://www.jstage.jst.go.jp/article/skincancer1986/17/3/17_3_279/_pdf#page=4) was rechecked for attribution only. That paper already has a full audit.

No linked correction was apparent on the three J-STAGE records. OpenAlex showed no retraction and returned one citing record for Kobayashi and none for Hara. Crossref lookups for both returned 404. Further notices, citations and versions remain open.

Run `python check.py` or pass a directory of raw files as the first argument. [Receipts](sources.json) retain original cache dates and failed HTTP responses. The guessed np route failed before neuroP was obtained from the publisher link. Historical publisher requests jj, j2–j4, orbit and ib returned access errors. The j5 response was empty. A Europe PMC request to https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9831112/fullTextXML timed out on 18 December 2026. Archived XML supplied the citation text.
