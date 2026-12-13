---
id: DOC-EMC-PAZ-POOLED-PFS
title: Which pazopanib population reproduces the published percentages?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check the point estimates in the earlier W06 citation audit against the original supplementary survival curves.
scope: GEIS-32 EMC pooled progression-free survival through month 24.
audience: [maintainers, external reviewers]
---

# Which pazopanib population reproduces the published percentages?

**The 23-person panel reproduces both percentages after rounding.** The median is consistent with about 19 months for either population. The reported 95% confidence interval of 11–27 months remains unverified.

[Wąż et al., p. 2, left column](https://journals.viamedica.pl/oncology_in_clinical_practice/article/download/108816/86091) and [Remiszewski et al., pazopanib paragraph](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) give 74% and 40% at 12 and 24 months. Both cite the same study. This follow-up to the W06 citation check uses all groups on printed p. 5 of the [2019 supplementary appendix](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf). The [abstract](https://pubmed.ncbi.nlm.nih.gov/31331701/) counts 26 treated, 23 eligible for the modified analysis and 22 evaluable for response. Panel C has the size of the modified population. The identities and analysis methods in the corrected article remain unverified.

| Figure 1 grouping | Starting number | 12 months | Before and after median crossing | 24 months |
|---|---:|---:|---:|---:|
| A, RECIST response | 22 | 77.27% | 54.55% to 48.48% | 41.56% |
| B, shrinkage | 22 | 77.27% | 54.55% to 48.48% | 41.56% |
| C, fusion partner | 23 | 73.91% | 52.17% to 46.38% | 39.75% |

Each row is a separate reconstruction. The rows overlap. Each assumes ordinary unweighted Kaplan–Meier estimation, a common time origin at trial inclusion, exhaustive groups, and consistent censoring within a panel.

## Arithmetic and checks

Pool event and censor counts across strata within each panel. The plotted steps put 17 at risk at month 10 with no further drops by month 12. No censoring occurs until the pooled risk set reaches 12. Three censorings reduce the risk set to nine before one event near month 19. A further censoring reduces it to seven before one event near month 21. The curves are flat through month 24. For initial size N the 12-month estimate is 17/N and the 24-month estimate is (12/N) × (8/9) × (6/7). Closely spaced or tied events before the first censoring give the same product in any order. The order of censoring and the two later events matters.

The median crossing stroke spans columns 306–309 on the embedded plots. Its center maps to approximately 19.35 months. Using the full stroke and allowing one extra pixel at the outer edges of the 0- and 40-month axis ticks gives 19.10–19.60 months. That range measures only plot-reading tolerance. The exact median and its integer rounding cannot be recovered. Expanding both event and censor strokes by two pixels on each side preserves their order across the relevant boundaries. The panel C conflict between its final printed censor count and the visible mark after month 30 cannot affect these estimates.

Run `python3 check.py` for arithmetic or `python3 check.py PATH_TO_SUPPLEMENT` to verify the source digest, pooled risk counts, plot calibration, order of relevant marks, and robustness to four color and three stroke-length thresholds. The PDF check used Poppler pdftotext, NumPy 2.3.5 and PyMuPDF 1.26.6. Interpreting labels, reading the flat segments and identifying which strokes show censoring also required visual inspection.

**Keep this as partial corroboration.** The four sources above were evaluated for these quantities on 13 December 2026. Full corrected text and the [correction notice](https://doi.org/10.1016/S1470-2045(19)30589-3) remain unavailable in this reading. No conclusion about overall survival, the intended confidence interval method or a treatment effect follows.
