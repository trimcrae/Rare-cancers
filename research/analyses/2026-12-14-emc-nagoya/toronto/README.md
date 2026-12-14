---
id: DOC-EMC-TORONTO-MRI-TABLES
title: Five later lung detections in the Toronto MRI cohort
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Separate earlier nodal and lung findings from later lung detection in a pretreatment imaging cohort.
scope: Ashburner et al. 2026, public tables, figures, captions and exploratory statistical checks.
audience: [external reviewers, maintainers]
---

# What did the Toronto scans tell us about later lung spread?

**Five patients had lung metastases recorded after surgery. Two already had spread to lymph nodes before surgery.** The primary tumor's contrast pattern on MRI has a reported association with metastatic disease in general. We still cannot tell whether it identified the patients who later developed lung metastases.

The public tables of [Ashburner et al.](https://link.springer.com/article/10.1007/s00256-025-05050-w) resolve two uncertainties from the [earlier abstract analysis](../../2026-12-14-emc-interferon/companions/README.md). Eight distinct people had lung involvement. The contrast comparison included 34 people by its descriptive counts. Retire the earlier range of five to eight and the hypothetical 38-person reconstruction for this study. We read the public abstract, three tables, eight figure captions and the first two figures. The complete methods remain unverified.

## Timing and overlap

[Figure 1](https://link.springer.com/article/10.1007/s00256-025-05050-w/figures/1) shows a 2000–2024 institutional search with 61 candidates, ten pathology exclusions and seven exclusions involving unavailable preoperative imaging. [Table 1](https://link.springer.com/article/10.1007/s00256-025-05050-w/tables/1) confirms 44 patients. [Table 2](https://link.springer.com/article/10.1007/s00256-025-05050-w/tables/2) lists ten patients with spread. Reading its four site and timing columns together gives these disjoint histories.

| Before surgery | Lung spread after surgery | People | Months after surgery when lung spread was recorded |
|---|---|---:|---|
| Nodes | None marked | 2 | — |
| Nodes | Yes | 2 | 14, 23 |
| Lung | None newly marked | 3 | — |
| Neither site marked | Yes | 3 | 14, 61, 128 |

Both later soft tissue findings occur in people with postoperative lung disease. Neck involvement appears at month 117 after lung involvement at month 23. Cardiac and lung involvement are both marked at month 128. The two month-14 entries belong to different rows.

[Figure 2](https://link.springer.com/article/10.1007/s00256-025-05050-w/figures/2) shows overall survival in **42 resected patients**. The tables do not identify the two outside that group or the duration of lung surveillance for each person. A blank cell means no entry. We cannot assume a negative scan, calculate an incidence rate from the five detections, infer when disease began, or estimate the benefit of surveillance. These are observations of spread, without measurements of drug response or pretreatment lung growth.

## What the MRI comparison measures

[Table 3](https://link.springer.com/article/10.1007/s00256-025-05050-w/tables/3) groups 6 solid versus 28 mixed or sparse tumors by how much of the primary tumor takes up contrast. Ten of the 44 are outside those counts. P = 0.035 is labeled for the presence or absence of metastases. No cross-tabulation links these groups to Table 2. The 35 with genetic results include 25 EWSR1::NR4A3, five TAF15::NR4A3, one FUS::NR4A3 and four with EWSR1 FISH results only in this table.

- [Figure 6](https://link.springer.com/article/10.1007/s00256-025-05050-w/figures/6) describes sparse enhancement with biopsy-proven nodal disease found at staging. [Figure 8](https://link.springer.com/article/10.1007/s00256-025-05050-w/figures/8) describes a different primary with mixed enhancement and nodal metastasis at presentation. The captions show that nodal spread occurred outside the solid group. Neither assigns a later lung outcome.
- [Figure 4](https://link.springer.com/article/10.1007/s00256-025-05050-w/figures/4) illustrates a solid tumor encasing vessels. Local vessel involvement cannot identify a metastatic case. We did not attempt to identify patients across publications.

## Can the rounded P value recover the missing counts?

These are exploratory checks after viewing the tables. Assume the ten listed people comprise all positives for the comparison, with between one and ten of them represented among the 34. Round to three decimals. No test choice or hidden count is established by a match.

1. Across all 55 possible binary tables, none reproduces 0.035 with two-sided Fisher exact testing (summing probabilities no larger than observed) or Pearson chi-square with or without Yates correction. An asymptotic likelihood ratio test **can** give 0.034706 for 4/6 versus 6/28. That example assumes all ten positives had contrast results. Sparse cells limit this approximation. See the [lung outcome analysis](../bounds/README.md).
2. If all three abstract percentages use 34 and ordinary rounding, the solid, mixed and sparse groups contain 6, 18 and 10. A three-group conditional exact test gives a single match, 3, 6 and 0 positives respectively (P = 0.034755). Zero sparse positives would conflict with Figure 6 if that example contributed to this endpoint. The table itself combines mixed and sparse.
3. An asymptotic likelihood ratio test also allows P = 0.084 for the five genetic categories if all ten positives fell in the first group. This is a hypothetical solution only. The same test fails to reproduce the seven other categorical MRI P values with complete margins of 44, ten positives, and the displayed T1, T2, edema, vessel/nerve, bone, fascia and compartment categories. For vessel/nerve and bone comparisons we assumed mutually exclusive subcategories and a remainder with no involvement.
4. An alternative explanation worth checking is a smaller analysis set. Holding all ten positives fixed and allowing zero to two exclusions from 44, binary Fisher tests for intermediate T2 signal, edema and superficial location can each reproduce the respective 0.558, 0.413 and 0.656 only at 43. The same pattern holds if T1 is coded as non-isointense and bone as invasion versus all else. Those binary groupings are assumptions. This check neither establishes an exclusion nor explains the contrast result.

**Next step** — verify the methods, test-specific denominators and endpoint rules in a lawful full copy. Look for contrast groups by preoperative lung status, preoperative nodal status, resection and subsequent lung detection with follow-up. A pooled association alone cannot justify changing surveillance. No publication error is established.

## Retrieval and verification

The [plan](plan.txt) targeted related records. Direct publisher table pages supplied the decisive evidence. PubMed returned two author-topic hits and 21 meeting-related records in Skeletal Radiology. Only the index study mentioned chondrosarcoma in these titles. Two Crossref samples of 100 records each yielded only the index DOI when filtering author metadata for Ashburner and titles for chondrosarcoma. Semantic Scholar linked a [two-case paper](https://link.springer.com/article/10.1007/s12672-026-05818-z), which did not supply the Toronto cross-tabulation. Meeting archive navigation and repository probes did not establish an earlier linked report. This was a metadata screen with targeted inspection, without comprehensive coverage of meeting abstracts. OpenAlex throttling, an archive timeout, inaccessible routes and empty publisher shells limit negative conclusions.

[Receipts](sources.json) give URLs, dates, hashes and failures, including exploratory routes. Run `python -B check.py` offline. Add a directory containing responses named by receipt key to verify hashes and extract published cells and captions with lxml. The figures were read visually by AI. The source reading and calculations await independent human review.
