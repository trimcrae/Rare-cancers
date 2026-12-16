---
id: DOC-EMC-GEIS-PAIRED-20261216
title: Can 16 people and a 77% estimate both be right?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test a proposed explanation against a published graph from a different cohort in this trial.
scope: Six-month progression-free survival and counts in three GEIS-52 expansion reports.
audience: [external reviewers, maintainers]
---

# Why keep both six-month results?

**The same trial team reported a similar gap for another cancer and supplied a graph that helps explain it.** The paper specifies Kaplan–Meier estimation, a way to allow for incomplete follow-up. Each time a patient progresses or dies the curve steps down. Someone whose follow-up ends earlier without either event contributes up to that point and then leaves the group available for later comparisons. Simply dividing a headcount by the starting number ignores that distinction.

| Diagnosis and primary source | Reported count | Simple fraction | Reported estimate | Evidence available |
|---|---:|---:|---:|---|
| [Clear cell sarcoma, CCS](https://pmc.ncbi.nlm.nih.gov/articles/PMC12981246/) | 11 of 23 | 47.8% | 50.1% | Full text, Figure 2 and supplementary Figure S1A |
| [Dedifferentiated chondrosarcoma, DDCS](https://doi.org/10.1200/JCO.2024.42.16_suppl.11506) | 10 of 23 | 43.5% | 46% | Local assessment, conference abstract |
| [Extraskeletal myxoid chondrosarcoma, EMC](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) | 16 of 23 | 69.6% | 77% | Conference abstract |

These cohorts received sunitinib plus nivolumab. Each had a different prespecified decision rule. See [eligibility, exclusions and denominators](../arms/README.md) and the [EMC threshold](../../2026-12-16-emc-context/landmark/README.md). The table compares ways of reporting outcomes. Do not compare the drugs' effectiveness across diagnoses.

## Check against a published survival curve

The [CCS paper](https://pmc-oa-opendata.s3.amazonaws.com/PMC12981246.1/PMC12981246.1.pdf) defines the outcome from therapy onset, names the method on p. 4 and pairs 11 patients with 50.1% on p. 5. In the [supplementary archive](https://pmc-oa-opendata.s3.amazonaws.com/PMC12981246.1/cancomm.0015.f1.zip), open the Supplementary Materials Word file. Figure S1A shows 23 at risk initially and 11 at six months. There is a small mark on the first plateau after the first drop, consistent with censoring.

Assume a common origin, no later entries, event before withdrawal at ties, and no exits exactly at six months. Treat the count as the number still under observation and progression-free at that time. For each of the 12 exits, try an event or censoring. Of 4,096 possible orders, **only one** rounds to 50.1%. One event leaves 22, one censoring leaves 21, then ten events leave 11. The curve multiplies 22/23 by 11/21 to give 242/483, or 50.1035%. This identifies an order under the assumptions, without recovering anyone's dates or reason for leaving.

Two cross-checks help judge that explanation.

- **Plot.** In the original 4322 × 1611 pixel TIFF, the six-month tick is at column 659 and the line centers on row 767. Rows 1208 and 329 correspond to zero and one. This gives approximately 50.2%, within two pixels of the proposed value and over 19 pixels above the raw fraction. The next drop begins just to the right. Image resolution precludes greater precision. The script samples the blue curve, while a reader must check the tick labels and risk table.
- **Interval.** The abstract gives 29.1% to 71.1%. Page 4 uses “months” for those same limits despite the percentage endpoint. Greenwood's standard error, the estimate times the square root of the sum of 1/[r(r−1)] over event risk sets r, is 0.106600. A plain 95% interval using 1.96 standard errors gives 29.2% to 71.0%. Rounding the estimate and error first to 0.501 and 0.107 gives 29.1% to 71.1%. That exploratory rounding choice illustrates sensitivity. An exact match at full precision or evidence of the authors' rounding procedure is lacking.

## What can be inferred for EMC?

Under the same assumptions and rounding to whole percentages, DDCS admits seven of 8,192 orders, all with 12 events. EMC admits 13 of 128 orders, all with five events and two censorings. There is **no verified EMC risk table** here. If 15 or 17 were still followed, 24 or two orders respectively could also yield 77%. The possible orders are not equally likely outcomes. A week 24 scan, a six-month landmark, a count of patients on treatment and a survival risk set can refer to different observations. Neither abstract supplies the needed joint accounting.

**A check that could rule out this explanation.** The EMC abstract gives median follow-up of 18 months (8–29). If progression or death status were known for every participant through six months, with 16 of 23 progression-free on the same definition, standard Kaplan–Meier would also give 69.6%. The follow-up summary does not guarantee that every tumor was assessed that long. The [protocol's follow-up rules](../../2026-12-16-emc-context/landmark/README.md) allow the last evaluable tumor assessment to occur earlier.

The [median interval challenge](../limits/README.md) tests another possible objection using synthetic examples. Keep the count, percentage and tumor response separate. Ask for the EMC number at risk, events, censorings, time origin, interval method and handling of the 23rd patient relative to the planned 22. A different method or population would change this analysis. No lung-specific outcome follows.

[Exploratory plan](plan.txt) · [Sources and hashes](sources.json). Run `python -B check.py` for arithmetic and `python -B check.py RAW_DIRECTORY` for PDF, abstract and pixel checks with Poppler and Pillow. AI extraction and visual interpretation await human verification.
