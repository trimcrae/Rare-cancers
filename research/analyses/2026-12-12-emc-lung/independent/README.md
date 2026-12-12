---
id: DOC-EMC-LUNG-OSTEO
title: Lung metastases and local osteosarcoma specimens
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Challenge site and spread interpretations in an external cohort.
scope: Public human data on biopsy location, metastasis and pazopanib response in sarcoma.
audience: [external reviewers, maintainers]
---

# Do the published EMC gene lists distinguish lung metastases in another sarcoma?

**Yes for the broad list in this specific sample.** In an independent osteosarcoma study, each of the 10 lung specimens scored above all 28 local tumor specimens. The result persisted after dropping all 41 genes that peak in normal lung in the parent analysis. The much smaller ten-gene panel separated the groups less clearly. This makes biopsy location and sample composition worth checking before interpreting the trial's RNA differences. It cannot identify what caused the difference in the trial.

## Why this comparison matters

The [EMC pazopanib trial](https://pubmed.ncbi.nlm.nih.gov/31331701/) reported expression differences by treatment response. Here the scores simply measure alignment with selected published gene lists. [Heim et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10978487/) studied a different sarcoma and already documented gene expression differences between local tumors and lung metastases. The additional question is whether the *EMC lists* show those differences in their data.

The [osteosarcoma series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE220538) includes 38 specimens from 28 people. Local tumors include primary and locally recurrent samples. Group M consists of 14 local specimens from people who had lung spread during their observed disease course. Group L consists of 14 local specimens from people without recorded lung spread. The remaining 10 samples are lung metastases.

| Gene list | Mapped genes | Lung above local M, of 140 comparisons | Local M above local L, of 196 | Lung above same person's local median |
|---|---:|---:|---:|---:|
| Broad, Table 2-1 | 199 | 140 | 100 | 4/4 |
| Broad without four surfactants | 195 | 140 | 100 | 4/4 |
| Broad without lung peaks | 158 | 140 | 100 | 4/4 |
| Four lung surfactants | 4 | 140 | 86† | 4/4 |
| Vascular, Table 2-4 | 52 | 122 | 83 | 3/4 |
| Figure 2C, all signs positive | 10 | 87 | 111 | 3/4 |
| Partial response versus progression, Table 2-7 | 168 | 127 | 106 | 4/4 |

Each comparison reuses specimens. † The surfactant row includes 85 wins and two half-credit ties. Only four people contributed both lung and local samples. Excluding lung peaks from Figure 2C leaves eight genes and 2/4 matched wins. Local M versus L for the broad score was near even by specimen (100/196) and reversed direction after taking one median per person per group (51/132). So the broad score did not consistently track a history of lung spread in local samples. This comparison is too small to rule out prognostic associations.

## Alternatives and challenges

- **Location versus progression.** All lung samples were metastases. Local treatments, collection time, bone decalcification, tissue composition and true tumor changes could all contribute. Same-person comparisons reduce differences between people but cannot separate these mechanisms. A useful next contrast is lung versus other metastases of the same histology with comparable processing. No EMC trial response is measured here.
- **Arbitrary panels.** After seeing the result we generated 1,000 panels per list, drawing without replacement outside the trial gene sets, preserving signs within strata defined by pooled average log(1 + TPM) rank quintile and detection frequency in quarter-width bands, with zero detection separate. None matched the broad 140/140, eight matched or exceeded the vascular result, and 73 matched or exceeded Figure 2C. Shuffling signs on the same genes retained the broad result 3/1,000 times. These descriptive controls do not reproduce gene selection in the trial. The random gene panels also do not preserve coexpression. Counts are not significance tests.
- **Source discrepancies.** The GEO summary says 29 people. Matrix prefixes and the paper's methods agree on 28. GEO marks one sample as lung in its source field but local in its description. The expression header, publication Table 1 and matched analysis support one local and one lung specimen for that person. We used those groups and separately excluded both specimens. Other differences in collection suffixes do not change participant and group counts. Table 1 identifies five local recurrences despite discrepancies with the methods narrative. Excluding the disputed pair or excluding all five recurrences retained complete broad separation.
- **Coverage.** The GEO search for human series used (osteosarcoma OR sarcoma) AND (lung OR pulmonary) AND metast*. This source was selected before viewing scores because it offered paired human specimens and a separate local comparison. GSE250089 used cell clones, GSE246220 included mouse-derived tumors, and GSE85537 used sorted cells. This was a fixed single-source check, not an exhaustive review of other sarcomas. Every sample in this source was included and none was labeled EMC. The parent review must resolve all relevant EMC sources and its outstanding gaps before any claim about EMC.

## Replay

From this folder run `python independent.py` and `python challenge.py` with Python 3.12, pandas 2.2.3 and NumPy 2.3.5. Both read the parent folder's inputs and mapping tables and verify the supplied CSV files. Each fetches and checks the SHA-256 hashes of the public [expression file](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE220nnn/GSE220538/suppl/GSE220538_tpm_metvsprimary_all.txt.gz) and [metadata](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE220nnn/GSE220538/matrix/GSE220538_series_matrix.txt.gz). For offline use, save these as tpm.gz and matrix.gz and supply `--cache DIRECTORY`. The analysis uses no MET500 expression values. Gene identifiers and lung-peak annotations are reused from the parent mappings.

For each gene rank all retained specimens by abundance, average ties, then divide by the specimen count. Subtract the negative-direction genes' mean percentile from the positive-direction genes' mean. Single-direction panels use the positive mean alone. Include all mapped genes, even the three broad and four Table 2-7 genes with zero detected abundance throughout. The scripts print missing symbols. Sensitivity exclusions rerank the remaining specimens. Person comparisons use median scores per group. The CSV gives the median of pairwise differences in score units and the fraction favoring the first group. See [PLAN.md](PLAN.md) for timing and scope.
