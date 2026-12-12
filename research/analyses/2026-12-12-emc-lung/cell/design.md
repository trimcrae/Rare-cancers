---
id: DOC-EMC-ENDOTHELIAL-CONTROL-DESIGN
title: Endothelial control selection and correlations
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Record the additional MET500 comparison before calculating correlations.
scope: Secondary exploratory analysis of public data.
audience: [external reviewers, collaborators]
---

# Control defined before checking MET500 correlations

On 12 December 2026, after seeing the normal lung patterns and the parent pilot, I chose this additional descriptive test. From every non-lung HPA tissue dataset with both blood vascular endothelial and other included clusters, compute each gene's mean within-tissue percentile rank in the first group minus its mean among the rest. Exclude all four trial lists, require complete coverage of the eligible datasets and take the top 20 genes by average gap across those datasets. Weight tissue datasets equally. Resolve ties alphabetically. No MET500 results enter gene selection.

Check the resulting control in held-out HPA lung. In MET500, use the parent's GTEx symbol-to-Ensembl mapping and capture samples. Use mean percentile rank over available control genes, reporting any omissions. For each fixed trial panel calculate Spearman correlations in the non-EMC SARC group (exclude the four confirmed and one ambiguous samples), then separately within lung and within soft tissue, retaining original full-group scores. List scores only for the four EMC specimens ranked within their group. No thresholds, outcome analysis, model selection or claims of causal adjustment.

## Follow-up after the initial correlations

The two individual genes with complete separation in the displayed trial data, FLT1 and FLT4, may drive the tissue correlations. Report the same comparisons after removing both and for each gene separately. Repeat with partial rank correlations controlling only for the supplied MET500 tc field, as a crude check on sample composition. A third check excludes the five atypical records specified in the parent analysis. Keep the same ranks and reference. These secondary checks were chosen after seeing the panel correlations.
