---
id: DOC-EMC-CHECKPOINT-CRANIALAUDIT-20261217
title: What changes when we use the reported patient counts?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Test the scale of published comparisons, preserve controls and map shared cases.
scope: Intracranial imaging, a teenage presentation, a spinal case and a skull base comparison.
audience: [external reviewers, maintainers]
---

# What changes when we use the reported patient counts?

## Correction to this assessment on 17 December 2026

The [follow-up extraction](../../2026-12-17-emc-comparisons/images/README.md) supersedes checks cranialaudit-13 and cranialaudit-15 in the frozen tables. The location statistic 55.550 can be reproduced on rounded percentages. The actual analysis method remains uncertain. We also misread reference 77. Withdraw our earlier male and behavior-change attribution. The remaining site question is distinct. This is a correction to our review.

## Two diagnoses, different denominators

In [Shi et al.](https://pubmed.ncbi.nlm.nih.gov/40668466/) **IEMC means mesenchymal**. The second column, IEMYC, is myxoid. The authors describe 82 and 20 prior cases respectively, plus three new cases. Do not use the literature totals as denominators for every feature. The full main article remains open, but its [clinical table](https://link.springer.com/article/10.1007/s10072-025-08362-w/tables/1), three figures and the complete [supplementary table](https://static-content.springer.com/esm/art%3A10.1007%2Fs10072-025-08362-w/MediaObjects/10072_2025_8362_MOESM1_ESM.docx) allow a direct test.

In S1, **all 15** Pearson statistics and their reported P values reproduce to displayed precision by treating individually rounded printed percentages as cell frequencies. None of the 15 statistics reproduce from the counts and only one from unrounded printed percentages. An additional AI reader found the same pattern working from the table. The fit identifies a reproducible alternative input scale. It cannot reveal the actual analysis file or the authors’ reasoning. The shared pattern represents one candidate mechanism.

| Example | Printed result | What the counts support |
|---|---|---|
| Homogeneous CT enhancement | 2/8 vs 3/4, χ² 50 | Treating these as 25/100 and 75/100 gives 50. With 12 observations Pearson gives 2.743, two-sided exact P = .222. |
| CT calcification | χ² 105.344 | Only 14 observations, including just one myxoid case. For two rows Pearson χ² cannot exceed the total number of observations. |
| CT density | 3/6 iso-density shown as 33.33% | 50%. The rounded-percentage reconstruction matches only when retaining the printed discrepancy. |
| Visual impairment in Table 1 | 14/46 shown as 3.04% vs 4/19 at 21.05% | 30.43% vs 21.05% if counts hold. Fourteen citations accompany the first count. The printed ordering reverses and exact P = .5505. |

[All 27 comparisons](tests.csv) include a countercheck using whole percentages derived afresh from counts. For yes-only rows we supply the complement from the row denominator. The scale problem can give small studies the apparent precision of much larger ones. In the main table seven starred symptoms match rounded percentages, but gender and recurrence reproduce with counts. The remaining symptom is consistent with a continuity correction. The metastasis statistic fits that correction while its P value fits Fisher. The location statistic is unexplained. Check the original method legend before assigning either hash-marked row a method.

**Sensitivity to the method.** Ten of 15 imaging tests print P below .001. Count Pearson gives two below .001 and five below .05. Fourteen tables have an expected cell below five. A two-sided fixed-margin exact test gives one below .001 and four below .05. It sums probabilities of allocations no more likely than the observed one, including ties, with the same feature and disease totals. Every binary result is checked against SciPy Fisher. T2 signal and the fluid cleft meet .05/15 even in the exact calculation. Lobation and the ring or separation feature meet .05 alone. These are exploratory checks, conditional on the counts. Differential missingness, selective publication, possible duplicate patients, correlated features and historical diagnoses prevent a validated diagnostic or prognostic interpretation. No treatment comparison follows.

## Reused cases and diagnostic boundaries

[Overlap](overlap.csv) aligns Shi's 20 prior myxoid references with 18 in S1 and all 16 earlier rows in [Wang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12750061/). Match by author and bibliographic identity, keeping local ref numbers. Scott's [one ventricular case](https://pubmed.ncbi.nlm.nih.gov/1249620/) appears on both sides of the location comparison. Check the missing or displaced citation. [González-Lois](https://pubmed.ncbi.nlm.nih.gov/12181708/) supports seizures and recurrence but differs from Shi's temporal location. Sex agrees. Link the earlier [attribution problem](../../2026-12-16-emc-diagnosis/evidence.csv) without inferring a transmission path. Hong, ref 39 in Wang, is an additional report absent from both lists. Recover eligibility before counting patients.

Wang's dose descriptions concern two target volumes. Its discussion generalizes beyond a short follow-up without genetic confirmation. The [Velz comparator](https://pubmed.ncbi.nlm.nih.gov/29924341/) raises the possibility of distinct tumors. [A spinal case](https://pmc.ncbi.nlm.nih.gov/articles/PMC4274445/) points to ref 8 for a test figure best supported by ref 14. See [prior checks](../../2026-12-16-emc-safety/evidence.csv). The [sphenoid report](https://pmc.ncbi.nlm.nih.gov/articles/PMC3505352/) accurately summarizes two EMC assay comparisons but describes a bone patient. Retain only its secondary evidence here.

[Checks](checks.csv) and [coverage](coverage.csv) are AI readings of public evidence. Public Crossref updates and PubMed forward queries are bounded snapshots. See [receipts](sources.json) for successful and failed routes, including the Europe PMC family search. Reproduce with python -B check.py and optionally the external raw directory. Dependencies include scipy, lxml and python-docx. Next obtain the full Shi methods and case narratives, verify the 27 entries by independent human transcription and reconcile the ambiguous locations and diagnoses before estimating effects.
