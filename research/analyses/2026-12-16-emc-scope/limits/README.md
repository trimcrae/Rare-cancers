---
id: DOC-EMC-MEDIAN-METHOD-20261216
title: Can the median interval coexist with five early events?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test whether the lower confidence limit for median progression-free survival excludes a proposed explanation for the six-month counts.
scope: Synthetic compatibility checks for the dedicated GEIS-52 EMC cohort, ASCO 2025 abstract 11513.
audience: [external reviewers, maintainers]
---

# Can the median interval coexist with five early events?

**Yes. A confidence limit of 5.7 months need not mark the day anyone progressed or died.** In a synthetic example, the same 23 records yield 16 still observed without progression, a six-month estimate of 77% and a median of 13.2 months with 95% limits of 5.7 and 20.7. No change in the cutoff between these calculations is needed. This removes one potential objection to the [five-event explanation](../../2026-12-16-emc-context/landmark/README.md). The actual number of events remains unknown.

## What the reports specify

The [dedicated EMC abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) gives the figures and an eight-week scan schedule. [Protocol version 8](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download) specifies the week 24 scan on p. 45, binomial percentages and Kaplan–Meier estimates on p. 65 and possible censoring at the last assessment on p. 66. The Brookmeyer–Crowley reference on p. 62 concerns Stage 1 sample size. These passages leave the expansion's median interval method open.

A [separate, earlier soft-tissue study in the program, supplement p. 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf#page=7) names SPSS Statistics 26. That suggests one method to test. It tells us neither the software used for the expansion nor how the authors computed these limits.

## A worked example

[IBM's version 26 algorithms manual, PDF pp. 597–599](https://public.dhe.ibm.com/software/analytics/spss/documentation/statistics/26.0/en/client/Manuals/IBM_SPSS_Statistics_Algorithms.pdf#page=597) describes an estimate of uncertainty based on how quickly the Kaplan–Meier curve falls near its midpoint. We apply that standard error formula and choose a symmetric normal interval of the median plus or minus 1.96 standard errors. This is a calculation from the manual. We did not run SPSS or test coverage in small samples.

- We kept the event order and group assignments from a [prior synthetic example](../../2026-12-16-emc-sequence/recheck/README.md). We chose whole days to reproduce the published rounding. One observation ends without an event, then five events occur, then another observation ends without an event. Sixteen remain. The five events reduce the estimated probability to 17/22 or 77.27%. The raw fraction is 16/23 or 69.57%.
- Using 30 days per month for illustration, the median occurs on day 396. The last event time with survival at least 55% is day 280. The first with survival at most 45% is day 444. Divide the drop from 0.57955 to 0.42149 by the 164 days between them. Divide the Greenwood standard error at the median (0.11060) by this slope magnitude to get 114.76 days or 3.825 months. The two limits are **5.702 and 20.698 months**.
- Every exit falls within five days of a multiple of eight weeks. A second example uses 365.25/12 days per month and moves two late events to days 402 and 447. Its maximum offset is ten days. These offsets describe the examples only. Both yield the same rounded interval, unchanged counts from day 168 through 184, prior antiangiogenic versus other group medians rounding to 7 and 13 months, and a two-sided log-rank p-value of 0.10905.

## Which assumption matters?

The earlier objection still applies **if** the lower limit was the first time the lower pointwise survival bound reached 50% or less. Assume a shared six-month cutoff, 22–24 starting observations, no delayed entry, an unweighted Kaplan–Meier estimate rounding to 77%, events before tied censorings and at least 14 remaining after the cutoff. Across all compatible exit orders through that point, the smallest 95% lower bounds are 58.26% with linear Greenwood limits and 52.01% with log-log limits. At exactly 13 remaining, a log-log lower bound can already reach 49.23%. The inversion argument depends on both the method and the number still observed.

**Paper implication.** Retain the separate count and estimate. Do not flag the median limits as an error or infer which method was used. Check a public analysis plan or full report for the median interval method, six-month risk table and rules for counting patients whose last scan was near week 24. These aggregate summaries do not measure lung shrinkage.

Run `python -B check.py` for the arithmetic. Add a directory containing files named as in [sources.json](sources.json) for SHA-256 checks, text anchors with PyMuPDF and separate SciPy checks of survival steps and log-rank results. The IBM formulas were read from the rendered pages by AI. This check has no independent human review.
