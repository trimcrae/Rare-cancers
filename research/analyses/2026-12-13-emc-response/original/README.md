---
id: DOC-EMC-GEIS-DIRECT
title: How much independent information do the ten GEIS cases provide?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Separate endpoint overlap from new evidence in ten EMC cases.
scope: Published counts, numeric labels and immune measurements in the original RNA subset.
audience: [external reviewers, maintainers]
---

# How much independent information do the ten GEIS cases provide?

**Changing the response definition adds almost no independent evidence.** The selected gene panel ranked partial responders higher in 22 of 24 comparisons. Twenty already crossed the shrinkage split used to select those genes. The remaining four all used the same comparator.

## Response and selection

The [GEIS trial supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) reports 4 partial responses (PR), 16 stable cases (SD) and 2 progressive cases (PD) in Figure 1A. Figure 2C includes all 4 PR and both PD but only 4 of the 16 SD. This shows endpoint enrichment. The reason for inclusion is unresolved. The original [ten-gene score](../../2026-12-12-emc-lung/figure/README.md) uses all printed rows and their positive directions.

| First group versus second | People | Higher ten-gene score | Higher numeric ID |
|---|---:|---:|---:|
| Any shrinkage vs none | 5 vs 5 | 25/25 | 23/25 |
| Same comparison, EWS only | 5 vs 3 | 15/15 | 15/15 |
| PR vs all others | 4 vs 6 | 22/24 | 22/24 |
| PR vs no shrinkage | 4 vs 5 | 20/20 | 19/20 |
| PR vs SD among those with shrinkage | 4 vs 1 | 2/4 | 3/4 |
| SD vs PD among those without shrinkage | 3 vs 2 | 6/6 | 0/6 |

The last row is a possible biological distinction worth preserving. It depends on two progressions and was inspected after selection. All comparisons reuse these ten people. No row is an independent clinical test.

**Why include ID?** An arbitrary ordering can look informative in a small selected subset. Even the printed number matched the overall PR ordering fraction. It disagreed completely on SD versus PD without shrinkage. ID is a diagnostic control with unknown assignment. No patient attribute, date, collection site or processing history is inferred. Of 252 ways to label five of ten as shrinkers, eight separated the IDs at least as strongly in either direction. Preserving both partner counts and using all ten left one of 56. These are descriptive counts after noticing the pattern, without an assumption of random allocation.

## Do immune counts track the score?

The ten published identifiers and shrinkage groups agree between Figure 2C and Supplementary Table 3. The patient-level link does not establish that the assays used the same tissue, time or anatomical location. All ten had positive peritumoral staining for each marker and absent lymphoid aggregates. Only intratumoral measures varied.

| Intratumoral measure | Higher in shrinkers, ties worth half, of 25 | Rank correlation with panel | Rank correlation with VEGFA RNA |
|---|---:|---:|---:|
| CD3 cells | 8 | −0.22 | −0.49 |
| CD8 cells | 11 | −0.10 | −0.60 |
| CD8/CD3 ratio | 11 | −0.21 | −0.69 |
| CD163 cells | 11.5 | +0.03 | −0.07 |

The three CD3 values below one cell per square millimeter were tied below all others. Across all 13 possible rankings including ties, CD3 gave 7 to 9 wins. Among the EWS cases CD3 was lower in shrinkers in 13/15 comparisons. There are just three EWS comparators without shrinkage.

A [pleural EMC case report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9527174/) discusses VEGF, macrophages and possible exclusion of CD8 cells. This prompted a separate VEGFA check after the panel analysis. Higher VEGFA RNA tracked fewer CD8 cells in these ten cases. Removing one person at a time gave rank correlations from −0.71 to −0.50. CD163 showed little association with VEGFA. Five CD8 counts were zero. RNA, VEGF protein and immune function are different measurements. The ratio shares its numerator with CD8. All [44 comparisons](genes.csv) are exploratory and correlated. These findings do not establish an immune mechanism, identify biopsy site or support a treatment decision.

## Reproduction and limits

Run `python audit.py` with Python 3.10 or later. It checks the supplied CSVs against regenerated results. Optional `--pdf PATH` verifies the supplement hash only. The source image and extracted text on PDF page 24 (printed page 23) were checked against [immune.csv](immune.csv), which preserves the printed ratios and positive cell counts per square millimeter. Figure 2C on PDF page 7 was visually cross-checked against the [prior transcription](../../2026-12-12-emc-lung/figure/values.csv). No individual surfactant values are supplied there.

- [Pairs](pairs.csv) reranks within each contrast. [Fixed scores](fixed_score.csv) decomposes the PR result using a single ranking across all ten. The directions agree in the within-group contrasts. [Correlations](correlation.csv) use Spearman ranks with average ties, retaining the ten-person panel scores. [Allocation](allocation.csv) and [censoring](censoring.csv) document the sensitivity checks.
- [Plan](plan.md) records timing. The [prior search](../../2026-12-12-emc-lung/trial/geis-review.md) remains relevant. Additional Europe PMC searches on 13 December 2026 combined EMC's full name with pazopanib, immune markers and VEGF or Notch, and GEIS-32 or pazopanib sensitivity terms with surfactant markers or biopsy site. We identified no prior report of this specific decomposition in those searches. Main article access and full coverage remain unresolved. Do not claim novelty. These ten observations offer a caution about reusing selected outcomes, insufficient grounds for a separate response paper.
