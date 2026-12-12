---
id: DOC-EMC-PAZOPANIB-NORMAL-CELL-CHECK
title: Normal lung cell types and the published EMC RNA panels
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Separate lung epithelial and vascular explanations for published gene patterns.
scope: Exploratory normal-tissue references and public MET500 specimens.
audience: [external reviewers, collaborators]
---

# Which normal cells resemble the RNA patterns in the EMC trial?

**Check both biopsy location and blood vessels in the specimen.** The broad gene list resembles cells lining the air sacs of normal lung. The two smaller vascular lists resemble blood vessel lining cells, called endothelial cells, in many organs. In a separate sarcoma dataset the ten-gene score still tracks an endothelial reference when comparing only soft tissue biopsies. Recording the organ alone could miss this source of variation.

The question arose after looking at the published data. These comparisons cannot show which cells supplied RNA in the original tumors, quantify blood vessel content, or tell us whether the drug works better for one group. They motivate a check of the original specimens.

## Evidence from normal tissues

The [trial supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) describes transcriptional differences in ten tumors. We tested the lists from the [parent pilot](../README.md) in a separate normal tissue atlas. A larger score means closer alignment to the listed directions. Compare cell groups **within a row**. Scores for all-positive lists use a different scale.

| Published list | Matched genes | Air sacs | Airways | Blood vessel lining | Immune cells |
|---|---:|---:|---:|---:|---:|
| Table 2-1, broad | 198/200 | 0.189 | 0.061 | 0.045 | −0.037 |
| Table 2-4, angiogenesis | 52/52 | −0.028 | 0.040 | 0.228 | −0.067 |
| Table 2-7, partial response vs progression | 162/200 | 0.071 | 0.005 | 0.109 | −0.025 |
| Supplementary Figure 2C, VEGF and Notch | 10/10 | 0.554 | 0.522 | 0.830 | 0.413 |

- **Lung epithelium.** All four surfactant genes peak in a type 2 alveolar cluster. Dropping them leaves the highest broad mean in alveolar cells (0.183). Other clusters overlap, including a mucus-producing airway cluster.
- **Vessels.** Each of the four blood endothelial clusters scores above all 42 others for Figure 2C. Only five of its ten individual genes peak there. VEGFA peaks in type 1 alveolar cells, NOTCH3 in pericytes, NOTCH1 in neutrophils, FLT4 in lymphatic lining and DLL1 in fibroblasts. For the 52-gene list, one small airway cluster also scores highly. Removing eight genes shared with Figure 2C leaves the blood endothelial mean highest (0.194).
- **Other organs.** Across all 28 HPA datasets with both vascular endothelial and comparator clusters, including lung, both smaller lists score higher on average in vascular endothelium than in the remaining clusters. The top individual cluster is endothelial in 25/28 for the 52 genes and 27/28 for Figure 2C. Within-tissue ranks cannot show that endothelial expression or vessel density is higher in one organ than another.
- **Controls.** The top group for each row remains the same after restricting to clusters of at least 500 cells. The broad alveolar gap and both smaller panels' vascular gaps exceed all 2,000 corresponding gene-set controls. The broad vascular gap lies inside its reference range. Matching cannot preserve biological co-expression or account for the choice of question. These comparisons give context, without formal significance claims.

## A separate endothelial reference in metastatic sarcomas

We selected 20 endothelial genes from 27 non-lung datasets, excluding all four trial lists, as described in [the control design](design.md). In lung, held out from gene selection, the four blood endothelial clusters have the four highest scores. A lymphatic cluster also scores highly. Nineteen genes map through GTEx to MET500. GARRE1 lacked an exact unique GTEx match.

Each number below is a Spearman rank correlation between the reference score and a trial-list score. Values closer to +1 mean the scores order the same biopsies similarly. All 52 other SARC records exclude the five confirmed or possible EMC donors. The site subsets reuse those data.

| List | All 52 | Lung only, 11 | Soft tissue only, 29 |
|---|---:|---:|---:|
| Broad | 0.203 | 0.036 | 0.067 |
| Angiogenesis | 0.516 | 0.691 | 0.403 |
| Partial response vs progression | 0.338 | 0.327 | 0.151 |
| Figure 2C | 0.741 | 0.692 | 0.806 |

