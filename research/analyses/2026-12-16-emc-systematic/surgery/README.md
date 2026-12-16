---
id: DOC-EMC-SYSTEMATIC-SURGERY-2013
title: What changes if surgical patients are removed from the 2013 chemotherapy series?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test the published survival, response, patient and treatment descriptions against the primary tables and submitted figures.
scope: Targeted calibration on one Italian Rare Cancer Network cohort with all 11 published rows.
audience: [external reviewers, maintainers]
---

# What to keep from this study

**Four of ten evaluable patients had a partial response. The six-month survival figure needs clarification.** [Stacchiotti et al. 2013](https://doi.org/10.1186/2045-3329-3-16) included 11 people with advanced EMC. The response categories add up. Three partial responders had lung disease and other sites involved. The paper gives no separate change for lung tumors. The sole missing response followed early toxicity. Keep it missing.

[The full check list](checks.csv) separates direct reporting conflicts from conclusions that depend on assumptions. These include a practical hazard for readers interpreting the scans. The text on [p. 4](https://link.springer.com/content/pdf/10.1186/2045-3329-3-16.pdf) identifies Figure 1 as doxorubicin alone. Its caption on p. 5 says epirubicin plus ifosfamide. The [original submitted figure](https://static-content.springer.com/esm/art%3A10.1186%2F2045-3329-3-16/MediaObjects/13569_2013_51_MOESM1_ESM.pdf) labels baseline and six cycles. This leaves the drug unresolved. Avoid using that scan as proof for either regimen.

The paper also calls all 11 metastatic in the abstract while Results list one locally advanced and ten metastatic. Ten had lung involvement at chemotherapy. Distinct staging dates or categories might account for this. Use “advanced” for the whole group. The postoperative intervals are reported as 24, 12 and 24 months. One equals the threshold the Discussion says everyone exceeded. Quote the reported months. Exact dates might resolve the difference.

## Why deleting the two operations would not solve the published curve

The Methods on p. 2 specify that people having complete surgery without progression contribute follow-up until surgery. An operation then removes them from further observation in the survival calculation. **It causes no drop in the curve by itself.** Table 2 flags three operations, two at month five and one at month seven. All three may have subsequent relapse recorded outside this analysis.

In the [original submitted Figure 2](https://static-content.springer.com/esm/art%3A10.1186%2F2045-3329-3-16/MediaObjects/13569_2013_51_MOESM2_ESM.pdf) the curve falls from about 73% to 52% at month five. Both month-five exits in Table 2 are surgical withdrawals. The risk counts agree exactly with the table **after** each listed interval. That checks the number leaving observation, without telling us which exits were events.

Using ordinary Kaplan–Meier estimation from a common start, printed months and events before tied withdrawals, the following are sensitivity tests. Each unstarred exit counts as progression or death here. The median is the first time the estimate reaches or drops below half.

| Hypothetical analysis | Starting group | Six-month progression-free survival | Median months |
|---|---:|---:|---:|
| Follow the three surgery flags | 11 | 63.6% | 8 |
| Exclude the one unevaluable for tumor response | 10 | 70.0% | 8 |
| Omit the two month-five surgery rows entirely | 9 | 55.6% | 7 |
| Omit all surgical rows entirely | 8 | 50.0% | 4 |
| Omit surgical and unevaluable rows | 7 | 57.1% | 7 |

Only the first scenario reproduces all the printed risk counts. Omitting all three operations can yield the printed 50% alone, while moving the median and leaving too few people even for the first risk count of ten. **None is a replacement estimate.** The four early unstarred exits precede the first surgery, so even treating some as additional withdrawals leaves at least 7/11 progression-free by Kaplan–Meier at six months. This is a conditional lower bound for a survival estimator, distinct from counting known outcomes at six months.

As a further challenge, allow every time to move by one whole month in either direction, keep five people after month six and ignore the other risk counts. Across all 177,147 shifts the minimum among qualifying patterns is 45/77 (58.4%). Even reversing the tie convention to remove withdrawals first gives a lower bound of 25/44 (56.8%). If five refers to the count just **before** month-six exits, the [prior stress test](../../2026-12-13-emc-response/benchmark/README.md) permits a lower value. This weakens the shifted-time argument. The inconsistency at the printed times remains. Distinct time origins, analysis sets or event flags could change the result. The paper does not supply the information to choose among these explanations.

## Scope and verification

- **Evaluated** the [public article](https://link.springer.com/article/10.1186/2045-3329-3-16), both linked original figure files, [PMC version 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) XML and publisher and PMC PDFs. The PDFs have identical extracted layout text. These are versions of one study, with central review and NR4A3 reported for each included case. No pooled cohorts. The five excluded cases lack individual details. One case is reported as bone primary without explicit row linkage.
- **Verified evaluation reused** for the [survival graph](../../2026-12-13-emc-response/benchmark/README.md), [regimen constraints](../../2026-12-15-emc-profiling/firstline/README.md) and [overall survival counterexample](../../2026-12-15-emc-bone/boneclin/README.md). Clinical follow-up can continue after surgical censoring. Two deaths can yield a 50% estimate when few remain under observation. The minimum reported survival of ten months needs a different interpretation if the five-month surgical withdrawals share that clock.
- **Version check on 16 December 2026** for reports through 15 December. No article correction found on the publisher page, in the Crossref DOI record or among Europe PMC exact title phrase hits (one original). The erratum mention on the page concerns reference 9. The direct PubMed and Europe PMC core routes were unavailable. No conclusion about unlinked notices. [Retrieval details and hashes](sources.json).
- **Limits and next action.** No individual dates, chart-level confirmation, drug assignments, dose histories, full toxicity counts, dated confirmations of response or source measurements were located in those public files. Further cross-study attribution and overlap review remain pending. On p. 4 check the cited numbers for MD Anderson 1995 and Ogura against the bibliography (12, 13 and 15) and those primary reports before relying on those comparisons. Reopen the survival finding with public analysis dates or interval counts separating events from withdrawals, origins and populations for both survival endpoints. Human verification is pending. This [targeted case](plan.txt) was known before the protocol and cannot estimate error frequency.

Run `python -B check.py` here for [row](data.csv) and sensitivity checks. Binary flags describe initial localization, lung involvement or lung alone at chemotherapy, and surgery stars. For archive checks save successful HTTP 200 sources under their manifest filenames outside Git and run `python -B check.py ../raw` with PyMuPDF and Poppler pdftotext. Updated web metadata may change hashes. The submitted 800 × 559 figure uses tick centers y = 20 and 417 for 100% and zero, and x = 117 and 757 for months two and ten. The script measures the blue stroke a quarter month after each integer month from two through nine. At six months its center is y = 211, giving 51.9%. This reading approximates a plotted line. It cannot identify any patient's actual event.
