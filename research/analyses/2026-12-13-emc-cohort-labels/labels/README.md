---
id: DOC-EMC-CH-CLINICAL-LABELS
title: Different diagnosis fields select different records in one public study
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Reproduce a diagnosis-field discrepancy and identify its consequences for rare cancer searches.
scope: The msk_ch_2023 clinical sample export, matching API attributes, portal terminology and original article.
audience: [external reviewers, maintainers]
---

# Different diagnosis fields select different records in one public study

**A reader searching the detailed diagnosis for extraskeletal myxoid chondrosarcoma (EMC) would find zero records. Searching the corresponding diagnosis code finds ten.** All ten say “Ewing Sarcoma” in the detailed field. In the [portal dictionary](https://www.cbioportal.org/api/cancer-types?pageSize=5000), [EMCHS](https://www.cbioportal.org/api/cancer-types/emchs) denotes EMC, a child of chondrosarcoma. [ES](https://www.cbioportal.org/api/cancer-types/es) denotes Ewing sarcoma, on a different branch. These are discordant metadata. This audit cannot establish an individual diagnosis.

## Why the search field matters

We counted exact selections on the [distributed clinical sample file](https://github.com/cBioPortal/datahub/blob/d5f07cdbc33a25089222f91c6ec07a972da783a4/public/msk_ch_2023/data_clinical_sample.txt) from a study of clonal hematopoiesis. The samples are matched blood specimens. A label identifies the associated cancer, not a biopsy of that cancer.

| Dictionary diagnosis | ONCOTREE_CODE | Records by code | Records by CANCER_TYPE_DETAILED | In both selections |
|---|---|---:|---:|---:|
| Extraskeletal Myxoid Chondrosarcoma | EMCHS | 10 | 0 | 0 |
| Ewing Sarcoma | ES | 118 | 452 | 118 |
| Sclerosing Epithelioid Fibrosarcoma | SEF | 12 | 1,769 | 12 |

The effect extends beyond EMC. Of 453 records in the broad Bone Cancer group, 452 carry the same detailed name, Ewing Sarcoma. The group contains 20 codes. Of 1,770 in Soft Tissue Sarcoma, 1,769 carry a single detailed name, Sclerosing Epithelioid Fibrosarcoma. That group contains 46 codes. The examples are selected for illustration after checking the file. They cannot estimate prevalence across other studies.

## All 42,714 records

The [full cross-tabulation](cross-tab.csv) retains all combinations of the three fields. The [dictionary snapshot](terms.json) maps each uppercased portal identifier to its name and parent. The screen uses the portal hierarchy available on the retrieval date. This is a metadata consistency test. A different terminology release or a deliberate grouping could explain some differences.

| Classification, applied in this order | Records |
|---|---:|
| Code or detailed label missing | 412 |
| Code absent from dictionary | 1,097 |
| Detailed label exactly matches the code's name | 22,619 |
| Detailed label absent from dictionary | 2,029 |
| Detailed label maps to more than one code | 566 |
| One term is an ancestor of the other | 2,993 |
| Different terms with neither an ancestor of the other | 12,998 |

For the last group, the text is an exact and unique dictionary name and both terms can be placed in the hierarchy. These 12,998 rows warrant review. This is **not** an estimate of diagnostic errors. The code itself can be wrong. We do not infer correct diagnoses by majority, silently remap records or claim how the portal user interface constructs cohorts.

The [initial June 2024 file](https://github.com/cBioPortal/datahub/blob/23a44f95c045d1d40de439ee6426eeaf2595e161/public/msk_ch_2023/data_clinical_sample.txt) and the later snapshot agree across all original fields. The later file adds a gene panel. The live study API also returns the same 42,714 codes and 42,302 nonempty detailed labels when matched by sample. These are alternative distributions of the same data. They do not independently validate the diagnoses.

## Scope of the original research

[Stonestrom and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC10875331/) studied changes in blood cell clones and the risk of later blood cancers. They adjusted for solid cancer type. Their [supplementary workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10875331.1/BLOODA_ADV-2023-011262-mmc2.xlsx) reports broad categories in Table S2 and in the first column of the ch_data sheet. Of 39,510 rows there, 268 say Bone and none contain the word sarcoma. The workbook covers an analysis subset and uses a different field. No evidence here demonstrates that the published risk estimates used the discrepant detailed labels. These data provide no lung tumor response measurements.

For research reuse, inspect both fields before selecting a cohort, record disagreements and seek a source-verified mapping from the data maintainer. Until the mapping is resolved, exclude uncertain records from claims that require a confirmed diagnosis.

## How to verify

Run `python check.py` to reproduce the counts from the aggregate files. Run `python check.py --fetch` with Python 3.12 and openpyxl to verify the original files, API values and workbook over the network, or `python check.py --raw DIRECTORY` using files named by the keys in [source receipts](sources.json). Hash checks intentionally stop on changed responses, including a change in API ordering. The downloadable aggregates contain no sample or patient identifiers.

## Additional study controls

An identical comparison restricted to labels with one dictionary code gives 12,998 different-branch pairs among 38,570 eligible records. This version also excludes 40 exact matches whose name has multiple codes. It yields zero different-branch pairs among 22,556 eligible records from msk_ch_2020 and 25,040 from msk_chord_2024. These are exploratory controls. The [2020 counterexample](../compare/README.md) shows how concordant fields can still erase distinctions. Run `python comparators.py` for the saved counts or add `--fetch` to verify the input tables. See [source tables](comparators.json).
