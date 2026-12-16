---
id: DOC-EMC-TABLES-SCREEN-20261216
title: Do table mentions establish that a study included patients with EMC?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Record two separate readings of all 159 reports and preserve disagreements and uncertainties.
scope: One stratum of the initial search, defined before reviewing the tables.
audience: [external reviewers, maintainers]
---

# Do table mentions establish that a study included patients with EMC?

**No.** The explicit name can appear in a list of diagnoses, an exclusion rule, or a report of somebody else's study. [Rank 82](https://pmc.ncbi.nlm.nih.gov/articles/PMC4120440/), for example, marks the diagnosis ineligible for the review in question. [Rank 13](https://pmc.ncbi.nlm.nih.gov/articles/PMC10797984/) instead lists five EMC cases and gives a clinical observation in a separate recurrence table. Both deserve inspection.

## Ascertainment

The [previous location index](../../2026-12-16-emc-systematic/bodies/locations.csv) flags a specific disease name in the table zone in 309 of 1,625 usable article bodies. Select all 159 whose explicit field is exactly T. This field records where the words appear in the archived XML. Abbreviations, historical terms, figures without readable text and supplementary material may carry additional information anywhere. No new exclusions or changes to the [dated protocol](../../2026-12-16-emc-systematic/protocol.md) were made.

- [Roster](../rows/roster.csv) follows the original PMCID index order. [Receipts](../rows/sources.csv) include the original retrieval times, URLs and SHA-256 hashes. Reusing local files does not refresh journal versions. [Locations](../rows/locations.csv) reconstruct 179 occurrences across 173 tables, 144 in cells and 35 in table footers. Table, row and cell numbers are one-based in XML order, including headings. A footer index is the occurrence in that element. An abbreviation elsewhere in the table can identify the relevant row.
- The [locator](../rows/check.py) uses the original normalization and explicit phrase patterns. Raw replay checks every selected file, the table-only zone, the match count within each table, the occurrence total across the file, and the absence of unmatched cross-cell hits. In the full repository it also checks exact membership against the frozen frame.
- The [crosswalk](crosswalk.csv) keeps records, archive versions, prior signals and abbreviated or fusion terms traceable. All 159 were previously pending in the initial inventory. This table screen does not replace the missing abstract reviews. Titles and snippets are insufficient to screen out these studies.

## Reading rules

Six AI readers took 53 papers each. Alpha and beta read ranks 1–53, gamma and delta 54–106, epsilon and zeta 107–159. Each received the same instructions to inspect the relevant tables, headers, footnotes and article context without reading the paired votes or prior classifications. The tasks share a model family and research history. They cannot substitute for human reviewers. [All 318 readings](votes.csv) retain evidence and locators. [Rechecks](resolution.csv) give a lead AI reading after opening each of the 16 differing records. The [decision ledger](decisions.csv) records provisional routing for every report.

| Code | Working interpretation | Reports | With numerical total |
|---|---|---:|---:|
| P | Clinical data, including a clinical cohort naming EMC in a pooled group | 68 | 57 |
| M | Primary specimens, models, imaging or original analyses without linked clinical course | 21 | 21 |
| S | Secondary results or cited series | 19 | — |
| D | Differential, reference list of entities, coding or eligibility only | 49 | — |
| Z | Explicit exclusion or zero in the source | 1 | — |
| U | Uncertain primary status | 1 | — |

The readers agreed on the route for 152/159. Nine of these differed on the count or unit. Agreement on all three fields occurred for 143. **85** reports had two matching P or two matching M routes before lead review. Four additional P placements (57, 66, 76, 79) are conservative referrals for checking. The named condition appears inside an aggregate category. No number for EMC or allocation to an arm follows. Leave actual participation open. Rank 135 needs the registry evidence behind the disease list. Rank 53 gives a competing diagnosis within an external series. Rank 129 retains two entries with uncertain unit. Blank totals are unavailable or inapplicable. Do not treat them as zero.

Use the highest-priority observable role for triage, keeping the original clinical data if a report also includes laboratory or secondary claims. A count can be a set of disjoint assigned cases, examinations, or labeled research materials. It does not guarantee distinct patients, molecular confirmation, treatment exposure, follow-up or response assessment. No clinical or laboratory totals may be added across papers. All routes, including D and Z, remain open to independent screening. Full text and study family reconciliation are outstanding even for selected checks.
