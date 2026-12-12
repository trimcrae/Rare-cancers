---
id: DOC-EMC-LUNG-DESIGN
title: Analysis decisions and scope
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Record the order of exploratory decisions and tests of alternative explanations.
scope: Public human data on biopsy location, metastasis and pazopanib response in sarcoma.
audience: [external reviewers, maintainers]
---

# Analysis decisions, 12 December 2026

This is an exploratory study. No step was externally preregistered. The original hypothesis followed inspection of the first four genes in the pazopanib trial supplement. The prior pilot compared Table 2-1 with GTEx and MET500, then inspected Tables 2-4 and 2-7, per-diagnosis contrasts and GSE110590. The scope is the interpretability of these patterns in bulk tissue. The trial's clinical response assessment is a separate outcome.

## Extension after the pilot

The relevant question is whether the published vascular pattern itself travels with lung sampling. Other explanations include true blood-vessel biology, histology mix, tumor purity, progression, processing, treatment and sensitizing differences in the fusion. Failure of the narrower pathway panel to reproduce the broader ordering weakens a simple generalization from surfactant to vascular signals.

After the initial exploration, inspection of Figure 2C identified a more specific ten-gene target. Include every displayed gene with its positive sign. This is a fourth analysis of the same trial, selected in the reported groups. MET500 site outcomes were inspected for this additional panel before the following stress tests. The panel is also added to the GSE110590 analysis.

## Decisions before new control calculations

1. Repeat the non-EMC SARC analysis with the prior six site-overlapping diagnosis codes. Use equal weight per diagnosis and exact reassignment of donor site labels preserving both counts within each code. Compare the overall ordering to leaving out each diagnosis. Do not pretend repeated pairs are new patients. Keep the broader unstratified result in the record even if the contrast shrinks.
2. Compare the four main scores with 5,000 signed panels matched on expression mean and variability bins within the other SARC capture specimens. Retain both directions, remove all four lists from the candidate pool, draw distinct genes per panel. Rerun with broad lung peaks excluded. This is a specificity diagnostic. Sampling genes cannot preserve shared pathway regulation, so these ranks are not significance tests.
3. Use capture libraries outside SARC, MISC and LUNG as a stress test for organ specificity. For every nonlung site with at least ten records, compare its score with other nonlung sites in the same cohort. Also compare lung with other sites by the same rule. Do not change panels or site cutoffs after seeing results.
4. If the signal reduces to a few surfactant genes, document that result and stop interpreting it as a broader mechanism. If other tissue or cellular explanations survive, limit the claim to site sensitivity. A treatment-response claim requires independent observations with exposure, tissue site and response linked. If the original specimens are confirmed as nonlung primaries, direct lung tissue admixture cannot explain that comparison.

## Treatment follow-up

After identifying trial, biopsy and reference results, an additional search for outcome tests went beyond EMC. The two relevant human sarcoma deposits investigated were GSE156344 and GSE150787. Their individual design notes cover the original checks. After seeing a strong secondary broad-list result in the former, add the following challenges. They cannot turn the secondary result into a prespecified primary finding.

* Match 5,000 other gene panels by mean and standard deviation in the tumor arrays, using the MET500 method. Separately randomize assignment of signs to the same genes 5,000 times while preserving direction counts. Compare the broad result with the other panels. A one-direction panel has no sign control.
* Enumerate response assignments maintaining counts within each shared diagnosis and separately within each slide identifier. Use pooled within-stratum pairs, preserving scores. Record how many comparisons remain when both factors match.
* Check whether the result travels with a leading source of between-sample variation outside the trial genes. Use the first principal component of centered gene ranks across all non-panel symbols and remove its linear contribution to scores. This may also remove genuine disease information.
* Use all 16 separate cell lines in the same deposit, rank within cell lines and compare the study's drug sensitivity labels. Cell lines cannot reproduce a blood vessel response in patients.

## Raw array challenge

The first background component reduced apparent separation in GSE156344. Check how much the reviewed panel score covaries with the number of noncontrol spots well above background, the median noncontrol net signal and the number of nonuniform feature outliers in raw Agilent files. Compare after subtracting the linear contribution of each ranked quality metric separately. From each raw array, use the fraction of technical spots marked well above background per probe. Restrict the original processed expression comparison to probes whose median spot flag is positive on at least half and separately at least 80% of the 23 arrays. Require a strict majority for within-array replicate votes. The filtering thresholds are descriptive. They were chosen after seeing the overall outcome comparison, before computing these quality results.
