---
id: DOC-EMC-AIBA-INFERENCE
title: How the response denominator changes the Aiba comparisons
kind: memo
date: 2026-12-14
last_verified: 2026-12-14
status: live
audience: [external reviewers, maintainers]
scope: Seven comparisons in Aiba Table 1 and the response versus cavitation analysis.
purpose: Distinguish arithmetic reproducibility from clinical interpretation.
---

# Eight, nine or ten partial responders?

**The same 20 people appear to be split three ways.** In [Aiba et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8284672/#pone.0254866.t001), the Results compare cavities in lung tumors across groups of 10 and 10, then pneumothorax (PTX, a collapsed lung) across groups of 9 and 11. The [S1 best response column](https://pmc-oa-opendata.s3.amazonaws.com/PMC8284672.1/pone.0254866.s001.docx) gives 8 partial responses (PR), 8 stable and 4 progressive. The group sizes alone can move either comparison across the paper’s 0.05 threshold. The evidence here concerns mixed sarcomas. Row 8 lacks confirmation of the myxoid subtype. These data cannot establish drug benefit, an EMC-specific risk or a predictive rule.

## Hold event counts fixed and vary the split

Each pair below gives people with the outcome in PR versus stable or progressive disease. P values are uncorrected Pearson chi-square / two-sided Fisher exact. The article specifies chi-square in SPSS 24. Pearson reproduces both printed response comparisons. All comparisons have small expected counts, so we also computed Fisher by summing fixed-margin tables no more probable than the observed one. No multiplicity correction. These are sensitivity checks on the same people.

| Definition | Any recorded cavity | P values | Any PTX | P values |
|---|---|---|---|---|
| S1 best response | 5/8 vs 1/12 | .0096 / .0181 | 4/8 vs 1/12 | .0350 / .1089 |
| Nine PR in Results and Table 1 | 5/9 vs 1/11 (scenario) | .0241 / .0498 | 4/9 vs 1/11 | .0693 / .1273 |
| Ten PR implied by cavity sentence | 5/10 vs 1/10 | .0510 / .1409 | 4/10 vs 1/10 (scenario) | .1213 / .3034 |

Both printed P values match their respective fractions, so correcting a single displayed denominator would leave a P value unexplained. The sentence reporting .069 names cavitation again, although its numerators sum to five PTX cases. A different assessment time or classification might explain the split. All totals are 20, so dropping an incomplete record alone cannot. Eleven non-PR rows have neither event. Moving one or two of those into PR preserves both numerators. Moving row 8 alone changes both.

**Any cavity and a new cavity answer different questions.** Row 2 had a pre-existing cavity. Keeping all 20 people and removing just that positive flag gives 4/8 vs 1/12 for PR versus other responses (Fisher .109). Excluding the person entirely gives 4/7 vs 1/12 (.038). Neither resolves when new cavities were first visible.

## Check the other potential predictors

- **Previous lung treatment.** Table 1 gives 3/4 vs 2/16 (.0098 / .0320). Counting prior thoracoscopic surgery (VATS) or radiofrequency ablation (RFA) in S1 gives 3/6 vs 2/14 (.0910 / .1313). VATS alone gives 2/4. Adding row 2’s lobectomy to VATS gives 3/5. RFA alone gives 1/2. Adding drainage to the VATS or RFA group gives 3/7. S1 does not establish which procedures qualified as surgery for metastatic lesions. The [authors’ response to reviewer question 8](https://journals.plos.org/plosone/article/peerReview?id=10.1371/journal.pone.0254866) acknowledges small numbers and distinguishes the intervention site from the rupture site.
- **Cavity and PTX.** Table 1, S1 and the public reply to question 4 agree on 5/6 vs 0/14 (Fisher .00039). Reversing the conditioning gives cavities in 5/5 with PTX and **1/15 without** (row 5), despite the zero implied by the prose. For a possible warning sign, retain row 5 and count a cavity in PTX cases only when detected earlier. The reply to question 7 puts row 4 on the same day, leaving 4/5 PTX cases with prior detection. Requiring a new cavity leaves 3/5, or 2/5 if row 8’s uncertain exposure timing also fails the criterion. The last three CSV lines classify everyone else as lacking that documentation. Timing depends on observation and on the endpoint itself. These contrasts cannot estimate prospective risk.
- **Other rows.** Undifferentiated pleomorphic sarcoma (UPS) gives 3/9 in S1 and 2/8 in Table 1. Results also count nine UPS. Presence of subpleural disease and the higher listed dose match the printed counts. S1 labels dose without specifying initial timing. Sex is absent as a full S1 column. Its printed 3/14 vs 2/6 gives Pearson .573 and Fisher .613. No 20-person two-group table with five PTX cases gives Pearson .848 rounded to three places. The other six printed Table 1 P values reproduce at displayed precision.

## What would reconcile the counts?

Fix the same 20 people and five PTX flags. To match Table 1’s comparable counts from S1 takes at least four binary membership changes. Remove one PTX case from UPS, move one PTX-free nonresponder to PR and remove two PTX-free people from prior VATS or RFA (choose two of rows 5, 14, 17). There are 3 × 11 × 3 = 99 minimum-change assignments, 12 affecting only three people. This calculation identifies no preferred edits or definitive error in individual records. It cannot reconcile two simultaneous PR totals. Seek the definitions and cross-tabulations of best versus time-specific response, baseline versus incident cavities and qualifying prior procedures before reusing these associations.

[Plan](plan.txt) · [Comparisons](comparisons.csv) · [Source URLs, timestamps and SHA-256](sources.json). Group A is the named group and B its complement. Run `python -B check.py` offline, or append a directory containing the original XML and DOCX files saved as `PMC8284672`, `s1`, `s2` respectively. All source review and calculations are AI-assisted and await human verification.
