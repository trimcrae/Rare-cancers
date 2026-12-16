---
id: DOC-EMC-SURVIVAL-CURVES-20261216
title: What do the two numbers around 12.4 months measure?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Resolve the interval label and independently challenge the six-month reading of a mixed chondrosarcoma study.
scope: Published Figures 2 and 3 and Table 2 of the apatinib series.
audience: [external reviewers, maintainers]
---

# Do the limits describe patients or the estimate?

The [Xie abstract](https://pubmed.ncbi.nlm.nih.gov/32547189/) calls 7.0 and 21.2 months the first and third quartiles of progression-free survival. That would place the middle half of event times between those values. The [Results](https://pmc-oa-opendata.s3.amazonaws.com/PMC7237692.1/PMC7237692.1.pdf#page=4) identify the same numbers as 95% confidence limits around a median of 12.4 months. Those limits describe uncertainty in the estimate.

**Use the interval label in the Results.** Figure 2 shows the lower and upper dashed confidence bands crossing 50% at approximately 7.0 and 21.2 months. The solid curve crosses 50% at 12.44 months. It falls below 75% at about 6.47 months, before the alleged first quartile. The upper time of 21.2 happens to fit both interpretations. Ordinary survival quartiles refer to the first time the curve reaches or passes the corresponding threshold. Alternative methods and versions of the analysis remain possible.

## Two independent checks of the graphs

This AI check followed the [primary reconstruction](../apatinib/README.md). The endpoint conflict was already known. This calculation uses separate graph measurements and the reported interval endpoints. Neither exercise recovers individual records. No human verification is implied.

* On PDF pages 5–6, Figure 2 has zero to 42 months between pixel columns 436 and 4429. Figure 3 spans zero to 48 over that width. Each uses 100% at row 210 and 0% near 3092.5. The [script](check.py) verifies axis ticks and selected strokes directly in the original JPEGs extracted with Poppler. The solid line at six months is close to row 904, or 75.9%. Its next step falls near column 1051. The lower band crosses half near 1102, the solid line near 1619 and the upper band near 2452. Even nine pixels horizontally are less than 0.10 months here.
* Figure 3 stays above 50% until column 3938, about 42.10 months. The last drop from roughly 55% to 28% is consistent with one death among two at risk. With no later deaths, censoring that last event instead would have left the median unreached. This sensitivity example illustrates fragility. There is no basis to recode the event. No patient has been assigned a histology from this graph.

## An interval check that uses no image pixels

For a survival probability S, suppose limits L and U are equidistant from S on the log of the negative log scale. Inverting the midpoint gives S = exp(−√[log(L) log(U)]). Allow half a unit of rounding in the second decimal of each printed percentage. Table 2 then gives these ranges.

| Month | Limits printed | Implied point | Point printed |
|---|---|---|---|
| 6 | 55.90–87.75% | 75.899–75.912% | 72.90%, also 76.40% in Table 3 |
| 12 | 33.93–71.59% | 54.819–54.830% | 54.82% |
| 24 | 2.22–32.15% | 12.500–12.520% | 12.46% |

The first range contains the reconstruction from event counts, the second preserves the published value and the third misses slightly. Thus the calculation supports about 76% at six months under one method. The authors' exact procedure remains unknown. All three estimates concern 33 patients with multiple diagnoses. The three EMC patients' individual outcomes cannot be isolated here.

[Comparison rows](checks.csv) · [Source receipt](sources.json) · Run `python -B check.py` or supply a folder with the original PDF named `paper` for image checks using NumPy, Pillow and pdfimages. Obtain the statistical export and the exact interval method before replacing the reported rates.
