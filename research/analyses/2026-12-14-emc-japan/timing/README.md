---
id: DOC-EMC-TURKEY-TIMING
title: A ten-month difference between a survival table and two graphs in EMC
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Reconcile two reported timelines and examine how they affect interpretation of lung spread and chemotherapy.
scope: Thirteen histologically diagnosed cases in one retrospective surgical series.
audience: [external reviewers, maintainers]
---

# A ten-month difference in reported follow-up

**One table and two graphs put the same events on different timelines.** In [Ulucaköy et al., Table 1 and Figures 3 and 4, p. 1185](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387953/), the seven deaths and six other follow-up endings all appear about ten months later in the figures. The difference changes the five-year estimate by 17.3 percentage points for the series and by 16.7 points in the group with lung spread. Neither timeline is verified against the original records. **Do not replace the published numbers with reconstructed ones.**

These are overall survival summaries for a surgical series, including a subgroup that developed lung metastases. The time origin is unclear. Nothing here estimates survival from the onset of lung spread or response of a lung tumor.

## What changes

| Outcome | Using Table 1 times | Adding ten months to every time | Published summary |
|---|---:|---:|---:|
| Mean follow-up ± sample SD, months | 42.8 ± 19.9 | 52.8 ± 19.9 | 52.8 ± 19.9 |
| Median follow-up (range), months | 42 (14–86) | 52 (24–96) | 52 (24–96) |
| Median overall survival, months | 51 | 61 | 61 |
| Three-year survival | 75.5% | 92.3% | 92.3% |
| Five-year survival | 34.5% | 51.8% | 51.8% |
| Five-year survival, lung spread recorded (6) | 16.7% | 33.3% | 33.3% |
| Five-year survival, chemotherapy recorded (5) | 0% | 20% | 20% |

The two calculations use **the same people in the same order**. In the table the sixth death occurs at month 51. In the graphs it occurs near month 61, just after five years. The [risk sets](risk.csv) show why one event matters. Only three people are still being observed immediately before that death. The estimated fraction surviving falls by a third of its previous value. This is an illustration of timing sensitivity in a small series, not a new prognosis.

The [2020 conference summary](../turkey/README.md) already gives the longer range, 61-month median and 51.8% at five years. The agreement supports a common underlying summary. It adds no independent patient evidence. The full journal and archive PDFs agree. The source discrepancy goes beyond online text extraction. Without case dates, a time-origin definition and analysis output, we cannot determine whether different clocks, a table production problem or another explanation accounts for the gap. Updating only survivors cannot explain the death marks.

## Chemotherapy and lung spread are entangled

| Lung spread in Table 1 | Postoperative chemotherapy | No postoperative chemotherapy |
|---|---:|---:|
| Yes | 5 | 1 |
| No | 0 | 7 |

The paper describes the selection of people with advanced disease for chemotherapy. The table gives no drug names, dates of spread or dates of chemotherapy. The authors report shorter survival in the chemotherapy group. All five were in the six-person group with lung spread. Only one person with lung spread lacked a chemotherapy entry, and none of the seven without lung spread had chemotherapy. These groups are too different to estimate treatment benefit or harm. The authors also note this selection issue. Grouping people by events that may have occurred during follow-up introduces another timing problem.

## Testing the explanation

This is a post hoc consistency check. The ten-month difference was first apparent in the minimum, maximum and median follow-up. Among simple increasing linear transformations, the two ranges have identical width, so matching both endpoints exactly forces a scale of one and an offset of ten. Approximate landmarks alone would not identify the offset. We checked against the [plotted marks](../survfig/README.md) and every available subgroup rather than selecting the best matches.

- Use the published death flag and treat the other observations as censored at last follow-up. Apply ordinary Kaplan–Meier estimation. Count a death before a withdrawal at the same recorded month. Include events at the stated horizon. The median is the first time survival reaches or falls below one half. We avoid extrapolating a positive estimate past the last observation.
- [Table 3](published.csv) has 19 rows of survival estimates. Sex and side cannot be linked to follow-up from Table 1. The remaining 15 include the overall row and both levels of age, extremity, tumor size, radiation, chemotherapy, recurrence and lung spread. These rows reuse people. Treating the printed figures as rounded to tenths of a percent, including trailing zeros and allowing half-unit ties, the original times match 2 of 15 three-year and 7 of 15 five-year entries. The shifted times match **15 of 15** and **13 of 15**, respectively. All 13 calculable medians agree after the shift. See the [complete reconstruction](reconciliation.csv).
- For the recurrence group no one remains under observation at month 60 under either clock. Carrying forward the last 30% from month 57 would add one match, giving 14 of 15 with the shift. Without recurrence, 43.8% printed matches the unshifted data. With the shift, the estimate at 60 is 65.6%, falling to 43.8% at month 61. Two pairings conflict even without Table 1 under the standard median definition. The nonrecurrence row reports 43.8% at 60 but a median of 61, and the male row reports 56.3% at 60 but a median of 56.
- Two other medians are never reached in either reconstruction. Could they be means? Integrating each shifted curve through the last follow-up at 96 months gives **75.4** months for radiotherapy and **86.17** months for those without lung spread. The table labels the values 75 and 86 as medians. For a diagnostic check we used the conventional Greenwood variance for the integrated curve, summing squared remaining areas multiplied by d/[n(n−d)] over deaths with d < n, where n is the risk set and d the deaths at that time. Normal limits at 1.96 standard errors are 52.9–97.9 and 68.6–103.8. The first pair matches print and the second differs by about 0.1 at each end. A match cannot establish which statistic was used.
- All seven two-group log-rank P values match Table 3 to three decimals under both timelines, including 0.024 for chemotherapy and 0.085 for lung spread. A common time shift leaves event order and risk sets unchanged, so these checks support the grouping but cannot determine which timeline is right.
- To test uniqueness, keep the shifted death times, last observation and tied withdrawal fixed. Vary the other four censor times over integer months between the same surrounding deaths, maintaining order and distinct times. The [code](check.py) finds 38 combinations consistent with the rounded summary in Table 2 and identical overall Kaplan–Meier drops. These are synthetic alternatives, not proposed patient dates. The charts provide timing information beyond summary statistics.

## Verification and decision

Run `python check.py` for the offline audit. Add `--fetch` to verify the versioned [XML and checksum](source.json) and reproduce the [Table 1 indicators](indicators.csv), [Table 2 summary](baseline.csv) and Table 3 entries from source. The formula for a log-rank comparison sums observed minus expected deaths in one group and uses the hypergeometric variance under equal event hazards. A separate AI implementation reproduced the medians and tests and the last-step alternative. [Check the pathology and possible cohort overlap](../pathology/README.md) before interpreting a histology-specific rate. The analysis uses the authors' classifications. No individual was linked to another source.

Seek independent review of Tables 1–3, the plots and the source of time zero. The most useful clarification would identify how follow-up was defined for each, explain the constant difference, verify the last comparison for recurrence and distinguish medians from restricted means. This result supports a focused clarification. It cannot adjudicate the actual prognosis or the effects of chemotherapy.
