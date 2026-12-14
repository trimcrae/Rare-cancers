---
id: DOC-EMC-IMMUNOSARC-PRECISION
title: How precise was the six-month result in IMMUNOSARC I?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test the survival interval against the original figure and a sample-size bound.
scope: Phase II results in the mixed sarcoma trial and fixed-time survival intervals in Table 3.
audience: [external reviewers, maintainers]
---

# How precise was the six-month result in IMMUNOSARC I?

**The point estimate checks out. The uncertainty needs clarification.** In [the original paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) the investigators estimated that 48% of the phase II efficacy group were alive without progression at six months. The reported 95% confidence interval of 41% to 55% is too narrow for standard Kaplan–Meier calculations using at most 49 people. A wider interval would mean less certainty about the rate. This concerns **all sarcoma types together**. It leaves the [four observed EMC histories](../mixed/README.md) unchanged.

## Two checks that do different jobs

**Reconstruction from the picture.** The [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf) describes Kaplan–Meier estimation from enrollment on p. 3. Figure 3 on p. 6 shows 49 bars. Treat a bar ending with an arrow as censored when last assessed without progression. Treat other endings as events. The last colored pixel sets the approximate time. A star only marks an objective response.

There are 20 events, a censoring, one event, a censoring and four more events by the nominal six-month position. That leaves 22 under observation. The Kaplan–Meier calculation gives (29/49) × (27/28) × (22/26) = 48.29%. The fraction 22/49 would treat the two earlier losses differently.

| Method on the published bars | Lower | Upper |
|---|---:|---:|
| Printed 95% interval, p. 3 | 41% | 55% |
| Approximate 95%, linear Greenwood | 34.13% | 62.45% |
| Approximate 95%, log–log Greenwood | 33.65% | 61.47% |
| Diagnostic comparison using one standard error | 41.06% | 55.52% |

The reconstructed standard error is 7.23 percentage points. Rounding the estimate and error separately and using one error on each side gives 48 ± 7. That resemblance cannot establish the authors' method. Even in the same table a blanket explanation is doubtful. With at most four locally advanced cases, 25% under ordinary Kaplan–Meier would require three events among four before any censoring. One standard error gives approximately 3–47% after rounding, compared with 2–48% printed.

[Changing the ends of the bars](km.csv) by three pixels, including moving censors in the opposite direction to events, makes a nearby non-EMC bar relevant. The two standard 95% intervals remain appreciably wider in those scenarios. We cannot read exact times, adjudicate tied observations or supply corrected intervals. These are estimates for comparison only.

**A check that needs no plotted times.** Even complete follow-up would give a standard error of about 7.1 percentage points with 49 observations near 48%. Standard 95% limits need about 1.96 times that error on each side. Allowing half a percentage point of rounding in every printed number, a linear interval this narrow would need **at least 171 starting observations**. Taking all 52 phase II participants or even the 68 across both phases would still fall short.

For ordinary unweighted Kaplan–Meier with everyone present at the start, let S be survival before a drop, r the risk count and d the events then. Since r ≤ NS for N starters, and S' = S(r−d)/r, the Greenwood increment d/[r(r−d)] is at least (1/S' − 1/S)/N. Summing these increments and multiplying by the final squared survival gives a variance of at least S(final) × (1 − S(final))/N. Censoring can increase the variance at a given survival level. Tied events are covered by d.

For a monotone transformation g, the usual approximate normal interval on that scale needs half-width at least 1.96 × |g'| × √[S(1−S)/N]. [The transformation check](transforms.py) allows the widest printed limits and lower bounds on both factors over the whole rounding range. The minimum starting sizes for linear, log, logit, log–log and arcsine square-root intervals are 171, 165, 168, 167 and 169. Even allowing a full percentage point in either direction, the smallest bound is 141. This test does not cover arbitrary models, external information, weighted estimators, nonstandard intervals or reporting conventions.

## How far the issue extends

The [printed values](printed.csv) cover all four fixed-time percentages with numerical intervals in the phase II Results paragraph and all 55 in Table 3 on pp. 7–8. Row 1 and 2 are the first and second subgroups in print order. Phase II central and local six-month PFS and 12- and 18-month overall survival each fail the linear 95% bound. The following checks concern only fixed-time percentages. Median times and rows without numerical limits have different requirements.

- Giving each Table 3 subgroup the entire parent sample of 49 clinical or 28 expression cases already rules out 51 of 55 intervals. For the other four, Table 1 caps locally advanced at four and previous antiangiogenic treatment at 11. The two TAL1 groups are both nonempty, so each has at most 27 of 28. Under these subgroup restrictions [all 55](bounds.csv) fail with half-point rounding and 50 with one-point tolerance.
- For each split with two numerical intervals at the same endpoint, sum the two lower bounds on required sample size. [All 27 sums](pairs.csv) exceed even 49 under either rounding tolerance. At 18 months the baseline extent comparison has a numerical interval only in the metastatic group. Repeated outcomes and overlapping groups make these checks dependent. They are not 55 independent discoveries.
- For a linear interval with percentage limits L and U, allow half-width (U−L)/2 plus the rounding allowance. Where an endpoint is 0 or 100, use the opposite side with twice the rounding allowance to permit clipping. Minimize S(1−S) over the permitted point estimate range. Using a multiplier of one instead of 1.96 removes the sample-size contradictions alone.

The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf), statistical analysis on p. 7, names SPSS 26 without specifying the interval construction. On p. 9 the plasma IL-16 paragraph prints 20.6 with 95% limits 19.2–20.1. The estimate exceeds the printed upper limit. Check that entry separately before reuse. [Source checks](../mixed/sources.json) include the correction searches. No linked explanation emerged.

## Decision and replay

**Shelve a standalone paper. Prioritize human verification of the interval labels.** The precise question for the study team is which population, standard errors, confidence level and transformations produced the fixed-time limits on p. 3 and in Table 3. The original output with numbers at risk would settle this. An alternative documented method could change the interpretation. Do not substitute the reconstructed interval, infer an effect in EMC or apply this critique to the separate IMMUNOSARC II abstract.

Run `python check.py` and `python transforms.py` offline. `python check.py --pdf PATH` checks the original digest, [bar positions](bars.csv), phase II estimates and all 55 table entries using PyMuPDF, NumPy and Poppler. Add `--write` to regenerate the CSVs. This reads the chart separately from [the color-key check](../mixed/figure.py). `python scipy_check.py` reproduces both intervals with [SciPy's censored survival estimator](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ecdf.html) using pixel order only. [Analysis sequence](plan.txt) records the exploratory decisions. A separate AI reviewer reproduced the main result and challenged the one-standard-error interpretation. No independent human statistical review has been obtained.
