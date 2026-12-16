---
id: DOC-EMC-COMBINATION-SCREEN-20261216
title: An enrolled EMC case disappears from the analysis
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Extend paired screening and check an exclusion in a mixed trial.
scope: 150 candidate records, 68 archived reports and the GEIS Phase I and II report.
audience: [external reviewers, maintainers]
---

# An enrolled EMC case disappears from the analysis

**One person with EMC was enrolled in phase II and explicitly excluded from every analysis.** See [GEIS publisher text](https://www.nature.com/articles/6603187) and [PMC Results, first phase II paragraph](https://pmc.ncbi.nlm.nih.gov/articles/PMC2361345/). The trial reports 40 enrolled. Removing one adenocarcinoma, one EMC and two gastrointestinal stromal tumors leaves 36. The authors call all four ineligible. The individual reason and actual drug exposure remain unknown.

One complete and seven partial remissions among 36 give the reported 22% activity. The [eight checks](checks.csv) distinguish agreement on that total from a liposarcoma denominator of eight in the response paragraph versus nine in Table 1. The trial stopped at 36 assessable participants. Even one more response could not have cleared the final threshold of more than ten among 37. The reported interval is method dependent. A normal approximation gives 8.64–35.80% before rounding.

Table 2 combines nine phase I participants with 35 assessable for blood toxicity in phase II. The cycle count reconciles at 30 plus 162. Grade 3 and 4 granulocyte percentages add to 70, which the abstract associates with phase II. Their integer denominators and rounding remain uncertain. The original table and article require further audit. Crossref returned no indexed update in the checked query. Do not assign the pooled results to EMC.

### How the next reports were selected

From the previous tracker, take all 30 unpaired additions, 14 previously table-reviewed originals lacking paired metadata votes, then 106 originals in frozen linked order. [Catalogue replay](../catalogue.py) tests that selection. [Inputs](roster.csv) include 134 abstracts and 16 title-only records. English was the recorded first language throughout this batch. Other languages remain in scope.

Three pairs of AI readers received 50 records per reader. In order of rank modulo three the pairs were regress and localrt, periart and masslung, maxgraft and twoblood. Readers had separate inputs without partner votes. Shared models and prior exposure to target studies can produce correlated errors. [Votes](votes.csv) and [decisions](decisions.csv) retain 74 pairs tagged other context, 72 uncertain, one clinical primary, one correction and two split clinical decisions. Material flags agreed on 107 absent and 31 possible signals, splitting on 12 others. All 14 disagreements receive explicit next checks. No vote excludes a paper.

The [previous text pattern](../../2026-12-16-emc-safety/screen/check.py) found a signal in 57 of the 68 archived bodies. Separately stored tables or figures added eight more at ranks 31, 33, 36, 37, 40, 42, 43 and 87. Hits include unrelated diseases and common abbreviations. Rank 108 was uncertain on both screens before checking the trial above. Investigate the [ten profiled EMC cases mentioned at 119](https://pmc.ncbi.nlm.nih.gov/articles/PMC2517661/) against the original array dataset and the atypical spelling at 44. Preserve earlier checks on table cases.

Use `python -B check.py` or `python -B check.py DIRECTORY` with lxml and the [archived inputs](sources.json). The replay verifies the normalized input digest, pairings, matches and selected original passages. It cannot replay reader judgment.
