---
id: DOC-EMC-BLADDER-COMPARATOR
title: Matching counts can hide different sets of samples
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check whether equal group totals mask differences in which samples a query retrieves.
scope: All 130 sample records in bladder_columbia_msk_2018, a comparator outside EMC.
audience: [external reviewers, maintainers]
---

# Matching counts can hide different sets of samples

**Both fields select eight upper tract records. They share only one.** We examined all 130 rows of a [frozen public clinical table](https://media.githubusercontent.com/media/cBioPortal/datahub/d5f07cdbc33a25089222f91c6ec07a972da783a4/public/bladder_columbia_msk_2018/data_clinical_sample.txt). BLCA and UTUC are separate types under the same bladder branch of the vocabulary.

| OncoTree code | Detailed bladder name | Detailed upper tract name | Total |
|---|---:|---:|---:|
| BLCA | 115 | 7 | 122 |
| UTUC | 7 | 1 | 8 |
| Total | 122 | 8 | 130 |

In the 14 discordant rows, the tissue field says bladder for all seven BLCA rows and upper tract for all seven UTUC rows. All 14 represent experimental models. They comprise six organoids, three cell lines, two patient-derived xenografts, two xenograft-derived cell lines and one other xenograft. No biopsy or resection row was discordant.

[Lee and colleagues, Human specimens and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5890941/) describe bladder resections and two xenograft lines established from nephroureterectomies. This supports multiple sources of tissue. It does not validate any individual assignment. The [metadata](https://www.cbioportal.org/api/studies/bladder_columbia_msk_2018/clinical-attributes) give no rule for choosing between code and detailed name. Tissue site might have been copied from related fields. The [study API](https://www.cbioportal.org/api/studies/bladder_columbia_msk_2018) gives the same sample count and the [two clinical queries](sources.json) give the same separate totals. We did not join individual API records or infer their overlap from totals.

## Exploratory consequence

After seeing the discordance we calculated the unweighted median of the supplied nonsynonymous tumor mutation burden field in each group. All 130 rows had both labels and a finite numeric value. None was excluded.

| Selection | Upper tract, 8 records | Bladder, 122 records |
|---|---:|---:|
| Code | 11.74 | 13.70 |
| Detailed name | 57.74 | 12.72 |

The ordering reverses. This is a post hoc sensitivity check on sample selection. The values are as supplied, without standardization across assays. Models can share donors, and the smaller group contains just eight records. We did not link individuals, estimate independent patient counts or test a biological difference. This example cannot support a clinical comparison or estimate how often such a reversal occurs.

[Aggregate results](counts.json) · [Retrieval details and marginal counts](sources.json) · [Check](check.py). Run `python check.py` to check the saved aggregates or add the original sample file path to rederive the counts and medians. No individual identifiers are needed in the computation or output.
