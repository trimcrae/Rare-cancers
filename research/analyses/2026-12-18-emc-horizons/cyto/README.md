---
id: DOC-EMC-CYT29-20261218
title: Which outcomes can be linked to the EMC cases?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Test case attribution in an aspiration study and a series of nodal outcomes.
scope: Tier 1 AI review of two original mixed cohorts. Human review pending.
audience: [external reviewers, maintainers]
---

# Which outcomes can be linked to the EMC cases?

[Husu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13858663/) appeared online on 27 August 2026, before the January 2027 issue. [Yanagawa et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4602787/) appeared online on 12 December 2014. Both qualify by date and report original clinical observations in retrospective cohorts. Both use reported diagnoses without a case-specific fusion result for extraskeletal myxoid chondrosarcoma (EMC).

## What did the aspiration miss?

The left S‐10 entry in Table 4A describes **one discrepancy in malignancy classification**. The aspirate suggested a mesenchymal tumor with restrained atypia. Resection showed EMC. The authors acknowledge that even inconclusive interpretations could receive code F. The 34 soft tissue F entries exceed the 31 outright binary errors in Figure 2. No key identifies this case among the 20 false negatives, in any WHO category or among samples sent for molecular testing. A potential molecular diagnosis in Discussion remains hypothetical.

The Figure 2 soft tissue panel has one fewer labeled transition than its margins imply. Adding one to the Other-to-Other flow would balance both margins, but the printed percentage also supports the smaller count. The paired negative predictive value remains 148/168 or 88%. Table 4B's conflicting grade and imaging descriptions involve bone lesions. They offer no further EMC evidence.

## What happened to the eight patients at Gunma?

Table 1 lists eight EMC diagnoses. Summing the five large diagnoses and the three lymphogenous diagnoses in Table 2 accounts for 21 of 29 node cases among 172 of 242 people. Of the remaining 70, **anywhere from zero to eight of the eight people with EMC** could account for the eight residual events. This range expresses missing information. The separate 0/19 chondrosarcoma result cannot narrow it.

The [earlier tissue series](https://pmc.ncbi.nlm.nih.gov/articles/PMC3306458/) contains two plausible overlaps. Confirming the earlier node case in the later study would also require matching event definitions. Neither age nor sex margins establish a match. The adjusted model includes only subcutis involvement and histotype. Its interpretation as independent of recurrence needs qualification.

## Verification

The [19 comparisons](checks.csv) extend specimens18-45–56 and nodes-16–24 and 26–28. Retain the earlier flow, category, denominator and statistical cautions. [Coverage](coverage.csv) describes unresolved evidence and which comparator checks used abstracts. Neither target had linked PubMed correction records or a Crossref update in the [saved searches](sources.json). These checks cannot rule out unlinked notices.

Run `python -B check.py` offline. Add `../raw` for receipt and article checks. Independently verify the visual transcriptions against the [aspiration diagram](https://pmc-oa-opendata.s3.amazonaws.com/PMC13858663.1/CYT-38-2-g002.webp) and [diagnosis](https://pmc-oa-opendata.s3.amazonaws.com/PMC4602787.1/medi-93-e225-g002.jpg) and [predictor](https://pmc-oa-opendata.s3.amazonaws.com/PMC4602787.1/medi-93-e225-g003.jpg) tables before use.
