---
id: DOC-EMC-DATAHUB-REUSE
title: Does using a name instead of a code change the research result?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check how record selection changes a measurable summary of the same blood sequencing file.
scope: Public msk_ch_2023 export, exact filters and exploratory thresholds.
audience: [external reviewers, maintainers]
---

# Does choosing a name instead of a code change the result?

**Yes, even with the same blood sequencing data and the same dictionary.** In this file, looking for Ewing sarcoma by code selects 118 samples, 16 with a mutation entry. Using its detailed name selects 452, of which 76 have an entry. The two summaries differ by 3.25 percentage points. All 118 selected by code are also in the larger set. The latter includes ten records with an EMC code.

The measure is deliberately simple. Did a sample occur at least once in the [public mutation file](https://github.com/cBioPortal/datahub/blob/d5f07cdbc33a25089222f91c6ec07a972da783a4/public/msk_ch_2023/data_mutations.txt)? This is a consistency test of the dataset. It measures neither the prevalence of a disease nor how often a tumor carries a mutation. The samples are blood specimens. A missing entry cannot establish that an individual had no blood cell clone. Panel content, detection limits and release criteria can matter.

| Dictionary name | Selected by code | Selected by detailed name | In both sets | With a file entry by code | With a file entry by name |
|---|---:|---:|---:|---:|---:|
| Extraskeletal myxoid chondrosarcoma | 10 | 0 | 0 | 2 / 10 | No records |
| Ewing sarcoma | 118 | 452 | 118 | 16 / 118 | 76 / 452 |
| Sclerosing epithelioid fibrosarcoma | 12 | 1,769 | 12 | 1 / 12 | 504 / 1,769 |

The examples were selected after inspecting the label discrepancy but before reading mutation entries. None identifies the correct diagnosis. We made no comparison between drugs or between independent patients.

## Check across diagnoses

We matched each unambiguous, unique dictionary name to its code. Within the same sample table we selected records using an exact code and, separately, an exact detailed name. We included all dictionary entries with 20 or more records in at least one selection. The two small sarcoma examples remain visible separately even when they do not meet the rules for a comparison. We suppressed file-entry counts for selections under ten.

| Minimum per filter | At least one set qualifies | Different records selected | Empty name selection | Both sets qualify | Median absolute gap | Largest gap | Gap at least 5 points |
|---|---:|---:|---:|---:|---:|---:|---:|
| 20 | 187 | 183 | 144 | 34 | 1.84 | 12.42 | 9 |
| 50 | 126 | 123 | 89 | 29 | 1.80 | 10.97 | 7 |
| 100 | 76 | 75 | 46 | 23 | 1.49 | 10.97 | 6 |

The last three columns use only categories where both sets qualify. Each category gets one vote. A gap is the absolute difference in percentage points between the two fractions of selected samples appearing in the mutation file. For an empty selection the fraction is undefined. The 50, 100 and five-point thresholds are exploratory sensitivity checks. We chose them after inspecting results. Categories can share records when filters differ. Do not add them as independent groups or interpret gaps as biological differences.

Exact name matching is sensitive to changes in vocabulary and grouping practices. A missing name can reflect broad grouping or an alias. The [same file's conflicting named branches](../labels/README.md) and the [source controls](../compare/README.md) test additional explanations. No clinical gold standard is available.

## Reproduction

The [sequenced case list](https://github.com/cBioPortal/datahub/blob/d5f07cdbc33a25089222f91c6ec07a972da783a4/public/msk_ch_2023/case_lists/cases_sequenced.txt), sample identities and panel matrix agree on 42,714 unique samples. All 30,075 mutation rows map to the sample set, representing 15,845 different samples. We used each sample once per selection regardless of the number of entries.

Run `python check.py` for an offline reconciliation of the [table](selections.csv) to the aggregate clinical data and to recompute the summary. Run `python check.py --fetch` for full re-extraction from pinned public files, or `python check.py --raw DIR [DIR ...]` using the file keys in [sources.json](sources.json). The clinical file and mutation records are processed in memory. We retained no sample or patient identifiers in the output.
