---
id: DOC-EMC-INTERVALS-SERIES-20261217
title: Can the reported six-month progression estimates coexist?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Audit the TrObs report, linked registries, subtype transfer and clinical interpretation.
scope: Mixed sarcoma reports, published supplements and trial records. No individual data or independent human confirmation.
audience: [external reviewers, maintainers]
---

# Can the reported six-month progression estimates coexist?

The [TrObs paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7958606/) reports that 46% of 473 evaluable patients were alive without progression at six months. Its breakdown by best response is incompatible with that number under a common Kaplan–Meier analysis. This concerns a mixed population. **The paper cannot tell us how likely someone with EMC is to remain progression-free at six months.**

## The discrepancy survives a generous test

Compare [Figure 2, panels A and B](https://pmc.ncbi.nlm.nih.gov/articles/PMC7958606/figure/cancers-13-01053-f002/) with [Figure 3B](https://pmc.ncbi.nlm.nih.gov/articles/PMC7958606/figure/cancers-13-01053-f003/) on the following page. The article PDF is pages 8–9 for these panels. The six-month point for progressive disease looks close to one fifth on the curve. Its table says half. The table's three confidence intervals match the **twelve-month overall survival** intervals exactly. The latter use a different population, time and endpoint. This is a clue to check the production files. The mechanism remains unconfirmed.

| Best response | Starting number | Printed six-month progression-free survival | Maximum failures by six months | At risk at six months | Twelve-month overall survival |
|---|---:|---:|---:|---:|---:|
| Complete or partial response | 68 | 92% (82–97) | 5 | 57 | 91% (81–96) |
| Stable | 162 | 84% (77–89) | 26 | 109 | 84% (77–89) |
| Progressive | 230 | 50% (43–57) | 116 | 39 | 50% (43–57) |
| Outside the three groups | 13 | Unknown | 13 | 3 by subtraction | Unknown |

1. Assume ordinary unweighted Kaplan–Meier curves from the first dose, the same data cutoff and endpoint, all participants present at baseline, mutually exclusive fixed groups nested in panel A and nearest whole percent rounding. Failure is progression or death. For a given number of events, survival is highest if all censoring comes **after** the events. Five events among 68 could leave 92.65% before accounting for censoring. Six events leave at most 91.18%, below 91.5%. Thus the first row permits at most five. The other rows give 26 and 116. Even letting all 13 remaining participants fail gives **at most 160 failures**.
2. Now favor the lowest possible survival in panel A. It reports 366 events and 107 censored over the entire follow-up. Moving every one of those 107 withdrawals before every event leaves a risk set of 366. Even at 160 failures the estimate is at least **206/366 = 56.28%**. To get below 46.5% requires at least 196 failures even in that extreme order. The gap is at least 36 events under these assumptions. This bound does not use the timing convention for printed risk counts. Allowing an extra percentage point of tolerance on every label still gives a contradiction.
3. As a separate check, subtract the risk counts and maximum failures from baseline in panel B. This requires at least 6 + 27 + 75 = 108 censors by six months. Panel A has 107 across all follow-up. This secondary check assumes aligned risk rows. Ties counted in a risk set just before events do not explain the main bound.

These are limits, not reconstructed records. Unstated population changes, new time origins or a different estimator could invalidate the calculation. Neither the apparent plot heights nor the bound supplies a corrected percentage. Withhold the subgroup landmarks and verify against analysis output. Response is observed after starting therapy. Survival comparisons conditioned on that later observation do not identify a causal benefit.

## What the supplement adds for EMC

The [original supplement, Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7958606.1/cancers-13-01053-s001.pdf) gives one explicitly labeled EMC with stable disease. The [later analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC9780071/) gives two stable and one progressive among three. They belong to the same [registered study](https://clinicaltrials.gov/study/NCT02793050). Never add these observations.

Across the 11 comparable labels outside solitary fibrous tumor, the deficit in the earlier table is exactly one stable and two progressive outcomes. The extra observations affect EMC and peripheral nerve sheath tumors. Matching broader and narrower variants for dermatofibrosarcoma, myoepithelial tumors, hemangioendothelioma and epithelioid leiomyosarcoma is provisional. Folding in the other myxoid and mesenchymal chondrosarcoma rows and a para-articular schwannoma would reproduce the totals. **That exercise does not justify relabeling anyone.** Each could be a distinct disease. Seek linked pathology and eligibility records. See [posthoc-05](../../2026-12-16-emc-survival/posthoc/README.md) and [the subgroup follow-up](../../2026-12-17-emc-reconciliation/meds/README.md). The registry labels histology-related response an other outcome, separate from the five secondary outcomes. The former is specified at six months. No posted trial results supply the missing comparison.

## A plausible explanation for another small p value

Table 5 supports 56 responses among 348 with leiomyosarcoma or liposarcoma and 14 among 164 with other diagnoses. Restricting to 337 and 155 assessed reproduces the text's 16.6% versus 9.0%. A binary Fisher test gives p = 0.02629 as previously observed. A broader question has a very different answer. The reconstructed response, stable and progressive counts are 56, 130, 151 versus 14, 39, 102. Pearson's test of the three-category distribution gives p = 0.0000764, consistent with the printed threshold below 0.0001. So does comparing disease control. The investigators' test is unspecified. This limits any accusation of a calculation error. Verify which comparison the p value describes.

## A separate targeted-therapy trial

The [178-person registration](https://clinicaltrials.gov/study/NCT01548144) spans four regimens. In the [82-person combination paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8114359/), references 37 and 43 trace two partial responses to a [uterine inflammatory myofibroblastic tumor](https://pmc.ncbi.nlm.nih.gov/articles/PMC4467062/) and a [bowel neuroectodermal tumor](https://pmc.ncbi.nlm.nih.gov/articles/PMC5130597/). The [GENIE discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC11874058/) cites these examples too. The explicit references support linkage despite the dose discrepancy. Do not transfer these responses to EMC. See [markers](../markers/README.md) for the GENIE subgroup and [checks](checks.csv) for grade, dose, time and endpoint details. Other trial histologies remain open.

[Plan](plan.txt), [coverage](coverage.csv) and [receipts](sources.json). Run `python -B check.py` here. Add the external receipt directory for byte hashes, article anchors and API checks. Figures and supplement rows are visual transcriptions. A separate AI challenge checked the core calculations. Obtain independent human comparison of the original figure images, registry versions, subgroup membership and statistical output before publication.
