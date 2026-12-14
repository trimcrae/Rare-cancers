---
id: DOC-EMC-MRI-LUNG-BOUNDS
title: Does solid enhancement on MRI imply a greater chance of later lung spread?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test whether a fixed association with any metastatic disease determines even the direction for later pulmonary disease.
scope: Aggregate counterexamples using the Toronto tables and two nodal captions. No individual predictions.
audience: [external reviewers, maintainers]
---

# The same MRI result can go with opposite lung histories

Only three postoperative lung cases have neither a lung nor a nodal mark before surgery in the public table. Which MRI group contained them is unknown. This analysis replaces the [earlier abstract-only illustration](../../2026-12-14-emc-interferon/companions/README.md).

[Ashburner et al., Table 2](https://link.springer.com/article/10.1007/s00256-025-05050-w/tables/2) lists ten patients with metastases. Separate them into four groups by the timing of disease in nodes and lungs. The later neck and cardiac findings occur within those groups. [Table 3](https://link.springer.com/article/10.1007/s00256-025-05050-w/tables/3) reports enhancement for 34 of 44 primary tumors, six solid and 28 mixed or sparse. Its outcome is the presence or absence of **any** metastases. The cross-tabulation is missing. See [source verification and alternative tests](../toronto/README.md).

## Two invented examples

Assume for illustration that all ten with recorded metastasis have classified scans. Put four of them among six solid scans and six among 28 other classified scans. Keep the nodal pattern fixed, then exchange which group accounts for three early lung cases and three later lung cases. Both examples leave three people with nodal spread in the mixed or sparse group, enough for the separate examples in [Figure 6](https://link.springer.com/article/10.1007/s00256-025-05050-w/figures/6) and [Figure 8](https://link.springer.com/article/10.1007/s00256-025-05050-w/figures/8).

| Pattern | People | A · solid | A · other | B · solid | B · other |
|---|---:|---:|---:|---:|---:|
| Nodes before surgery without listed lung spread | 2 | 1 | 1 | 1 | 1 |
| Nodes before surgery then lung | 2 | 0 | 2 | 0 | 2 |
| Lung before surgery | 3 | 3 | 0 | 0 | 3 |
| Lung after surgery with neither preoperative mark | 3 | 0 | 3 | 3 | 0 |
| No listed spread among classified scans, assumed | 24 | 2 | 22 | 2 | 22 |

In both examples **three solid and five other** patients have lung spread at some point. Even recovering that table would leave the question open.

| Question among classified scans | A · solid vs other | B · solid vs other |
|---|---|---|
| Any spread at any time | 4/6 vs 6/28 | 4/6 vs 6/28 |
| Postoperative lung among people without a preoperative lung mark | 0/3 vs 5/28 | 3/6 vs 2/25 |
| Postoperative lung among people with neither preoperative mark | **0/2 vs 3/25** | **3/5 vs 0/22** |

Denominators simply subtract people with the relevant preoperative marks. They do not specify who underwent resection, had adequate surveillance or remained at risk. Only 42 of the 44 underwent resection per [Figure 2](https://link.springer.com/article/10.1007/s00256-025-05050-w/figures/2). Either example can put the two unresected people outside the classified group. These are logical examples, never estimates of recurrence risk.

## How demanding is that example?

- We explored multiple tests after seeing the published P. Among 6 versus 28 with at most ten metastatic cases, the only higher-solid split giving a likelihood-ratio P rounding to 0.035 is 4 versus 6. The asymptotic test gives 0.034706 and two-sided Fisher gives 0.047749. Sparse cells make the approximation fragile. We did not recover the authors' test, analysis set or actual counts. A match selected after exploring methods cannot validate a result.
- For that hypothetical split, 20 different aggregate allocations satisfy the site counts and leave at least two preoperative nodal patients with non-solid scans. The solid minus other difference for later lung with neither preoperative mark ranges from −12 to +60 percentage points. The examples attain both extremes. The reversal follows from exchanging timing and holds for **any** test using only the fixed any-spread table.
- Relax the assumptions about the ten unclassified scans and ignore the P value. We exhaust all allocations of the four rows across solid, other and unclassified, requiring the two non-solid nodal examples, higher any-spread fraction for solid and both denominators positive. Of 28 possible pairs of any-spread counts, 20 allow strictly opposite directions for the group with neither preoperative mark and 25 for the group without a preoperative lung mark. These counts of possibilities carry no probabilities. They allow some splits that would fail the reported significance test.

Run `python -B check.py` to regenerate and verify the [hypothetical ranges](hypothetical.csv) against the coded margins. Differences are exact fractions before display. The [Toronto packet](../toronto/README.md) checks source extraction. This exploratory analysis is AI-checked only.

**What would resolve this?** Obtain the counts with and without enhancement data by preoperative stage and surgery, the scan patterns for the three later lung cases without either preoperative mark, and observation time including deaths and last negative chest imaging. Even a complete cross-tabulation with three events would be a poor basis for individual prediction. Leave the feature out of lung-specific prediction and treatment decisions.
