---
id: DOC-EMC-MIE-CLINICAL-CROSSCHECK
title: Can Mie's surgical studies identify who had lung ablation?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test whether Mie University cohorts support a more specific lung outcome or diagnosis.
scope: Selected Japanese and English clinical reports, with aggregate checks only.
audience: [maintainers, external reviewers]
---

# Can Mie's surgical studies identify who had lung ablation?

**Keep the cohorts separate.** Three English reports confirm that this centre treated people with extraskeletal myxoid chondrosarcoma (EMC). None of the three supplies a key connecting a diagnosis to individual lung measurements or to another study's ablation group. A shared institution, similar counts and overlapping years leave the overlap unresolved. Avoid both summing the counts and treating the studies as independent replications.

## What follows within the Japanese series

The [2011 summary](https://doi.org/10.15106/J00764.2011288556) reports three patients alive after radiofrequency ablation (RFA) for lung metastases. [Printed page 513, Methods and Table 1](https://webview.isho.jp/cover/first?img=J00764.2011288556.png) describes 11 people treated in 1999–2008. The table separates the operations on the primary tumour, local recurrence, sites of spread and final status. It omits RFA assignment. Acridine orange is a surgical adjunct used locally at the primary site.

| Primary treatment | Total | Local recurrence | Any metastasis | Lung involved | Lung involved and alive |
|---|---:|---:|---:|---:|---:|
| Wide resection including additional wide resection | 6 | 1 | 3 | 2 | 2 |
| Marginal resection with acridine orange | 3 | 1 | 1 | 1 | 1 |
| Other marginal resection | 1 | 1 | 1 | 1 | 0 |
| Radiation alone | 1 | 0 | 0 | 0 | 0 |
| All | 11 | 3 | 5 | 4 | 3 |

* If the three RFA recipients belong to the four pulmonary entries, at most one of those four falls outside the RFA group. Of the three, one or two had wide resection, zero or one received acridine orange, and one or two had a recorded local recurrence. Two of the four pulmonary entries have a local recurrence. Its timing relative to RFA is unclear.
* **Only if the table and summary assess survival at the same point**, the three RFA recipients would exhaust the surviving lung group. In that scenario two had wide resection, one had acridine orange and one had a recorded local recurrence. One was coded free of detectable disease and two were alive with disease. This stronger inference depends on a summary listing 13 final outcomes for 11 people, including three with no evidence of disease versus one in the table. Keep it as a sensitivity check.

Neither scenario locates residual disease, demonstrates control of an ablated lesion or gives pretreatment growth. Survival after RFA cannot be interpreted as a response rate or an effect of treatment.

## Five-year survival can be checked without assuming the follow-up dates

This exploratory extension tests the [summary’s](https://doi.org/10.15106/J00764.2011288556) 82.1% under **ordinary unweighted Kaplan–Meier survival for at most 11 people**, each having at most one event. It strengthens the earlier calculation based on postoperative dates.

* With zero events the estimate is 100%.
* With one event the estimate is one minus the reciprocal of the number at risk. The two values bracketing 82.1% are 4/5 (80%) and 5/6 (83.33%).
* With two or more events the estimate cannot exceed (10/11) × (9/10) = 9/11 (81.82%). Earlier withdrawals can only reduce the risk sets. Two tied events have the same product as two consecutive events without an intervening withdrawal.

There is no attainable estimate that rounds to 82.1%. The result holds across choices of start date, censoring, event definition and exclusion of a subset, conditional on this estimator and person count. The check enumerates all 409 distinct values obtainable with up to 11 people starting together. For each possible risk set size from 11 down to one, either multiply by the single-event fraction or skip it. The adjacent attainable values are 81.82% and 83.33%. As controls, the reported 61% local control (at most three events among 11) and 41% disease-free survival (ten after one exclusion) both pass the same arithmetic feasibility test with unknown timings. Feasibility alone cannot validate either estimate.

The public summary does not specify the estimator. Weighting, an actuarial method or a different analysis population could require a different calculation. Check the full article's Methods and survival figure before attributing an error, suggesting a replacement or counting this as a confirmed discrepancy.

## English full reports as checks

* [Acridine orange surgery, Patients and Methods and Tables 1 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3563805/). The authors treated 236 people in 1999–2009. They excluded eight retroperitoneal cases, five requiring amputation and 53 with small superficial or low-grade tumours. Among 51 receiving acridine orange there were four EMC, including two with local recurrence. The wide-resection group contained six EMC among 119. Read down each column of Table 1 because the histology labels wrap across rows. The Japanese series shows one local recurrence among three receiving acridine orange. If operation and treatment group stayed fixed across reports, at most nine of the ten English EMC entries could overlap (three plus six). No positive lower bound follows from these counts alone. Even the wide groups of six have different maximum follow-up periods. The Japanese wide group reaches 126 months after surgery, whereas the entire English wide group reaches 121 months. Identical groups would require reconciling the clocks or cutoffs. The English survival analysis starts at study entry. The paper also includes recurrent tumours at definitive surgery.
* [Metastatic deaths, Patient and tumor characteristics and follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC3410588/). Of 255 newly diagnosed sarcoma referrals in 1999–2008, 63 died of metastasis, including two explicitly classified as EMC. The English report lists two additional chondrosarcomas under bone tumours. In the Japanese table, two of three disease deaths have a recorded metastasis, only one pulmonary. A history of metastasis at death cannot establish what caused death. Referrals and treated cases also need not coincide. The apparently equal counts cannot establish shared membership.
* [Foot sarcoma, Methods and Table 1 including legend](https://pmc.ncbi.nlm.nih.gov/articles/PMC3253054/). Fourteen consecutive foot sarcomas from 1973–2009 include one labelled ESMCS (extraskeletal myxoid chondrosarcoma) and a separate one labelled CSSP (chondrosarcoma of soft part). This documents different terms within the centre. It leaves the subtype of a broader label in another paper open. Even the foot presentations with explicit EMC have different reported surgical descriptions across the two languages. The English table lists a wide final margin and grade 1. The Japanese table lists marginal surgery with acridine orange. Avoid linking entries by site.

### Separate arithmetic issue in the foot study

The Results paragraph on the four sarcoma deaths and one other death gives a mean time from surgery to death of 13.8 months and a range of 11–38. With at most five deaths, one at 38 months and all others at least 11, the smallest possible mean is 16.4 months. Even allowing endpoints rounded to the nearest month gives a floor of 15.9. Table 1 follow-up values at death average 13.8 with a range of 6–38 months. Methods starts follow-up at initial consultation and one death precedes definitive wide surgery. The table therefore cannot supply a safe replacement for the surgery interval. This concerns all histologies and leaves the EMC findings unchanged. Keep outside an EMC-specific corrections count.

## Scope and next step

The [source log](sources.json) records two Europe PMC searches by author or centre, one for tumour terms (20 hits) and one for acridine orange in sarcoma (25 hits), with three narrower requests that timed out. This was a targeted check. In the retrieved abstracts, a [clavicular EMC](https://pubmed.ncbi.nlm.nih.gov/16786132/) provides pathology without a lung outcome. The [2005](https://pubmed.ncbi.nlm.nih.gov/15865070/), [2008](https://pubmed.ncbi.nlm.nih.gov/18348188/), [2010](https://pubmed.ncbi.nlm.nih.gov/20740586/) and [2018](https://pubmed.ncbi.nlm.nih.gov/29885811/) surgical reports supply no explicit EMC link to lung RFA. Their full texts remain unchecked here. The Japanese assessment uses the publisher's summary and first page only. This is an AI extraction and arithmetic check pending independent human review.

Run `python check.py` in this directory to check the transcribed counts and bounds. To verify cached source bytes too, append directories containing files named by source ID, including both Japanese files. Live HTML and search metadata can change. The next useful evidence would be pages 514–516 or an explicit published breakdown of RFA recipients by diagnosis, disease status and assessment date. Check those before transferring any conditional count into a paper.
