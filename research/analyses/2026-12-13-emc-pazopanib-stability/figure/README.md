---
id: DOC-EMC-PAZ-FIGURE-READ
title: What the GEIS-32 risk tables imply for stable disease
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Independently check a joint statement derived from the published EMC survival plots.
scope: The response-evaluable GEIS-32 EMC cohort and its supplementary figures.
audience: [maintainers, external reviewers]
---

# What the two risk tables imply for stable disease

Among the 16 classified as stable disease, **6 of 8 with reported shrinkage and 1 of 8 without it remained at risk for progression or death at 20 months from trial inclusion**. No one in the stable group had been censored by then. This retrospective contrast is derived from two tables. The study did not directly print this comparison in the supplement. The grouping may use information acquired over follow-up.

## The partition

[Supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf), printed p. 5. Assume that Figures 1A and 1B partition the same 22 people, with common follow-up, endpoint, time grid and censoring rules. Figure 1A says “RECIST response.” We treat its fixed categories as the reported response groups. Verify “best” and the window used for shrinkage against the complete corrected report before relying on those terms.

Each number in parentheses counts censorings since the previous column, as supported by the plotted marks. The event count is the fall in the risk set less these censorings. In 1A all four partial responders leave by censoring, three in months 10–20 and one in months 20–30. In 1B every censoring in these intervals belongs to the shrinkage group. Both refractory cases have events before month 10, when every event in 1B occurs in the group without shrinkage. Thus the nonstable cases can be placed using 1A and 1B alone. Subtract counts, never survival probabilities.

| Stable disease | At risk at months 0, 10, 20, 30, 40 | PFS events in successive ten-month intervals | Censored in those intervals |
|---|---|---|---|
| Shrinkage | 8, 8, 6, 1, 1 | 0, 2, 1, 0 | 0, 0, 4, 0 |
| No shrinkage | 8, 5, 1, 1, 0 | 3, 4, 0, 0 | 0, 0, 0, 1 |

If all information after month 20 is discarded and no nesting assumed, the tables allow either 6/8 versus 1/8 or 7/9 versus 0/7 at month 20. The second requires a partial responder in the group without shrinkage. Supplementary Figure 2C and Table 3 independently support the first assignment within the same study. In the selected ten tumors, dimensional response corresponds to shrinkage for four partial responses and one stable case. The other five include three stable cases and both progressions. These labels corroborate the mapping if the cases and definitions coincide. They cannot determine timing and are no independent validation sample.

## Checking the artwork

The 1A and 1B month-20 plateaus agree with 7/16 for stable disease, 10/12 with shrinkage and 1/10 without shrinkage. The latter two include nonstable groups. The plotted 1A stable and 1B shrinkage curves each show a censoring just after month 20 before the next drop. Their later levels agree with (7/16) × (5/6) and (10/12) × (5/6). After month 20 the crude fractions still at risk no longer measure survival. The displayed P values apply to the original comparisons.

The molecular panel 1C starts with 23, including an extra early event relative to A/B. Its EWSR1 row goes from 2 at risk at month 30 to 1 at 40 and prints zero censored for this interval. The curve remains flat with a visible censor mark near 31 months, also seen in 1A and 1B. Preserve this discrepancy. The 1C counts do not enter the derivation.

Run `python3 replay.py` for integer enumeration alone or supply the downloaded PDF as the sole argument for the source check. The latter uses Poppler pdftotext and PyMuPDF (tested 1.26.6). It verifies the PDF digest, parses every risk row, tests colored line heights where risk remains positive, and counts marks on visually identified plateau segments. All three panels agree on the horizontal positions of the censor marks. Panel letters, axes, intervals, order of steps and the Figure 2C/Table 3 alignment also require visual inspection. No original PDF or individual records are included.

## Evidence and limits

This independent reading on 13 December 2026 concerns only the numerical implications of the original tables. It covers every plotted group and every column. See the parallel trial, source-access and wider evidence checks before considering any broader claim.

- **Evaluated.** [2019 abstract](https://pubmed.ncbi.nlm.nih.gov/31331701/) and supplement printed pp. 5, 6, 23–24. The abstract gives 26 treated, 23 eligible, 22 evaluable and four objective responses. The data-sharing statement described a five-year proposal window. Current availability is unknown.
- **Evaluated.** [Earlier abstract](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062) describes best RECIST responses at an earlier cutoff, 1 partial, 17 stable and 2 progressing among 20, with 75% printed for the 17. No patient transitions or additional independent sample can be inferred. [NCT02066285](https://clinicaltrials.gov/study/NCT02066285) specifies follow-up of target lesions to progression and a 48-week outcome time frame. It posts no results and does not establish a fixed time for the shrinkage label.
- **Evaluated for definition.** The [2020 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) reports some shrinkage in 55%, consistent with 12/22. Its threshold wording is ambiguous. The [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) also cannot establish when shrinkage was determined. These summaries reuse the trial.
- **Unavailable evidence in this reading.** Full [article](https://doi.org/10.1016/S1470-2045(19)30319-5) and [correction](https://doi.org/10.1016/S1470-2045(19)30589-3). Check the parallel retrieval results for updates. The supplement does not specify an exact minimum decrease or show that the grouping was available at a first scan. Longer follow-up may offer more opportunities to record a decrease. Both classifications and progression may depend on overlapping scans. No prospective rule, treatment effect, or individual prognosis follows. Keep this as a descriptive finding. A more useful comparison requires a defined early assessment and subsequent outcomes among those still at risk at that assessment.
