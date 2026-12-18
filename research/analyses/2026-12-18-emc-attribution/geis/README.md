---
id: DOC-EMC-RT-ATTRIBUTION-20261218
title: Which disease do the radiation results describe?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Identify the population and denominator behind clinical summaries.
scope: Selected passages and references in 18 records.
audience: [maintainers, external reviewers]
---

# Where the tumor type changes

The [Turin copy](https://hdl.handle.net/2318/2103410) of the [2024 review](https://pubmed.ncbi.nlm.nih.gov/39099398/) resolves the [previous question](../../2026-12-18-emc-horizons/README.md). Section 3.2.1.1.2 supports adding an explicit disease label before reference 110. The missing transition leaves room for misunderstanding. We cannot establish what the writers intended.

| References | Source evidence | Reading for the correction table |
|---|---|---|
| 52, 99 | [Yang](https://pmc.ncbi.nlm.nih.gov/articles/PMC8274330/) and [the cell study](https://pubmed.ncbi.nlm.nih.gov/33914890/) | Mixed histology and laboratory results do not establish the EMC radiosensitivity ranking. Resolve the 217 versus 218 samples and the 195 reported as 84% separately. |
| 107 | [TRASTS](https://doi.org/10.1200/JCO.2020.38.15_suppl.11514) | The 23 of 43 good pathological responses concern myxoid liposarcoma. The preceding sentences identify this correctly. |
| 108–109 | [Bishop Fig 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) and [Stacchiotti ref 53](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) | One EMC comparison favors combined treatment for local control. The second source cites the first. They do not supply independent treatment effects. |
| 110–114 | [Haas](https://pmc.ncbi.nlm.nih.gov/articles/PMC7318349/) and [site-specific cohort](https://pubmed.ncbi.nlm.nih.gov/31805515/) plus three surgical sources | Solitary fibrous tumor (SFT) or hemangiopericytoma. Separate the retrospective comparisons from individual resections. |
| 115–116 | [Definitive RT subgroup](https://pubmed.ncbi.nlm.nih.gov/29859795/) and [review §7.4 ref 180](https://pmc.ncbi.nlm.nih.gov/articles/PMC10742263/) | SFT. The 93% includes stable disease. The original abstract gives 67% objective response and 87.5% five-year survival. Recover the full report before endorsing the composite or the statement about size. |

Neither the text nor the indexed reference list identifies [ESTRO MO-0147](https://user-swndwmf.cld.bz/ESTRO-2022-Abstract-Book/136/) as the basis for that EMC passage. The author matches concern STRASS. No evidence here of repeating the lower recurrence-free survival wording. Preserve the difference between local control and an endpoint that also counts death.

## Which patients developed metastatic disease?

[Brodsky](https://pubmed.ncbi.nlm.nih.gov/36825763/) reports 26/44 ever metastatic. The [2025 review §8.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) introduces a local-treatment condition. This revisits [panrev-15](../../2026-12-17-emc-panels/evidence.csv) under the same root. If the ten outside the initial locoregional group all had metastases and are included in 26, then 16/34 developed metastases later. Even if all 11 metastatic recurrences are included in 16, at least five are outside those eleven. A local recurrence can precede distant disease. Patients may also differ in surgical eligibility. **No missing patient or postoperative rate follows from this comparison.** Check the operative denominator, first-event rules and full trajectories before replacing any estimate. The [elderly SEER preprint](https://doi.org/10.21203/rs.3.rs-6225324/v1) cites Brodsky for a different question.

See [checks](checks.csv) for locators and [receipts](sources.json) for the original URLs including the direct Turin download. Some metadata and correction endpoints returned rate limits or empty bodies. No conclusion about absence of later corrections. All 18 records remain partial. Run `python -B check.py` and optionally supply the source directory. The assertions verify calculations and provenance. Clinical interpretation needs independent human review.
