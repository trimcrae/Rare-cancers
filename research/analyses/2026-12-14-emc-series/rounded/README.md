---
id: DOC-EMC-MCGRORY-ROUNDING
title: McGrory localized EMC survival and the support for the ten-year estimate
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test how many people could still be under event-free follow-up given the published percentages.
scope: Conditional arithmetic for the localized subgroup of one historical EMC series.
audience: [external reviewers, maintainers]
---

# How much follow-up could support the ten-year figure?

**At most one person could still be under observation without relapse immediately after the last relapse through ten years** under the assumptions below. Later loss to follow-up could reduce this to zero by ten years. The reported 14% event-free survival (EFS) is particularly fragile. It cannot tell us what proportion of patients with lung metastases survive ten years.

## Source and scope

[McGrory et al., Clinical Orthopaedics and Related Research, 2001](https://journals.lww.com/clinorthop/fulltext/2001/01000/extraskeletal_myxoid_chondrosarcoma.25.aspx) · [archived text](https://web.archive.org/web/20231205072048/https://journals.lww.com/clinorthop/fulltext/2001/01000/extraskeletal_myxoid_chondrosarcoma.25.aspx). Methods report histology review and Kaplan–Meier analysis. Results and captions to Figures 2–3 specify 13 initially localized patients, excluding three presenting with lung metastases. Eight relapsed (two locally only, four with metastases only, two with both). Four of the 13 died. These endpoints describe the same people. No external series is combined.

Assume 13 enter together, ordinary unweighted Kaplan–Meier estimation, four deaths for survival and first relapse for EFS, with others censored at last contact. The text does not fully define the clocks or EFS rules. A prior recurrence at referral is described. Delayed entry, a different event definition or a different analysis set could change the result. The percentages alone do not identify the actual event times.

## A quick independent bound

Even without the five-year percentage or total relapse count, the fraction of the original 13 still followed event-free cannot exceed the Kaplan–Meier estimate. Both start at one. Each event multiplies both by the same factor, and censoring reduces only the observed fraction. Two people would require at least 2/13, or 15.38%. Even truncation to 14% requires an estimate below 15%. This argument applies just after the final event through year ten and any subsequent censoring through that landmark.

## Exact sensitivity check

| Endpoint at 5 and 10 years | Nearest, ties up / down / even | Truncate | Nearest with either direction at each tie |
| --- | --- | --- | --- |
| Survival 87%, 63% | 0 / 0 / 0 | 0 | 5 |
| EFS 43%, 14% | 25 / 25 / 25 | 28 | 25 |

Counts are compatible orders of events and censoring with landmark event counts, before other timing constraints. They carry no probability weights. For each endpoint enumerate every decreasing sequence of event risk sizes from 13 to 1 (715 or 1,287 sequences), including events beyond ten years. At risk size k multiply the current percentage by (k−1)/k. Tied events before censoring give the same product as adjacent steps. Compare all pairs of distinct steps at the two landmarks using exact fractions.

* Survival fits within half a percentage point only at 87.5% and 62.5%, with one death by five years and three by ten. The first three event risk sizes are 8, 7, 6 and the fourth can be 1–5. Opposite tie directions or tiny numerical differences at the boundaries could explain the print values. No correction is warranted on this evidence.
* EFS fits require five then seven or six then eight cumulative relapses. The last expanded event step through ten years always has risk size two, leaving one. If several events occurred together, the actual group just before that time could be larger.
* A synthetic common timeline in the script produces survival of 87.5% and 62.5% and EFS of 43.27% and 14.42%. It also fits the reported means of 6.5 years of follow-up among five continuously disease-free patients and 8.6 years to death among four. This tests feasibility for those summaries only.

Run `python3 check.py` with Python 3.10+. Optionally supply the saved archived HTML path to verify its hash in `sources.json`. The source inputs were read by AI, with no independent human adjudication. The public text yielded figure captions. Preview and archive image checks did not recover the plots. Check Figure 3 for the final event step, censor marks and numbers at risk if an accessible copy becomes available. Keep the bound conditional and outside any pooled treatment or metastatic survival estimate.
