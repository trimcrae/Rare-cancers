---
id: DOC-EMC-CORRELATE-20261216
title: Could the EMC cases alone account for the six-month score differences in IMMUNOSARC?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test how much the observed six-month separation could depend on the inclusion of EMC.
scope: Initial mixed soft tissue cohort and the three dynamic score comparisons in Figure 4.
audience: [external reviewers, maintainers]
---

# Could EMC alone explain why the higher score groups did better?

**No, if we keep the published scores and cutoffs fixed.** At most three people with extraskeletal myxoid chondrosarcoma (EMC) contributed to each comparison, assuming the analyses required the described paired measurements. Even removing any three of the 23 people in each graph leaves more of the higher score group under observation without progression at six months. We cannot tell what would happen if the researchers rebuilt the scores without EMC.

## The check that needs no matching of individual patients

[Moura et al., Figure 4A–C and Table 1, PDF pp. 42 and 45](https://iris.unito.it/bitstream/2318/2019431/1/ccr-24-1782.pdf#page=42) compare changes from baseline to week 13. The table counts three EMC cases among 34 with paired tumor samples and three among 35 with paired plasma samples. The plotted comparisons each start with 23 people across diagnoses. No marks for loss of follow-up appear before month six. Use the numbers still at risk divided by initial numbers to check the six-month separation.

| Dynamic score | Higher | Lower | Difference in percentage points | Smallest after any three omissions |
|---|---:|---:|---:|---:|
| Tumor genes, A | 8/10 | 4/13 | 49.2 | 40.0 |
| Plasma proteins, B | 7/10 | 5/13 | 31.5 | 18.7 |
| Combined, C | 6/7 | 6/16 | 48.2 | 37.5 |

For example, removing three people still under observation from the higher combined score group gives 3/4 versus 6/16. We tried all 23 single omissions, 253 pairs and 1,771 triples per panel. A second calculation removes only early exits from the lower group and late exits from the higher group at each possible allocation of omissions. Both methods agree on the minima. The groups were defined using outcomes in these same data. Week 13 samples also select for people still on study. The differences are descriptive and cannot establish treatment benefit or performance in new patients.

## Conditional clue about who scored high

The [original phase II plot](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf#page=6) places all four EMC cases beyond 11 months of follow-up without earlier progression or death. In the later gene score panel A, follow-up for the entire lower group ends by about 9.7 months. **If the original EMC observations still extend past ten months on the later clock, any scored EMC case would be in the higher gene group.** If panel A includes everyone with both paired measurements, the [overlap bounds](../../2026-12-14-emc-pediatric/immune/README.md) give two to three such people among the ten. Extra exclusions could leave none. The first paper measures from enrollment. The later one measures from treatment start. Central and local assessments differed in the trial. We have no direct check on delays, data cuts or assessment choice for these cases. No lung response, prior therapy, biomarker value or individual assignment follows.

### How much might the statistical results shift?

Read the steps and censoring marks independently in all three panels. The 23 exits align at approximately the same positions, including one apparent double step. That supports shared follow-up but does not prove common membership. Eight exits lie past ten months. As a sensitivity check, omit any three of those eight. These are hypothetical deletions with no attempt to match exact event dates. The ordinary two-sided unadjusted log-rank P changes from .0029 to .029 in A, from .0045 to .006–.089 in B, and from .0014 to .004–.047 in C. The direction at six months is more robust than the precise P values. The P values ignore score selection. Nothing here reconciles the [abstract versus figure discrepancy](../../2026-12-14-emc-pediatric/immune/README.md).

## Evidence, limits and decision

The [prior histology check](../../2026-12-16-emc-sequence/markers/README.md), [four bars](../../2026-12-14-emc-lung-growth/mixed/README.md) and [supplement review](../../2026-12-14-emc-pediatric/immune/README.md) were reused. Only the initial study is relevant here. New searches on 16 December 2026 for [ESMO 1536P](https://doi.org/10.1016/j.annonc.2021.08.866) used the title, DOI and IMMUNOSARC. OpenAlex and Semantic Scholar supplied no abstract. OpenAIRE returned the publisher route and DOI. [ESMO](https://www.esmo.org/meeting-calendar/esmo-congress-2021/abstracts) supplied conference information. Seville returned the known trial and a diagnostic review. Other institutional and meeting routes did not yield the abstract, including access failures in the [receipts](sources.json). These gaps leave the earlier analysis population unknown. The final typeset paper and score membership remain unverified. A future direct table by histology, score and outcome would replace conditional estimates. Seek results with each diagnosis removed and the entire scoring procedure refitted. Shelve a standalone EMC predictor claim.

[Plan](plan.txt) · Run `python -B check.py` for group counts, exhaustive omissions and log-rank tests. Add the source directory to verify hashes, passages, chart positions and SciPy results. For the 3732 × 4962 image, subtract 335 from horizontal coordinates. Months 0 and 6 are at 78 and 465. Shifting the last lower and first later higher exits by four pixels keeps them on opposite sides of ten months. The code checks colored steps against reconstructed heights, including marks for censoring. Splitting the double step in both orders preserves the six-month check and raises the largest nominal P in B after three late omissions to .094. Exit readings are approximate. AI review only.