For Figure 2C, removing each soft tissue specimen in turn gives 0.785–0.857. The same exercise in lung gives 0.590–0.839. In [four separately scored EMC cases](emc_profiles.csv), the largest Figure 2C score occurs in soft tissue, while the highest reference score occurs in lung. Four samples cannot distinguish explanations.

The association could reflect resident vessels, tumor-induced vessel formation, shared expression by malignant cells, differences between sarcomas or technical factors. A vascular response mechanism remains plausible. The next check needs independently scored vessel content, cell localization and specimen site linked to the original response data. The present analysis has no such linkage and does not support treatment selection.

## How to reproduce the tables

Run the parent pilot, then run from this directory with Python 3.12, NumPy 2.3.5 and pandas 2.2.3.

```sh
python cell.py
python ../replay.py
```

The first script downloads about 203 MB into a temporary directory and verifies both SHA-256 hashes before streaming the tables. Use `--cache DIR` with an existing directory to retain or reuse `cluster.zip` and `clusters.zip`. The second script reads the parent results and checks the parent GTEx, MET500 and metadata files. The parent replay runs correlate.py in a temporary directory. To run that step alone, use `python correlate.py --cache DIR` with those three inputs. Both commands compare recomputed tables to the CSVs here. Use `--write DIR` with an existing output directory to export tables separately.

1. [Human Protein Atlas v26.0](https://www.proteinatlas.org/humanproteome/single+cell/single+cell+type/data#cluster_data), [cluster expression](https://www.proteinatlas.org/download/tsv/rna_single_cell_cluster.tsv.zip) and [annotations](https://www.proteinatlas.org/download/tsv/rna_single_cell_clusters.tsv.zip), accessed 12 December 2026. HPA attributes lung to [Tabula Sapiens](https://pubmed.ncbi.nlm.nih.gov/35549404/). Use 46 of 49 lung clusters marked for aggregation, representing 51,081 of 51,137 cells. Give each cluster equal weight. HPA annotation supplies the cell types. Separate blood and lymphatic endothelium, pericytes and smooth muscle, airways, alveolar epithelium, fibroblasts and immune cells. Clusters share donors, small clusters can be noisy and the numbers of cells sampled do not estimate tissue fractions.
2. Use unique exact gene symbols. Rank each gene's normalized counts per million across included clusters within each tissue, averaging ties and dividing by cluster count. Compute mean rank of positive entries minus mean rank of negative entries, omitting subtraction for Figure 2C and the reference. Summarize over clusters per group. The ten-gene mean is an analysis choice. [Coverage](coverage.csv), [individual peaks](peaks.csv), [lung checks](lung.csv) and [all qualifying tissues](tissues.csv) retain exceptions, including missing genes and alternative cluster selections. Zero readings stay tied unless the check excludes genes undetected across all included lung clusters.
3. In [matched controls](controls.csv), compare each group's mean to the remaining clusters. Preserve each sign and number of clusters with detectable expression. Sample uniformly from up to 100 nearest genes by average log(1 + normalized counts per million), excluding the trial and reference lists. Use distinct genes within each draw, random matching order, seed 20261212. The reference columns give the 2.5th, 50th and 97.5th percentiles of random gaps.
4. [Reference selection](reference.csv) uses equal weights across the 27 non-lung datasets. [Correlations](correlations.csv) use the parent [MET500 matrix](https://ucscpublic.xenahubs.net/download/MET500/geneExpression/M.mx.txt.gz) and [metadata](https://ucscpublic.xenahubs.net/download/MET500/geneExpression/M.meta.plus.txt). Use separate within-group ranks across four EMC and 52 other SARC capture samples. Retain those scores in site subsets. Round scores to 12 decimal places before correlation ranks to preserve exact mathematical ties. Leave-one-out ranges recompute correlations on fixed scores. No original trial-level samples were available for this analysis. The scope is one atlas and one metastatic cohort. A broader evidence review and validation of drug response remain open.

## Does the correlation depend on the two strongest individual trial genes?

In the [additional checks](secondary.csv), removing FLT1 and FLT4 together left correlations of 0.688 within lung and 0.771 within soft tissue. For the full ten genes, removing the linear relationship of each ranked score to the ranked MET500 tc field gave partial correlations of 0.716 and 0.736. Excluding the five atypical records in the parent analysis gave 0.669 and 0.777. Sample composition remains a possible explanation even after these checks. Neither tc nor the independent gene list measures vessel area directly.
