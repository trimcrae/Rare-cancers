---
id: DOC-EMC-DATAHUB-LABEL-SCOPE
title: How often does one detailed diagnosis span multiple codes?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check whether the coding pattern in msk_ch_2023 is typical among readable public sample files.
scope: Public cBioPortal Datahub sample tables at a fixed commit.
audience: [external reviewers, maintainers]
---

# How often does one detailed diagnosis span multiple codes?

**One study stood out.** In msk_ch_2023, 32 of 48 broad cancer categories containing multiple OncoTree codes had just one detailed label. Across 164 other readable studies, none of 581 comparable categories had this pattern. A category here means one study and broad cancer type. The comparisons concern data fields. They cannot establish a patient's true diagnosis or the reason for a mapping.

| Check | msk_ch_2023 | Other studies |
|---|---:|---:|
| All categories with at least two codes | 32 / 48 | 0 / 581 |
| Categories with at least ten codes | 13 / 20 | 0 / 62 |
| At least two codes, retaining every nonblank placeholder | 32 / 48 | 1 / 583 |

The one comparator in the last row reflects missing information. In msk_access_2021 the codes UNK and UNKNOWN share NA in both name fields. Three of the 32 in the first row repeat the broad category name itself. Others use a specific name. For example, 19 breast cancer codes share Breast Invasive Ductal Carcinoma. A shared label could reflect deliberate grouping. These are flags for checking source definitions.

**The bone cancer category is outside that 32.** It has two labels across 20 codes. The discrepancy involving EMC instead belongs to the wider pattern of multiple codes sharing a detail even when other labels also occur. Across the entire file a single detailed name can span 46 distinct codes. The largest such count in any other readable file was four in msk_impact_2017.

## EMC check

[Sample counts by code and name](labels.csv) separate EMCHS from the generic myxoid chondrosarcoma code MYCHS. Of 105 rows with EMCHS, 94 have the corresponding detailed name, ten in msk_ch_2023 say Ewing Sarcoma and one in a cell-line study lacks a detailed label. Sample records may overlap across studies. A name without the code, a cell line and a human tumor sample are not interchangeable observations.

## Design and limits

The [fixed Datahub tree](https://github.com/cBioPortal/datahub/tree/d5f07cdbc33a25089222f91c6ec07a972da783a4/public) contained 507 public study directories, each with data_clinical_sample.txt. We reused 39 cached files and recovered 427 others. The remaining 41 supplied only file pointers on the routes checked and include recent MSK and sarcoma cohorts. The [manifest](manifest.json) lists all studies, pointer hashes and missing files. We checked each file's SHA-256 and size against its Git LFS pointer using the tree's Git blob hash. This covers the Datahub snapshot. Other releases and live portal displays may differ.

Among 466 readable files, 429 supplied at least one usable pair of ONCOTREE_CODE and CANCER_TYPE_DETAILED. Of those, 178 had multiple codes. **No entire file with multiple codes had one detailed label.** The [analysis plan and refinement](plan.txt) document the exploratory comparison within CANCER_TYPE, added after examining early file-level counts. We required usable values for all three fields and two or more codes per category. We normalized case and whitespace and excluded blanks and specified placeholders. Categories of different sizes are not exchangeable and studies may share samples. These counts cannot estimate the frequency of incorrect diagnoses.

[Study totals](studies.csv) · [Categories](strata.csv) · [Placeholder sensitivity](sensitivity.csv) · [Code](audit.py)

Run `python audit.py` for offline checks. For a full recount append directories containing the pinned files as STUDY_clinical_sample or STUDY/data_clinical_sample.txt. Only sample-level public clinical files are needed. The script exports no personal identifiers.

For the 466 archived files, `python download.py --fetch CACHE` retrieves missing source tables into a separate directory outside Git, checks each size and hash, then runs both the broad-category and hierarchy analyses. The files total about 59 MB. Omit `--fetch` to use only local copies. Use the individual [live API check](../api/README.md) for the 41 studies whose pinned data files could not be downloaded.
