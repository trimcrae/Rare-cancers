---
id: DOC-EMC-LUNG-OTHER-COHORTS
title: Additional EMC specimens and fusion partners
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Check for independent cohorts and possible confounding by the NR4A3 fusion partner.
scope: Public human data on biopsy location, metastasis and pazopanib response in sarcoma.
audience: [external reviewers, maintainers]
---

# Can a second cohort separate lung sampling from fusion partner?

Exploratory follow-up, 12 December 2026. I found **no second verified, openly usable EMC comparison** with biopsy organ and RNA abundance in both lung and nonlung specimens in this search. Missing site labels leave the question open. The strongest additional data show why preserving the biopsy organ, molecular diagnosis and patient identifier together matters.

## A specimen-level check and a data discrepancy

[Gounder et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9200814/) published 7,494 sarcoma samples. I joined all rearrangements in [Supplementary Dataset 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9200814.1/41467_2022_30496_MOESM2_ESM.xls) to the clinical sheet by the workbook's de-identified ID. All 75 records with a final diagnosis of extraskeletal myxoid chondrosarcoma (EMC) had exactly one of the two common NR4A3 partners. The final diagnoses use molecular information, so this agreement cannot estimate diagnostic accuracy.

| Reported NR4A3 partner | Lung | Soft tissue | Other known tissue | Unknown | Total |
|---|---:|---:|---:|---:|---:|
| EWSR1 | 15 | 33 | 14 | 1 | 63 |
| TAF15 | 1 | 7 | 4 | 0 | 12 |

One EWSR1 soft-tissue specimen also had an NR4A3–SASH1 call. Count it once. The remaining NR4A3 call outside this group involved PGR in a record labeled leiomyosarcoma. Rearrangements alone do not demonstrate expression. Pleura and chest wall were kept separate from lung.

Among known tissue labels, lung accounted for 15/62 EWSR1 versus 1/12 TAF15 samples. The conditional odds ratio is 3.47 (exact 95% interval 0.43 to 161.03, two-sided Fisher p = 0.443). Restricting to lung versus soft tissue gives 3.13 (0.35 to 152.81). Excluding the dual-call sample gives 3.54 (0.44 to 164.53) among known sites. Sparse, selected clinical samples support either direction. These intervals assume independent records. Distinct IDs do not guarantee distinct donors. There is no linked primary/metastatic designation, gene abundance or pazopanib response in these two sheets. The counts describe submitted tissues. They cannot tell us which tumors spread to the lungs or respond to treatment.

