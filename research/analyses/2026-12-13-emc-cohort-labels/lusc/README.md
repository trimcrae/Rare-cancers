---
id: DOC-EMC-CPTAC-SQUAMOUS-CHECK
title: A whole study with conflicting lung cancer labels
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check a non-EMC comparison against primary evidence and the live portal.
scope: Public CPTAC lung squamous study and corresponding cBioPortal data.
audience: [external reviewers, maintainers]
---

# A whole study with conflicting lung cancer labels

**All 108 rows carry the code LUSC alongside “Lung Adenocarcinoma” in both cancer name fields.** The [frozen file](https://media.githubusercontent.com/media/cBioPortal/datahub/d5f07cdbc33a25089222f91c6ec07a972da783a4/public/lusc_cptac_2021/data_clinical_sample.txt) and the [public portal](https://www.cbioportal.org/api/studies/lusc_cptac_2021) agree on these counts. Each pathology assessment mentions squamous cell carcinoma. One raises possible adenosquamous histology with a dominant squamous component. On December 13 we compared the four fields separately through the API, with matching value counts. The API and file represent linked releases.

[Satpathy and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC8475722/) describe 108 primary lung squamous tumors and 99 adjacent normal tissues. The paragraph beginning “For samples with low TP63 status” describes one predominantly squamous adenosquamous tumor. The [import notes](https://github.com/cBioPortal/datahub/blob/d5f07cdbc33a25089222f91c6ec07a972da783a4/public/lusc_cptac_2021/README.md) identify Table S1B as the clinical source. We could not retrieve that workbook through the PMC archive and did not compare individual specimens.

The discrepancy was present in all five historical file versions checked, including the [initial import](https://github.com/cBioPortal/datahub/pull/1522). A targeted search of six Datahub issues and that pull request did not find a prior report of this specific discrepancy. [Issue 1590](https://github.com/cBioPortal/datahub/issues/1590) concerns a database import failure. This search cannot establish priority.

A researcher selecting lung adenocarcinoma by either name would include this entire squamous study. This is a cohort-level inconsistency. It does not establish 108 pathology mistakes or a common cause with other studies. [Source links, search scope and aggregate checks](sources.json)
