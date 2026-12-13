---
id: DOC-EMC-DESCENDANTS-PLAN
title: Testing whether a broader search removes the difference
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: State the sensitivity analysis before computing the expanded selections.
scope: The msk_ch_2023 sample file and the frozen dictionary.
audience: [external reviewers, maintainers]
---

# Decision before expanding the matching rules

The earlier exact-filter results at commit 55811a9e21 are known. This is an internal plan for exploratory follow-up, without prospective registration. A broad term can include narrower diagnoses. An exact match can therefore exaggerate disagreement between detailed names and codes.

- Use the same 871 uniquely named dictionary terms and samples. Reproduce exact selections first. Then allow the term and all of its descendants on either side. Keep literal, case-sensitive matching as in the original. Include uniquely resolved names for the expanded rule. Count a sample once per parent term and filter.
- Report how many terms have at least 20 records by either rule, by both rules, by just one filter with the other empty, and how often membership differs. For the both-qualified groups report the median and maximum absolute gap in percentage points and the number reaching five points for the existing blood file-entry check. Compare the same 34 terms qualified by both exact filters, as well as the newly eligible terms. Report all exact leaf-term results as a check on specificity.
- Show EMC and Ewing sarcoma directly. If expanding the two searches reconciles the selections, narrow the claim to exact matching and show that the broader approach is a remedy. Lack of reconciliation would support a sensitivity analysis by field. Neither outcome would identify the correct diagnosis. All cutoffs remain illustrative.