**Use the original workbook for this join.** In the [pinned cBioPortal datahub copy](https://github.com/cBioPortal/datahub/tree/a022eca324072ce6575586e5ea5fda305fc90a90/public/sarcoma_msk_2022), all 7,494 clinical tissue labels and all 75 EMCHS memberships agree with the workbook by numeric ID. But zero of those 75 IDs intersect the 77 NR4A3 events in its structural-variant file. The 3,771 rearrangement rows have consecutive ID suffixes 4–3,774, while the workbook uses 3,182 distinct IDs with repeated observations. In row order 3,756 gene pairs match exactly and only one ID does. The earlier structural file checked also has sequential IDs. This is consistent with a linkage defect in these file snapshots. It does not establish an error in the authors' analysis or in other studies. Do not repair IDs from row position. Ask maintainers to compare the source keys before using those specific downloads for specimen-level associations.

Run `python audit.py` with Python 3.12, xlrd 2.0.1 and SciPy 1.17.0. It fetches and verifies four pinned public files in memory. Compare output to [results.txt](results.txt). The counts use the original workbook exclusively.

## Alternative explanation from fusion biology

[Brenca et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6766969/) list seven EWSR1 and five TAF15 tumors. All 12 tumor locations in Table 1 are leg, groin or buttock. They already report differences in blood-vessel biology by partner. I compared their Table S1b (100 genes in each direction, TAF15 relative to EWSR1) with the pilot's three lists by exact gene symbol. The broad list shared five genes, three with the same sign. The vascular list shared only COL4A3, with opposite sign. The partial-response versus progression list shared 13 genes, ten with the same sign. No uniform direction across panels emerges. Selected top lists discard most genes, overlap between patients is unresolved and the sign of a published fold change is not a clinical outcome. These results neither establish nor rule out confounding by partner.

Run `python overlap.py` with openpyxl 3.1.5 from this directory and [the pilot inputs](../inputs/). See [overlap.txt](overlap.txt) for all shared symbols. An unrelated sheet may issue a print-area warning.

## Additional evidence coverage

I looked for patient tumor RNA abundance linked to the organ actually sampled. I kept primary site, distant relapse and cell cultures separate. This search used NCBI GDS, SRA, BioProject, Europe PMC and cBioPortal alongside the repository evidence index. Searches included extraskeletal myxoid, chordoid sarcoma, NR4A3, EWSR1 and TAF15, and broader sarcoma and metastatic cancer series. These checks are limited by indexing and do not resolve every paper's sample provenance.

| Source | Status for this analysis and outstanding limits |
|---|---|
| [MET500](https://www.cbioportal.org/study/summary?id=metastatic_solid_tumors_mich_2017) and [Davis](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/) | Verified pilot evaluation reused. Five EMCHS codes include the four matched records and MO_1023, retained only in sensitivity analysis. MO_1329 has a broader MYCHS code and humerus primary. Do not promote it to confirmed EMC. Reanalyses of Davis specimens add no independent donor evidence. |
| [Hofvander](https://doi.org/10.5281/zenodo.17866629) | Evaluated public metadata. All 13 EMC rows in the expression metadata lack a sampled-organ field. Supplementary Table S1 supplies some primary locations but no organ for later metastases. See the [separate follow-up analysis](../hofvander/README.md). The [previous assessment](https://github.com/trimcrae/Rare-cancers/blob/014ae10c1dbde0263be83bea0ac44b532b6f48e3/research/autonomy/atlas-hofvander-validation-2026-09-06/result.md) retained nine primary tumors after recurrence and overlap checks. Metastasis during follow-up cannot identify biopsy site. |
| [Thai cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374579/), PRJNA1357027 | Evaluated. All 12 locations in Table 1 are limb, buttock or trunk. The mention of pulmonary biopsies concerns reused Michigan cases. GSE6481 has no verified EMC group. |
| [GSE24369](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE24369), [GSE4303](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE4303), [GSE28866](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE28866), [GSE43632](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE43632) | Evaluated GEO sample metadata for 6, 10, 4 and 1 matching records. No individual lung-versus-nonlung crosswalk. Sample 168-97 in the last series also appears in Hofvander. No donor counts summed. Further historical site crosswalks remain unavailable in this check. |
| [POG570](https://www.cbioportal.org/study/summary?id=pog570_bcgsc_2020), [TCGA SARC](https://www.cbioportal.org/study/summary?id=sarc_tcga_pan_can_atlas_2018), [MSK/Broad](https://www.cbioportal.org/study/summary?id=sarc_mskcc), [PCAWG](https://www.cbioportal.org/study/summary?id=pancan_pcawg_2020) | Evaluated all sample clinical metadata (570, 255, 207, 2,922 respectively). No explicit EMC label. PCAWG has two MYCHS codes but both histology fields say chondromyxoid fibroma. Generic sarcoma labels could conceal additional cases. |
| [GSE213065](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE213065), [GSE80126](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE80126), [GSE299349](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE299349) | Unsuitable. No EMC tissue label among the 87 first-series samples. GSM2113301 and GSM9037837 are cultures. |
| Original trial, controlled sequencing cohorts and unresolved historical labels | Unavailable or pending assessment. Obtain a published or authorized specimen crosswalk between biopsy organ, partner, abundance and response. Reopen for every verified eligible observation. These gaps preclude manuscript promotion as an independently validated EMC result. |

To repeat the metadata screens, use the [GEO](https://www.ncbi.nlm.nih.gov/geo/) text endpoint `query/acc.cgi?targ=gsm&acc=GSE…&form=text&view=brief` and [cBioPortal](https://www.cbioportal.org/api/) endpoint `studies/{studyId}/clinical-data?clinicalDataType=SAMPLE&pageSize=100000`. Check all sample labels including EMCHS, MYCHS, EMC, chondrosarcoma and NR4A3 against source diagnoses. The two scripts above cover the quantitative checks. The metadata review is manual and may change as records are revised.
