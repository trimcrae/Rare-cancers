---
id: DOC-EMC-PUBLISHED-MARKERS
title: Rechecking two published sarcoma tissue markers
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Separate numerical reproduction from robustness to probe choice and background.
scope: HAR1B and HOTAIR in 23 mixed sarcoma tissue arrays.
audience: [external reviewers, maintainers]
---

# Two published tissue measurements reproduce, with limited evidence across probes

Both published comparisons reproduce to the displayed precision. For both genes, only one of several probes passes the published screen. Their interpretation depends on which parts of the RNA the probes measure and on whether differences in array background reflect technical variation, biological differences or both.

## Scope

[Yamada et al., Fig. 3B/D and Table II](https://pmc.ncbi.nlm.nih.gov/articles/PMC8063340/) and the [correction to Tables I and III](https://pmc.ncbi.nlm.nih.gov/articles/PMC8358600/) cover a mixed sarcoma series. The correction does not change Table II. [GSE156344](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156344) contains 23 archived tumor arrays selected by RNA quality from 39 treated cases, 13/16 responders (R) and 10/23 nonresponders (NR). The study counted progression-free survival of at least six months **or** maximum tumor size change at or below zero as response. No case is explicitly labeled EMC. These data alone cannot distinguish a drug-specific response signal from prognosis. This review concerns only the patient tissue arrays.

## Audit of the published numbers

Using the deposited normalized log2 measurements x, a ratio of arithmetic means of 2^x (R divided by NR) and a pooled, two-sided unpaired t test on x reproduce all six Table II tissue fold-change and p-value pairs for these two genes. The paper does not supply probe IDs in this table. Matching rounded pairs to probes is an inference. The spreadsheet's absolute fold-change column is consistent with the larger of the geometric mean ratio and its reciprocal. That difference in convention explains the different numbers.

| Inferred probe | Arithmetic ratio | Nominal p | Single-case omissions still passing screen | All-probe median ratio, p |
|---|---:|---:|---:|---:|
| HAR1B A_22_P00002037 | 2.245 | .0908 | 11/23 | 1.13, .197 |
| HOTAIR A_19_P00326808 | 1.736 | .0551 | 21/23 | 1.29, .417 |

The authors used fold change above 1.5 or below 0.67 with nominal p below .10 in a large screen. No adjustment here accounts for that selection. Both probes are detected in every array by majority vote of spots marked well above background. Both have at least one unflagged spot on every array. Repeating quantile normalization from either foreground or processed signals preserves both directions and screening calls.

All five HOTAIR probes in [GPL21185](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL21185) match Table II rows. Of three exact HAR1B symbol matches confirmed in both platform and workbook, one matches a Table II row. The others have p = .206 and .994. The table covers overlap with a separate experiment, so completeness across all tissue probes should not be assumed. The exploratory median takes the median log intensity across probes per sample before repeating the comparison. Distinct probes can measure different transcripts or have different specificity. These checks do not establish which measurement best captures the RNA of interest.

## Sensitivity to array background

[The raw audit](../raw/) identified a lower fraction of noncontrol spots flagged as background population outliers (gIsBGPopnOL) in R in 114 of 130 R–NR comparisons. The pairs reuse the same 23 cases. We added the rank of this fraction to a regression of each deposited log2 measurement on the R indicator. Exponentiated coefficients below are **geometric ratios** with conventional model-based 95% intervals. Each column represents a separate model.

| Probe in first row for gene | Unadjusted | With background outlier rank | With slide indicators |
|---|---:|---:|---:|
| HAR1B | 1.77 (0.91–3.46) | 1.12 (0.48–2.61) | 1.95 (0.93–4.06) |
| HOTAIR | 1.55 (0.99–2.44) | 1.13 (0.64–1.99) | 1.67 (1.02–2.73) |

The overall flagged fraction gives similar attenuation (1.14 and 1.17). Separate adjustments for negative control, E1A or ERCC foreground do not. Background differences offer a plausible alternative explanation, with no proof of artifact. The flag and group are strongly associated, so the model has little information to separate them. The covariates are post hoc, intervals are wide, and adjusting for a tissue-related measurement could also remove real biology. A new cohort with independently balanced processing, documented specimen characteristics and fixed transcript measurements would be informative.

## Replay

See [design.md](design.md) for the timing of choices. From this directory run `python -B review.py --xlsx` with the [raw audit dependencies and cache](../raw/) and openpyxl. The script uses the adjacent raw code and [previous inputs](../../2026-12-12-emc-lung/). It compares all output CSVs, checks workbook sheet F58341 by probe and sample, and verifies its SHA-256 digest. Without `--xlsx` it skips the workbook cross-check. Add `--write` to regenerate CSVs.

- `measurements.csv` gives all probes, within-gene Table II row matches, detection and group comparisons. A blank row match means no matching published pair or a derived median.
- `normalization.csv` adds the two alternative normalizations and Welch tests. Pair fractions credit half for ties.
- `omissions.csv` drops one array at a time with deposited normalization fixed.
- `adjusted.csv` provides separate joint models. Quality variables enter as ranks.
- `technical.csv` gives Spearman associations and supplementary contrasts after residualizing expression alone. These residual contrasts do not estimate the adjusted group coefficient.
