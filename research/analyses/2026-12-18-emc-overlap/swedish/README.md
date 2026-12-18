---
id: DOC-EMC-SWEDISH28-20261218
title: What do the Swedish transcriptomes show about EMC follow-up?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile the 13 EMC observations in the transcriptomic series with released data and prior Swedish reports.
scope: One retrospective Tier 1 report with separate mixed-cohort checks.
audience: [maintainers, external reviewers]
---

# What do the Swedish transcriptomes show about EMC follow-up?

[Hofvander et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13133608/) include **13 extraskeletal myxoid chondrosarcomas (EMC)** among 704 tumors. Nine have interpretable metastasis follow-up. The [clinical worksheet](https://pmc-oa-opendata.s3.amazonaws.com/PMC13133608.1/ccr-25-3740_supplementary_table_s1_suppts1.xlsx) agrees with the [released event data](https://github.com/JakobHofvander/Transcriptomic_subgroups_in_soft_tissue_tumors_correlate_with_morphologic_subtype_genomic_features/blob/v1.0.1/source_data/meta_data.txt) in all 13. Four missing records remain unknown.

| Sample | First metastasis from diagnosis | Additional observations |
|---|---|---|
| 536-00 | At diagnosis | Further Met entries at 91 and 143 months, DoD at 152 |
| 5149-18 | 5 months | DoD at 38 months. FUS::NR4A2 confirmed by RT-PCR according to S3 |
| 4840-13 | 28 months | No evidence of disease at 98 months |

The other six informative records were censored between 15 and 120 months. One records local relapse at 56 months. A different tumor was sampled at local recurrence without follow-up timing. The worksheet leaves DoD and AwD undefined. Preserve the original codes. These observations cannot establish an EMC survival rate, a treatment effect or a prognostic difference by fusion.

## Which samples belong together?

S4 counts all 13 as fusion positive, including a single PCR rescue. Twelve have retained calls in S3. Only 3371-22 lacks one, making it the likely rescue if identifiers are stable. S2 also contains 4714-22 with TAF15::NR4A3 outside the clinical and analysis rosters. The similarly named 4716-22 has different breakpoints. A second unmatched S2 key belongs to rhabdomyosarcoma. Keep 13 patients and request a specimen map before assigning the rescue or counting another case. Restrict an NR4A3-only analysis to the appropriate group, excluding 5149-18.

The [earlier diagnostic series](https://doi.org/10.1158/1078-0432.CCR-24-0384) is cited as background. Clinical and molecular features do not establish identity with 44, 107 or 263 in the [expanded cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC11592761/). The older Mitelman links warrant separate patient reconciliation. The [2002 series](https://pubmed.ncbi.nlm.nih.gov/12378528/) and [HSPA8 report](https://pubmed.ncbi.nlm.nih.gov/28383167/) corroborate partner types only. The [rare variant series](https://pubmed.ncbi.nlm.nih.gov/41755350/) also reports FUS::NR4A2. Priority and patient overlap remain open.

## What changes for readers?

All four EMC samples tested by the classifier retained their diagnoses. All 13 silhouette scores reproduce after grouping myxoma and leiomyosarcoma by original diagnosis. The supplied notebook uses column names missing from the released matrix. The replay uses the published diagnosis rule. The mixed analysis has three conflicts across methods, figures and [released scripts](https://github.com/JakobHofvander/Transcriptomic_subgroups_in_soft_tissue_tumors_correlate_with_morphologic_subtype_genomic_features/tree/v1.0.1/R_scripts). The code specifies a single tenfold validation and 100 bootstrap replicates where the methods describe five repeats and 1,000 replicates. Figure S8A gives 531, its displayed groups sum to 530, and the deposited data provide 430 complete records with 131 events. None changes a documented EMC event. Preserve original model outputs and execution logs as the evidence needed for resolution.

## Audit trail

AI assessment on 18 December 2026 under amendment 3. Human adjudication pending. Published online 9 February and in print 1 May 2026. Crossref and Europe PMC yielded no linked correction. The apparent preprint link is an AACR supplement collection. The single indexed citing [review](https://doi.org/10.3389/frai.2026.1917442) discusses multimodal classification and prognosis generally in its table and section 4.2. No propagation of these particular issues was identified.

The direct Zenodo requests failed. DataCite linked [release 17866629](https://doi.org/10.5281/zenodo.17866629) to the archived GitHub tag used here. Mitelman search pages and Europe PMC abstracts did not establish original case mappings. Reopen on a corrected roster, laboratory crosswalk, historical case tables or original model files. See [checks](checks.csv) for case details, [coverage](coverage.csv) for locations and [sources](sources.json) for exact queries and hashes. Run `python check.py` offline or `python check.py ../raw` with cached sources, NumPy, SciPy and openpyxl for independent calculations.
