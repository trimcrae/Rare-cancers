---
id: DOC-EMC-PDMR-MSK-LUNG-SITES
title: One disputed model and four lung specimens from three people
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check whether a coded diagnosis identifies EMC and whether metastatic status identifies the sampled organ.
scope: The NCI model collection, clinical sequencing at MSK and the earlier TSC2 evidence assessment.
audience: [external reviewers, maintainers]
---

# Which specimens can answer a question about EMC?

**Set aside the one model previously used to assess loss of a single copy of TSC2 in EMC.** Its source diagnosis conflicts with the code used to select it. A separate MSK study identifies four lung specimens from three people with an EMC label. Neither analysis establishes a drug response.

## A conflict upstream of the cancer data portal

In [Das et al., Nature Cancer, 4 December 2026](https://doi.org/10.1038/s43018-026-01248-6), [Supplementary Table 1](https://static-content.springer.com/esm/art%3A10.1038%2Fs43018-026-01248-6/MediaObjects/43018_2026_1248_MOESM3_ESM.xlsx) has **one EMCHS code among 1,027 model sets**. The [code dictionary](https://www.cbioportal.org/api/cancer-types?pageSize=5000) expands it to extraskeletal myxoid chondrosarcoma. In the same Excel row (106), column G describes extraskeletal **osteosarcoma** with giant cells and focal chondroid differentiation. These are different diagnoses. The [NCI source record](https://pdmdb.cancer.gov/web/apex/r/dctd_01/pdm/3?p3_patientseqnbr=6436&clear=3) carries the same conflict.

- The [specimen record](https://pdmdb.cancer.gov/web/apex/f?p=101:4:0::NO:4:P4_SPECIMENSEQNBR:10960) lists thigh tissue, origin unknown, and model pathology consistent with high-grade sarcoma. The NCI record marks spread as unreported and both treatment fields as treatment naive. The [BioStudies entry](https://www.ebi.ac.uk/biostudies/studies/S-CMO4118) calls the specimen metastatic but gives only soft tissue sarcoma. Its [cell](https://www.ebi.ac.uk/biostudies/studies/S-CMO4435) and [organoid](https://www.ebi.ac.uk/biostudies/studies/S-CMO4064) records point to the same specimen. No individual lung outcome follows.
- Supplementary Table 2 maps model set 194179-226-R to nine of 6,272 specimens. One original, one cell model, one organoid and six xenograft specimens share one source. All nine carry the EMCHS code in [the released sample table](https://github.com/cBioPortal/datahub/tree/e5b318737297e31ccc4edc167d73ecfdbbc5b87d/public/pancan_pdmr_2025) and the full EMC name in the live portal. The donor table and live subtype field give osteosarcoma. A second, generically coded [chondrosarcoma model](https://www.ebi.ac.uk/biostudies/studies/S-CMO5320) lacks a myxoid designation. No alternative named EMC was found in the model-set table.
- The fields could reflect coding, mapping or a revised diagnosis. The source disagreement persists without resolving which diagnosis should stand. This says nothing about an individual receiving the wrong care. The study's broad sarcoma grouping does not require this distinction. We found no linked PubMed or Crossref correction.

## Consequence for the earlier TSC analysis

This updates the interpretation of [the TSC memo, §§2.2 and 2.5 and final questions](../../../manuscripts/dependency/emc-tsc-mtor-route.md) and [its dated measurement record](../../../literature/emc-tsc-mtor-findings-2026-08-24.json). Keep their original measurements as historical results.

1. **Mutations.** Excluding the disputed source leaves two [OrigiMed](https://www.cbioportal.org/study/summary?id=pan_origimed_2020) patient keys with the full EMC label in that memo’s two non-MSK cohorts. Neither has a reported TSC1 or TSC2 mutation. All nine model samples likewise lack reported mutations. The change from 0/3 to 0/2 concerns the denominator under that label rule. Two observations cannot establish a rate. There was no independent pathology review.
2. **Copy number.** We reproduced all nine neutral TSC2 calls and the range of log ratios from −0.1824 to +0.0651 in [the model study](https://www.cbioportal.org/study/summary?id=pancan_pdmr_2025). Its TSC2 profile contains 581 single-copy loss calls in the wider collection. Those measurements remain real observations on a source with disputed histology. **They no longer support an absence of single-copy loss in even one secure EMC case.** The four other tested discrete profiles returned only values from −2, 0 and 2 for TSC1 and TSC2. A separately released MSK file merits closer inspection below. The treatment hypothesis remains unproven.

## Which MSK samples actually came from the lung?

[Bandlamudi et al., Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC13198192/) define metastatic status using either the biopsy site or the person's disease at sequencing. We linked [the specimen supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC13198192.1/NIHMS2155058-supplement-MMC4.xlsx) to [MSK-IMPACT 50K](https://www.cbioportal.org/study/summary?id=msk_impact_50k_2026) using exact sample keys. The code and spelled-out diagnosis agree for 15 specimens from 13 patient keys, matching the [subtype summary](https://pmc-oa-opendata.s3.amazonaws.com/PMC13198192.1/NIHMS2155058-supplement-MMC5.xlsx). Five generic MYCHS samples remain separate.

| Selection among the 15 | Samples | Distinct patient keys |
|---|---:|---:|
| Metastatic disease status, also the supplement's PRIM_MET field | 9 | 7 |
| Metastatic sample type | 6 | 5 |
| Lung as the sampled metastatic site | 4 | 3 |

Three primary-site specimens came from people classified as having metastatic disease. The difference is expected under the definition. One person contributed two lung samples and another contributed both primary and lung specimens. The two other metastatic specimens were bone and soft tissue. This is a useful source of paired measurements for future work, with neither sequence of collection nor treatment effect established. Do not pool overlapping MSK cohorts. [Nacev's portal sample file](https://www.cbioportal.org/study/summary?id=sarcoma_mskcc_2022) labels seven primary and four metastatic specimens among eleven EMC entries without the needed metastatic site field.

## How much evidence is there of a TSC2 loss?

The conventional discrete TSC2 profile returns zero for all 15. The [separate matrix of paired values](https://github.com/cBioPortal/datahub/blob/04787d9b5ad47c6ded2ec5a4470405335053eb16/public/msk_impact_50k_2026/data_CNA.ascna.txt) includes all 15 among 53,929 of the 54,331 specimens. All three panel versions used here include both genes, confirmed against the portal and [the panel supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC13198192.1/NIHMS2155058-supplement-MMC2.xlsx). Panel inclusion does not ensure sufficient information in each tumor.

- TSC2 entries read `1;1` five times, `2;1` three times, `2;0` once, `1;0` once, `0;0` three times and `NA;NA` twice. Preserve the file strings. We did not locate a validated rule mapping these pairs to clinical deletion calls. In the shared set, **only 12 of 1,283** tumors with `0;0` also show −2 in the discrete profile. Even among 820 of these passing the sample-level FACETS quality check, only 12 show −2. Of 68 total −2 calls in that profile, seven have missing pairs and 47 have `1;0`. These fields are not interchangeable. Neither serves as a reference test.
- All four EMC entries reading `0;0` or `1;0` came from primary sites. Two `0;0` samples failed quality checks. The other `0;0` had estimated purity 24%, ploidy 3 and evidence of whole genome doubling. The sole `1;0` had 17% purity estimated from mutations and ploidy 2. The corresponding segment means were −0.0415 and +0.0088 over broad segments spanning [TSC2 on GRCh37](https://grch37.rest.ensembl.org/lookup/symbol/homo_sapiens/TSC2?content-type=application/json). Low tumor content, ploidy, segmentation and different algorithms limit interpretation. A broad segment cannot rule out a focal change. No allelic deletion is confirmed or ruled out here.

## Scope and reproduction

We evaluated the displayed primary tables, portal fields and NCI records. We also checked [SAMBA](https://pmc.ncbi.nlm.nih.gov/articles/PMC10150251/) for first-line therapy. One EMC patient appears among 75 early-phase trial participants without prior systemic therapy. Figure 2 and [Supplementary Table S1](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10150251/supplementaryFiles) do not identify a specific matched treatment and response in EMC. A generic chondrosarcoma bar is insufficient. Other public American programs, unreported pathology and additional de-identified treatment records remain outstanding. No claim of complete ascertainment or manuscript readiness.

[Plan](plan.txt) · [Public retrieval records](sources.json) · [Data](counts.json). Run `python -B check.py` for arithmetic. Add a directory containing the receipt keys as filenames for source verification with lxml and openpyxl. Cached queries and HTML can change. The 15 rows use local group numbers to count repeats. Columns in order are group, specimen type, disease status, sampled metastatic site, panel, FACETS quality, purity, mutation-based purity flag, ploidy, genome doubling, TSC1 pair, TSC2 pair, TSC2 discrete value, segment start and end in base pairs and segment mean. The control keys combine TSC2 pair, quality pass and discrete value. The panel, segment and paired-file lookups were post hoc. Figures and clinical interpretation require human verification.

**Next step.** Check for public NCI pathology clarification and for a documented paired-file encoding and allele-specific fit at TSC2. Keep the disputed model out of EMC-specific counts pending resolution. Prioritize drug dates and serial scans for the paired primary and lung specimens if such records become public.
