---
id: DOC-EMC-RAW-QC
title: Raw array checks on the apparent pazopanib association
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Distinguish a score that orders treated cases from evidence that its particular genes matter.
scope: Exploratory checks of 23 archived non-EMC sarcoma samples from GSE156344.
audience: [external reviewers, maintainers]
---

# Is the broad list picking up how the arrays were measured?

**The association persists with several ways of processing the same samples. Its apparent specificity weakens when analysis is limited to reliably detected signals.** Technical features of the arrays also track the outcome labels. These observations are enough to question the interpretation, but cannot establish which differences come from tissue biology, specimen handling or the instrument.

This is a follow-up to the [December 12 analysis](../../2026-12-12-emc-lung/drug/README.md). The [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8063340/) counted patients as responders if progression-free survival was at least six months or maximum change in tumor size was zero or less. We used the same 13 responders and 10 nonresponders, all 23 human tumor profiles available for this study. None was labeled extraskeletal myxoid chondrosarcoma (EMC). The 130 pairs repeatedly compare those people. There is no untreated arm, and sampling time and anatomical biopsy site were not established per sample.

## How much depends on measurement?

The score is the average rank for genes with a positive direction in the [EMC trial's Table 2-1](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) minus the average for genes with a negative direction. Higher scores count in favor of the responder. The original secondary finding is the focus here. This choice was made after seeing the original results.

| Method | All 193 genes | Probe detected in ≥19 of 23 samples, 152 genes | Probe detected in all 23, 111 genes |
|---|---:|---:|---:|
| Deposited normalized values | 116/130 | 94/130 | 85/130 |
| Quantile-normalized foreground | 120/130 | 104/130 | 90/130 |
| Quantile-normalized Agilent processed signal | 107/130 | 97/130 | 85/130 |

“Foreground” is the spot intensity before background subtraction. Quantile normalization makes the overall intensity distributions of different arrays comparable. Simply ranking probes within each sample gave 106/130 for foreground and 102/130 for processed signals. Without normalizing or ranking within samples, comparing each gene across arrays gave 65/130 and 69/130. Differences in overall intensity make those last two comparisons particularly vulnerable to technical variation. Removing flagged spots and requiring detection in at least 19 samples gave 103/130 with 125 retained genes on quantile-normalized processed values. The original ten-gene Figure 2C panel remained weak with 70.5/130 for quantile-normalized foreground and 72/130 for quantile-normalized processed signals.

**The two sides of the score do not simply behave as opposites.** On deposited data the positive genes alone favored responders in 81/130 pairs and the negative genes alone in 48.5/130, before subtracting them. On quantile-normalized processed signals those counts were 110 and 75. The negative group had a lower average detection fraction per probe, 77% versus 84%. The 19-sample filter removed 18 of 43 negative genes and 23 of 150 positive genes.

## What alternative explanations survive?

- **Technical measurements.** The median fraction of noncontrol spots flagged as background population outliers was 0.82% for responders and 7.34% for nonresponders. Responders had the lower fraction in 114/130 pairs and 29/31 pairs from the same slide. Their global background measurement was lower in 112/130. Median foreground for probes labeled E1A and ERCC was lower in 102 and 104 pairs. The spike calibration fields were constant at −1 for detection limit and 0 for fit R². These probe labels cannot establish that spike-ins were present at known concentrations. Neither high nor low fluorescence alone establishes poor RNA quality.
- **Conflicting checks.** Subtracting a fitted linear relationship between the original score and the rank of that background flag fraction reduced 116/130 to 87/130. Yet among cases within three ranks of each other on the same measure, the score still favored responders in 21/24 pairs, including 7/7 on the same slide. Groups overlap. These exploratory checks have little power to separate causes. They neither establish nor rule out a measurement artifact.
- **Other gene lists.** Among 5,000 random lists matched for intensity, variability and detection, 56 tied or exceeded 116/130 on deposited data. After the 19-sample detection filter, 1,839 matched or exceeded 94/130. Using quantile-normalized foreground, the corresponding counts were 13 and 724. For processed signal they were 305 and 1,571. The retained subset looks less exceptional under stricter detection requirements. These benchmarks depend on how controls are chosen.
- **Losing genes.** At 19 samples, taking the retained genes but restoring every original probe for them gave 91/130 on deposited values. Randomly reducing the original gene list to the same positive and negative counts gave a median of 106/130. Only 249 of 5,000 subsets scored as low as 91. On quantile-normalized processed data the comparable counts were 96, 100 and 1,669. The apparent importance of which genes were lost also depends on preprocessing.

## How to reproduce

From this folder run `python -B evaluate.py`. Tested on Python 3.12, NumPy 2.3.5 and pandas 2.2.3. The script checks the seven numeric outputs byte for byte. Use `--write` to regenerate them. Set `GEO_CACHE` to an existing directory to keep or reuse the compressed original array files and the family SOFT file named `soft`. Otherwise a temporary directory is used. Data from [GSE156344](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156344) are checked against [the earlier hashes](../../2026-12-12-emc-lung/drug/raw_sources.csv) and the pinned SOFT digest. The previous analysis defaults to `../../2026-12-12-emc-lung/` and can be located explicitly with `EMC_DEC12`.

- [Design](design.md) and [additional checks](additional.md) describe the order of decisions. [Sample checks](sample_checks.csv) and [quality summaries](quality.csv) include all nonconstant selected technical measures. Every array has 60,901 noncontrol spots and 58,201 distinct noncontrol probe names. The four filename slide identifiers align with four distinct scan dates. Each slide contains both outcome groups.
- [Score comparisons](scores.csv) use the median across replicate spots per probe name, followed by the specified transformation and the median across probes per gene. Across-sample ranks use average ties divided by sample count. Within-array ranks use all noncontrol probe names. The p75 method subtracts the array's 75th percentile after log base two transformation. Quantile normalization uses the mean ordered log intensity across arrays and averages reference values over tied ranks. Inputs to logs are floored at one. Pairs receive half credit for ties after rounding differences to 12 decimal places. The negative arm is always reported before subtraction.
- [Arm summaries](arms.csv) split probes by detection. A majority of replicate spots must have gIsWellAboveBG set on a given array. A gene can have probes in both high and low tiers. Clean analyses discard spots with any of six flags (saturation, manual, or nonuniformity or population outlier on the feature or background), require a remaining measurement on each array and normalize those common probes. Detection uses original spots. [Sensitivity checks](sensitivity.csv) include Spearman correlations within each outcome group and separate one-measure adjustments.
- [Matched controls](matched.csv) use five bins each of median log intensity and standard deviation of quantile-normalized log signal plus detection bands split at 50%, 80% and 100%. Matching uses the feature-extraction processed signal, without labels. Detection is averaged across eligible probes of a gene. Draw without replacement within each list, excluding the trial lists and preserving sign counts within bins. The same controls are scored for all three transformations at each detection threshold. [Size controls](pruning.csv) draw separately from within the measured broad list. See [code](challenge.py) for fixed seeds. Neither check preserves gene correlations or reconstructs original clinical selection. These counts are descriptive benchmarks. They cannot support significance claims or estimates of treatment benefit.
