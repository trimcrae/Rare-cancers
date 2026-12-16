---
id: DOC-EMC-PAZ-DURATION-20261216
title: How many stable cases were still being followed at six months?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check what the pazopanib graph establishes about the duration component of clinical benefit.
scope: All three EMC plots in supplementary Figure 1, from trial inclusion to month ten.
audience: [external reviewers, maintainers]
---

# What happened to the 16 stable cases?

**Fourteen or fifteen of the 16 people classified as having stable disease were still under observation without a progression-free survival event at six months.** The curve favors 14. One step is too close to six months to recover the exact date. All four partial responders remained under observation without such an event through month ten.

In [the 2019 pazopanib supplement, printed p. 5](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf#page=6), the horizontal axis starts at trial inclusion. The numbers in parentheses show no censoring through month ten. We checked every group against its plotted steps. Use each panel separately. They describe overlapping populations.

| Panel and group | At inclusion | At six months, inferred | At ten months |
|---|---:|---:|---:|
| A · Partial response | 4 | 4 | 4 |
| A · Stable disease | 16 | 14–15 | 13 |
| A · Refractory | 2 | 0 | 0 |
| B · Tumor shrinkage | 12 | 12 | 12 |
| B · No shrinkage | 10 | 6–7 | 5 |
| C · EWSR1 positive | 20 | 17–18 | 16 |
| C · TAF15 positive | 3 | 1 | 1 |

Panel A therefore supports 18–19 of 22 still observed and progression-free at six months. Panel B gives the same range. In panel C an extra early drop gives 18–19 of 23. A survival curve does not identify progression versus death or the reason that the starting populations differ. The [later censoring question](../../2026-12-13-emc-pazopanib-stability/figure/README.md) in C concerns months 30–40 and does not affect this early count.

## What duration can tell us

The [registered clinical benefit outcome](https://clinicaltrials.gov/study/NCT02066285) mentions complete response, partial response or stable disease for six months or longer and symptom improvement. If six months of uninterrupted control from inclusion is required, at most 19 of these 22 could qualify. The graph alone supplies no positive lower bound for the combined outcome. It does not date a first response, distinguish treatment discontinuation from continued observation or measure symptom relief. In particular, a partial responder followed for ten months could have responded late. The registry wording by itself cannot establish how symptoms were collected or who assessed them.

## Why keep a range?

In panel A the green curve drops around 4.1, 5.9 and 7.7 months. The second drop spans columns 156–159 in the original 629 × 504 image. The 0 and 40 month ticks span columns 91–93 and 537–538. Linear interpolation using the extremes gives 5.66–6.10 months. Weighted centers under 12 color and stroke-length settings on each of the three plots all lie between 5.87 and 5.93 months. The ranges describe reading precision. They do not account for visit schedules, rounded source dates or how events on the cutoff were counted. At 24 weeks (168 days, roughly 5.52–5.60 months using 365.25/12 or 30 days per month), 15 of the 16 appear still followed without progression. That earlier landmark cannot replace six months.

[Plan and amendment](plan.txt) · [Source records](sources.json) · [Step positions and risk rows](steps.csv). Run `python -B check.py` for bounds and `python -B check.py RAW_DIRECTORY` with the two files named in the manifest for the original text, hashes and plot checks using PyMuPDF and NumPy. The script counts vertical strokes, compares sampled plateau heights to the implied fractions and checks each risk row. The six-month reading is AI-assisted and awaits human verification. Seek dated duration and symptom assessments linked to response status in the same population. The appendix describes a proposal-based sharing period of five years. Present availability is unknown.
