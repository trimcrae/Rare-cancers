---
id: DOC-EMC-CLINICAL-LABEL-CHALLENGE
title: Which diagnosis does a portal user see?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test field semantics, persistence and downstream relevance of the sample-level label discrepancy.
scope: Public cBioPortal documentation, frontend source, study history and selected MSK controls.
audience: [external reviewers, maintainers]
---

# Which diagnosis does a portal user see?

**The detailed label can determine which samples a researcher groups together. Neither the label nor a matching code establishes a patient's pathology.**

The [file specification](https://github.com/cBioPortal/cbioportal/blob/5c23eb8394c87b6d82b0bc208d3685cab8977238/docs/File-Formats.md#L224-L227) defines the detailed field as a subtype of the specified cancer type. It does not require exact correspondence to an OncoTree code. Histology is a separate optional field. A curator could deliberately group different codes. We cannot infer how these labels were generated or whether any grouping was intended to protect privacy.

## A concrete use

The [sample extension code](https://github.com/cBioPortal/cbioportal-frontend/blob/cd2ab62fa4dd7fd6ab57dfc474e803071ff30724/src/pages/resultsView/ResultsViewPageStore.ts#L366-L417) copies the supplied value into the detailed field. The [Cancer Summary code](https://github.com/cBioPortal/cbioportal-frontend/blob/cd2ab62fa4dd7fd6ab57dfc474e803071ff30724/src/pages/resultsView/cancerSummary/CancerSummaryContainer.tsx#L69-L119) defaults to the detailed field when one study is selected and its filtered samples have just one broad cancer type. A single study with several broad types defaults to cancer type. Multiple studies default to study. Users can also [choose the field](https://github.com/cBioPortal/cbioportal-frontend/blob/cd2ab62fa4dd7fd6ab57dfc474e803071ff30724/src/pages/resultsView/cancerSummary/CancerSummaryContent.tsx#L131-L136). This documents a software path. We have not tested a live chart, the deployed version, coverage filtering or displayed counts.

Published methods also show how the field is used. [Ohtsu and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC13848370/) selected upper tract urothelial carcinoma in MSK-MET by the detailed field. A [separate study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13347192/) selected bladder urothelial carcinoma similarly. These are examples from another dataset. There is no basis here to question their findings. An exploratory Europe PMC search for the exact 2023 study identifier retrieved only the [original article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10875331/). It describes adjustment for solid cancer type without identifying the public detailed label as that covariate. The measurements concern clonal hematopoiesis in blood. No change to the published clinical analysis has been demonstrated.

## Adverse checks

- The [original contribution](https://github.com/cBioPortal/datahub/pull/2038) lists both labels and OncoTree codes on its checklist. We found no explanation for the pattern in its description, review or comments. The [initial sample file](https://github.com/cBioPortal/datahub/blob/23a44f95c045d1d40de439ee6426eeaf2595e161/public/msk_ch_2023/data_clinical_sample.txt) already had exactly the same aggregate frequencies for every triple of broad type, code and detailed name across 42,714 rows as the later gene-panel version. That rules out a change introduced solely by the later panel addition.
- In the earlier MSK-IMPACT 2017 file, all five EMCHS rows carried the corresponding extraskeletal myxoid chondrosarcoma name. All 170 LUSC rows carried the squamous name. A fixed rule of the portal that always combines these categories cannot explain the difference between files.
- **Agreement alone can obscure ambiguity.** In the 2020 clonal hematopoiesis data, each of the 3,559 non-small cell lung cancer rows bears both ALUCA and Atypical Lung Carcinoid. All 940 soft tissue sarcoma rows bear ANGS and Angiosarcoma. Both patterns already existed at initial deposit and persisted after [an update addressing cancer type inconsistencies](https://github.com/cBioPortal/datahub/pull/1649). The [2020 paper, Extended Data Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7891089/#T1) reports non-small cell lung cancer for 2,235 plus 1,324 participants, the same total, under the broad name. It reports 984 soft tissue sarcomas, so its category membership cannot be equated with the portal's 940. The example warns against accepting a more specific diagnosis solely because two fields agree.

These are selected checks of file behavior. Cohorts may overlap and no individual linkage was attempted. A defensible research comparison can report changes in the size and composition of **query results**. A claim about actual pathology would require a separately adjudicated clinical source. The [source receipts](sources.json) list retrieval times and hashes. Run `python check.py --download` with network access to compare aggregate data in memory. Running without arguments checks only receipt structure. No individual identifiers are released.
