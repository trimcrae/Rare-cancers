---
id: DOC-EMC-DRUG28-20261218
title: How much do the treatment tables establish for EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check treatment sequence, fusion specificity and patient attribution in two mixed sarcoma reviews.
scope: Tier 1 AI audit of EMC content. Independent human review pending.
audience: [external reviewers, maintainers]
---

# How much do the treatment tables establish for EMC?

The [2018 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6286915/#t1) offers a sequence for EWSR1-NR4A3 disease. The pooled citations do not establish that order. Its description of anthracycline insensitivity needs qualification.

An independent [earlier series](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) found four partial responses among ten assessable patients. Of eleven treated, all had NR4A3 rearrangement and nine had EWS rearrangement. At most two responders could fall outside the latter nine. **At least two responders therefore had both rearrangements.** The assays do not demonstrate a joined transcript in each patient. Ten received ifosfamide too. Low relative sensitivity remains possible. Neither single-agent efficacy nor a comparison with kinase inhibitors follows.

The [immunotherapy review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9853527/) lists agents across study designs. In particular, ref 49 is Toulmonde, distinct from Italiano in supplement S1 row 1. Its two extraskeletal chondrosarcomas lack explicit myxoid confirmation. Kelly’s seven responses exclude a named EMC response, but the individual patient’s course remains open.

## Two mixed results need care

* Both the narrative and S1 row 6 repeat a nivolumab unit from [ref 45 Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC9203519/). The Methods and [trial protocol](https://pmc-oa-opendata.s3.amazonaws.com/PMC9203519.1/41467_2022_30874_MOESM1_ESM.pdf) specify **360 mg flat every three weeks**. Weight scaling applies to bempegaldesleukin. This is a reporting conflict. Actual individual administration is unknown.
* The combination arm’s six-month clinical benefit percentage reproduces [ref 38](https://pmc.ncbi.nlm.nih.gov/articles/PMC6126546/). Six of 42 rounds to 14%, while the paper prints 12%. Five of 42 fits the later 12%. Withhold the earlier figure pending clarification.

Neither represents a direct EMC conflict. The 15 [checks](checks.csv) extend course-28, response-17, immunoreview-46–50 and 55, kinase-55 and 62–63, and regimens-17–19. Keep the prior Starzer transcription and IMMUNOSARC grade and denominator findings linked. Avoid adding across overlapping studies. The [coverage log](coverage.csv) retains source gaps. Primary Kelly and Toulmonde supplement links previously returned HTML and additional Europe PMC attempts timed out. Revisit when the files or pathology are available.

[Source metadata](sources.json) records successful retrievals and inherited hashes. PubMed correction links and Crossref updates were checked for both reviews and the dosing source. No linked correction surfaced in those searches. Run `python check.py` offline or add `../raw` to test cached responses when available.

## What does this imply for patients with lung involvement?

In the [2013 patient table](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/), three of the four overall partial responders had disease in the lung **and elsewhere** at chemotherapy. If the reported EWS count of nine in eleven is correct, at most two patients can fall outside those nine. Across all 55 possible allocations, **one to three** of the three responders with lung disease also have an EWS rearrangement. The result does not identify anyone. All eleven had an NR4A3 rearrangement, but the probes do not demonstrate the joined transcript. Table 3 lacks the individual EWS results.

These bounds depend on Table 2’s four responses. The prose mentions four responses on combination therapy and one on single-agent therapy. Its single-agent illustration also conflicts with the Figure 1 caption. Allowing the lone monotherapy slot anywhere removes a positive lower bound for the lung-involved responders with both rearrangements on combination treatment. No lung lesion measurements follow from overall response. This comparison does not alter the original surgical censoring analysis.
