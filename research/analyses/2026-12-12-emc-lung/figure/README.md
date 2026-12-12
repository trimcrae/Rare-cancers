---
id: DOC-EMC-PAZOPANIB-FIGURE
title: What the original ten EMC samples show
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Check response definitions, fusion partner and sensitivity to individual observations.
scope: Public human data on biopsy location, metastasis and pazopanib response in sarcoma.
audience: [external reviewers, maintainers]
---

# What the original ten EMC samples show

The [pazopanib trial](https://doi.org/10.1016/S1470-2045(19)30319-5) reports a small RNA comparison. Its [supplementary Figure 2](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) gives enough information to check how much the pattern depends on individual samples and the fusion partner. It **does not give the biopsy locations for these ten samples**. This is an exploratory reanalysis of already selected genes, dated 12 December 2026.

## What changes with the definition of response?

Figure 2C reports RNA levels for ten genes linked to blood vessel growth and signaling. For each gene I ranked the samples by the printed value and averaged the ten ranks for each sample. A higher score means those genes tended to have higher values. Each pair compares one sample in the first group to one in the second.

| Groups compared | Group sizes | Pairs scoring higher in the first group |
|---|---:|---:|
| Dimensional response vs none, as printed | 5 vs 5 | 25/25 |
| Same comparison, EWS only | 5 vs 3 | 15/15 |
| Partial response vs progressive disease | 4 vs 2 | 8/8 |
| Same comparison, EWS only | 4 vs 1 | 4/4 |
| Partial response vs stable or progressive disease | 4 vs 6 | 22/24 |
| Same comparison, EWS only | 4 vs 4 | 14/16 |

Sample 50 had a dimensional response but was classified as stable disease by RECIST, a standard way to measure tumor response on scans. The first four comparisons still separated completely after removing any one sample or gene wherever both groups remained represented. FLT1 and FLT4 each separately showed the same ordering in all 25 dimensional-response pairs. Other genes varied. For example, the median printed VEGFC value was 4 in both groups, with one value of 29 in sample 50.

All five samples with a dimensional response had the EWS partner label. The other five included the only two TAF samples, IDs 12 and 70. The observed ordering persists among the eight EWS samples, so this imbalance alone cannot explain it. The sample is too small to estimate a partner effect. There are only ten observations, repeatedly compared.

**These numbers cannot tell us whether the score predicts benefit.** The authors chose genes that differed in these same samples, and this rank score was constructed after seeing those results. Removing a case does not undo that initial selection. There is no independent test set or untreated comparison, and the figure does not distinguish tumor RNA from nearby tissue. The site comparisons elsewhere in the pilot use different people without linked pazopanib responses. Neither result shows why these ten samples differed.

## Source and computation

- `labels.csv` preserves published sample codes, partner abbreviations, dimensional response and RECIST groups from Figure 2C, printed page 6, PDF page 7. PR denotes partial response, SD stable disease and PD progressive disease. EWS and TAF indicate EWSR1 and TAF15. The two five-sample groups line up with the red and blue labels in Figure 2A.
- `values.csv` transcribes the numbers printed in the heatmap, described as counts per million in the caption. The PDF is an image here. All 100 integer values were legible at high resolution and matched a second, column-wise reading. Colors were not used. The first three receptor aliases are retained. All ten reported fold changes are positive. Table 2-4 includes eight of these genes and omits NOTCH3 and DLL1.
- The three numeric summary columns before the sample IDs are copied for traceability and excluded from scoring. The reported maximum group means appear to use a different scale from the printed heatmap. Ratios of means of the displayed integers need not reproduce published fold changes. For example, DLL1 gives 4.6 from the displayed integers versus 4.0 reported. Rounding and upstream processing cannot be reconstructed. KDR has a reported p value of 0.056. Treating all ten genes as independently significant would be unwarranted.
- Run `python analyze.py` using Python 3.10 or newer. No extra packages or downloads are needed. An optional argument pointing to a local supplement PDF checks its SHA-256 hash against `d4c465946c1a167b0e142835e362d2b69fd9936d3b869684b3ae5215ec423b7d`. The hash checks source identity only.
- For each contrast, rank each gene in ascending order across included samples, assigning average ranks for ties and dividing by the number of samples. Take the arithmetic mean across genes with equal weights. Award half credit to equal scores. Recompute ranks after each sample exclusion. Omit one gene or sample at a time, keeping the others. The one deletion that removes the sole EWS PD comparator is undefined. Calculations use exact fractions for ranks before rounding the outputs.
- `scores.csv` reports each sample's score within each contrast. `contrasts.csv` gives group differences and pair counts. `deletions.csv` gives the single-deletion checks. `genes.csv` reports individual gene contrasts, medians and ratios of means of the displayed integers. The additional PR vs SD and SD vs PD comparisons are exploratory. Scores from different sample pools do not share an absolute scale.
