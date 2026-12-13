---
id: DOC-EMC-LIVE-CLINICAL-CODES
title: What the live portal shows for 41 studies missing from the file comparison
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check the scope of diagnosis-field findings when a fixed-release sample table cannot be recovered.
scope: Three clinical attributes in 41 live cBioPortal studies plus the sample lists, distinct from the fixed files.
audience: [external reviewers, maintainers]
---

# What the live portal shows for the 41 remaining studies

**Two additional groups have multiple codes sharing one detailed name.** Both have plausible terminology explanations. Neither involves extraskeletal myxoid chondrosarcoma (EMC). The two findings limit any claim that shared names are unique to the original study.

We examined all 41 study IDs for which the [fixed Datahub tree](https://github.com/cBioPortal/datahub/tree/d5f07cdbc33a25089222f91c6ec07a972da783a4/public) supplied file pointers without accessible data on the routes tested. The [live API](https://www.cbioportal.org/api/studies?pageSize=3000) data on December 13, 2026 can differ from a file release. These observations stay separate from the file-based comparison.

## Results

| Level checked | Eligible | One detailed name |
|---|---:|---:|
| Entire studies with at least two codes | 26 | 1 |
| Study and broad category with at least two codes | 126 groups in 26 studies | 2 |
| Study and broad category with at least ten codes | 29 groups in 6 studies | 0 |

Both rules for excluding missing data gave these counts. Across the 41 studies, the largest number of distinct usable codes under one detailed name within a study was four. See [all combinations](counts.csv) and [eligible categories](groups.csv).

- [Colorectal cancer study](https://www.cbioportal.org/study/summary?id=crc_orion_2024). All 74 records say Colorectal Adenocarcinoma, including 59 COAD, seven COADREAD and eight READ. In the [portal dictionary](https://www.cbioportal.org/api/cancer-types?pageSize=5000), COAD and READ are children of COADREAD. The detailed name corresponds to the shared parent. This is also the only entire study meeting the one-name criterion.
- [Pediatric tumor models](https://www.cbioportal.org/study/summary?id=pancan_pdx_uthsa_2023). Two records in the Mesothelioma category say Pleural Mesothelioma. One uses PLMESO and the other PLEMSO. PLMESO maps to that diagnosis. The dictionary we retrieved lacks PLEMSO. We cannot establish the reason for this spelling difference.

In [MSK-IMPACT 50K](https://www.cbioportal.org/study/summary?id=msk_impact_50k_2026), all 15 EMCHS samples, representing 13 distinct patient keys, have the corresponding detailed diagnosis. Five MYCHS entries say Myxoid Chondrosarcoma. They remain separate because the generic name does not establish an extraskeletal origin. No other labels in these three fields matched the EMC terms in [the code](check.py). No diagnosis was adjudicated clinically. Do not add patient totals across studies.

## Coverage and reproducibility

We fetched each study's sample list and joined ONCOTREE_CODE, CANCER_TYPE_DETAILED and CANCER_TYPE by sample key within study, checking the patient key for consistency. A response of 50,000 records triggered another page. All four MSK-IMPACT 50K requests required two pages. We checked for duplicate samples across pages, repeated attribute values and attributes outside the sample list.

Across 81,451 sample records, 81,183 had both a usable code and detailed name. Of 41 studies, 39 had at least one such pair. The breast_msk_cfdna_2026 API returned none of the three attributes, and prad_msk_2025 lacked codes. In nfib_ctf_biobank_2025 the study summary lists 38 samples while the sample endpoint and all three attribute endpoints have 68 unique sample keys. Both the [all samples list](https://www.cbioportal.org/api/sample-lists/nfib_ctf_biobank_2025_all/sample-ids) and the [sequenced list](https://www.cbioportal.org/api/sample-lists/nfib_ctf_biobank_2025_sequenced/sample-ids) select the same 38 records flagged as sequenced in [the detailed sample response](https://www.cbioportal.org/api/studies/nfib_ctf_biobank_2025/samples?projection=DETAILED&pageSize=5000). We used the returned sample records. All 68 have the same code and are outside the multiple-code denominator.

We normalized case and whitespace, omitting the same 16 missing-value strings as in the file comparison. The sensitivity check excluded only blanks. Records entered a broad group only if all three fields were usable. Counts group samples rather than independent patients or biological specimens. Release differences, coding conventions or the use of a broad parent name can affect these comparisons.

Run `python check.py` with Python 3.12 to verify the group counts. Add `--raw DIRECTORY` for a directory containing the API responses named by the page keys in [the receipts](sources.json), or `--fetch` to request the pages again. Add `--manifest PATH` to compare the study set to the fixed file analysis's manifest.json. Source checks stop on changed hashes, which can occur with live data or a change of response order. Exact patient-key counts require the source checks. No individual identifiers are distributed.
