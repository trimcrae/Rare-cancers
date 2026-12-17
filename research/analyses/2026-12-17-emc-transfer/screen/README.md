---
id: DOC-EMC-TRANSFER-SCREEN-20261217
title: Two AI readings of 300 more candidates
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile paired metadata screens and define the next checks.
scope: 133 additional reports followed by 167 original linked records.
audience: [external reviewers, maintainers]
---

# Two AI readings of 300 more candidates

[Inputs](roster.csv) · [600 votes](votes.csv) · [Next steps](decisions.csv) · [Receipts](sources.json)

Two AI readers per item on disjoint assignments by rank modulo three. Ifos and meeting began at 1, leg and ews at 2, wang and pulmonary at 3. Each saw 100 titles with any available abstracts and no partner decisions. Shared model and prior exposure limit independence. 286 abstracts, 14 title-only, 294 English, four German, one Spanish and one Turkish by index or working title. Rank 1 uses the [meeting title at item 18](https://scielo.isciii.es/pdf/onco/v29n2/01.pdf#page=3) in place of a descriptive placeholder. Only the title was recovered. Preserve the link to abstract 9033 in the earlier GEIS packet. Rank 8 uses a verified DOI match.

Codes P, S, H, L, C, D and U denote original clinical, secondary, hybrid, research, correction, other context and uncertain. Material Y, ? and N indicate explicit, possible or no apparent research material. Readers agreed on 200 uncertain and 96 other-context assessments. Four clinical routes split. Material votes matched for 222 N and 66 possible. All 15 unique disagreements get specific follow-up, without forcing exclusions. The [pulmonary lead](../canon/README.md) needs the full report. The [immunotherapy trial](../mixed/README.md) required checking the tables and graphs even though the abstract did not identify a subtype.

The previous text pattern across 132 archived bodies includes figures and tables stored separately. Hits are routing signals and can capture unrelated abbreviations. Keep additional reports distinct by publication version. Revisit the 397-person SARC021 analyses at 140 and 158 and ISG-STS 1001 at 134 and 185 before combining outcomes. Run `python -B check.py` offline or add the receipt directory for lxml, pdftotext, hash and normalized input checks. No human screening.
