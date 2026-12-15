---
id: DOC-EMC-LOCAL-CONTROL-UNIT
title: Which lung tumors stayed controlled at three years?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Reconcile a sarcoma review's time points, units of observation and summary statistics.
scope: All 53 displayed rows, 15 radiation references cited for local control and both surgical figures.
audience: [external reviewers, maintainers]
---

# What does the reported 87.8% describe?

The [Kretzschmar review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12804006/) compares surgery and focused radiation for lung metastases from sarcomas. The abstract describes three-year local control after radiation as a **weighted median of 87.8%** and mentions 15 studies. The Results describe control per metastasis with a range of 78.1% to 98.5%. There are two separable questions. One concerns the source used for the lower end of the range. The other concerns the inputs to the summary.

Local control asks whether the treated site grew again. A controlled tumor may have stayed the same size, and the patient may have developed new tumors. These percentages span multiple sarcoma types. They cannot tell a patient with EMC the chance of tumor shrinkage.

## A patient value entered a tumor column

[Lee et al., Results and Figures 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10105948/) explicitly give both units. Six people experienced eight local failures. Three failures occurred in one person. The paper also gives different follow-up times by unit. [Table and figure checks](../lee/README.md) retain a separate discrepancy in the numbers of lesions.

| Local control | 1 year | 2 years | 3 years |
|---|---:|---:|---:|
| Lee, per treated tumor | 100% | 88.3% | **73.6%** |
| Lee, per patient | 100% | 84.6% | **78.1%** |
| [Review supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/mmc5.docx), Lee row | 100% | 84.6% | **78.1%** |

The supplement's two distinctive values match the patient series. The tumor estimate lies **4.5 percentage points below** the review's stated minimum. The supplement itself labels the column simply as SBRT local control. It is the review's Results that describe a per-metastasis analysis. The main reference is 32. In the supplement find Lee 2023 by name, since its printed number 33 leads elsewhere.

## How many values enter the comparison?

The Results cite 15 radiation papers. Thirteen have numerical control entries in the supplement. Within those rows, nine give a one-year value and **five** give a three-year value. The other two cited papers fall below the supplement's size cutoff. The number 15 can describe studies with local control information at any time. It cannot be used as the count with displayed three-year results.

| Three-year radiation entry | Review patients | Review tumors | Control as displayed |
|---|---:|---:|---:|
| [Song](https://pubmed.ncbi.nlm.nih.gov/39680241/) | 36 | 54 | 92.3% |
| [Asha](https://pubmed.ncbi.nlm.nih.gov/36914598/) | 50 | 109 | 88.0% |
| [Lee](https://pubmed.ncbi.nlm.nih.gov/37061679/) | 39 | 71 | 78.1% |
| [Navarria](https://pubmed.ncbi.nlm.nih.gov/35987453/) | 44 | 71 | 98.5% |
| [Dhakal](https://pubmed.ncbi.nlm.nih.gov/21277105/) | 14 | 74 | 82.0% |

These are the [review inputs](points.csv), including the disputed Lee entry. The Navarria abstract confirms 98.5% at 12 months. Its three-year value here comes from the supplement. Dhakal's abstract says 15 people received radiation. Using 15 leaves the weighted median unchanged. Patient and lesion counts at enrollment are imperfect weights for time-to-event estimates. We used them as tests of reproducibility only.

## The published numbers have more than one explanation

| Calculation | Simple mean | Ordinary median | Median weighted by patients | Median weighted by tumors |
|---|---:|---:|---:|---:|
| Radiation at three years, five visible entries | 87.78% | 88.0% | 88.0% | 88.0% |
| Same, substituting Lee's per-tumor measure | 86.88% | 88.0% | 88.0% | 88.0% |
| Radiation at one year, nine entries plus Gutkin | 95.06% | 96.0% | 96.0% | 95.0% |
| Surgery at three years, two entries | 89.60% | 89.6% | 89.2% | Unavailable |

With the five displayed radiation entries, sorting the values gives 78.1, 82, **88**, 92.3 and 98.5. The middle value remains 88 when weighting by the reported numbers of people or tumors. Including the 88% row moves the cumulative weight from 53 to 103 of 183 people and from 145 to 254 of 379 tumors. Neither has a tie at halfway.

Ordinary means reproduce both printed radiation summaries to one decimal place and the surgical figure. **This does not identify the authors' calculation.** The patient-weighted mean after replacing Lee alone is 87.843%, which also rounds to 87.8%. Other weights, interpolation conventions, unrounded values or unpublished inputs remain possible. The review describes patient weighting for the overall survival model, with no equivalent calculation specified for local control. Its two critical-risk exclusions concern survival. Neither is among the five listed here.

### What about the smaller studies?

- [Gutkin](https://pmc.ncbi.nlm.nih.gov/articles/PMC9976442/) reports 100% at one year and 96% at two. The only reported failure occurred at 15.2 months. We included the explicit one-year value in the ten-report test. No three-year estimate was carried forward.
- [Mehta](https://pmc.ncbi.nlm.nih.gov/articles/PMC3807836/) reports 94% at 43 months and one failure after initial shrinkage. [Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC3807836.1/SRCM2013-360214.001.jpg) drops once near month 11 and then stays level. It shows lesions at risk, with an axis labeled progression-free survival and a caption describing local control. As a sensitivity test only, carrying 94% to both landmarks gives ordinary means of 94.96% and 88.82%. The weighted three-year medians stay at 88%.
- The [Lindsay check](../lee/README.md) questions the one-year attribution of a crude 95%. Omitting that entry from the ten-report reconstruction also gives a mean rounding to 95.1%. Separate [follow-up checks](../salvi/README.md) identify uncertainty in the time origins. These results argue against inferring a unique algorithm.

## Two other retrieval checks

The incorrect printed number alongside Lee leads to [Ahmed et al.](https://pubmed.ncbi.nlm.nih.gov/34992029/), a study of lung surgery for metastatic osteosarcoma. The indexed abstract confirms that this paper cannot supply Lee’s radiation result. In a separate [title search](../../2026-12-15-emc-lung-retrieval/README.md), a pediatric paper matched both lung and radiation terms. Its [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11127211/#tbl0001) accounts for all seven patients with three osteosarcomas including one telangiectatic variant, two Ewing sarcomas, one embryonal rhabdomyosarcoma and one synovial sarcoma. This resolves the title lead without adding an EMC case.

## What a correction should resolve

First confirm the unit with Lee's two curves. Request a list of contributing studies at each time, the unit, weight and summary rule per value, and how mixed patient and lesion estimates were handled. Report the number of studies at each time separately from the number reporting control at any time. Keep this distinct from the [reference numbering discrepancy](../../2026-12-15-emc-bone/rad/README.md). Neither check establishes a change in the published overall survival comparison.

[All calculations](scenarios.csv) · [Source links and hashes](sources.json) · [Exploratory plan](plan.txt). Run `python -B check.py` offline or append a directory containing the files named in the source log. The raw check parses the supplement, the main report, the two smaller papers, the Lee article and PubMed abstracts. It uses the earlier verified [author matches](../../2026-12-15-emc-bone/rad/crosswalk.csv). Plot readings are visual. An independent AI calculation reproduced the main numerical comparisons. This is a candidate for human verification, pending the authors' input table and any alternate time definitions.
