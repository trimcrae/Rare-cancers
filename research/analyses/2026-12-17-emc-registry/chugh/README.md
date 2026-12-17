---
id: DOC-EMC-REGISTRY-CHUGH-20261217
title: Checking six clinical histories and the RET comparison in Davis et al.
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile clinical and genomic reporting and test the comparison underlying a proposed marker.
scope: The 2017 Michigan EMC report, both supplementary objects and linked evidence.
audience: [external reviewers, maintainers]
---

# Two intervals need verification before clinical reuse

[Davis et al.](https://doi.org/10.18632/oncotarget.15568) profiled six men with metastatic extraskeletal myxoid chondrosarcoma (EMC). The [article PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC5400622.1/PMC5400622.1.pdf#page=2) gives a one-line summary for each participant. The [supplement cover](https://pmc-oa-opendata.s3.amazonaws.com/PMC5400622.1/oncotarget-08-21770-s001.pdf) alone misses the clinical details. Use [Supplementary File 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC5400622.1/oncotarget-08-21770-s002.docx), matching each Patient History to the corresponding Table 1 row. S1–S36 below number Word tables in document order.

| Original report | Check against its own history | Consequence |
|---|---|---|
| Table 1 row 2, 20+ years since diagnosis | History 2 opens with a mass noticed in May 2011, followed by diagnosis. Lung biopsy occurred in 2012. Even by February 2017 publication less than six years could have elapsed from that presentation. | Confirm whether there was earlier disease, masking of dates, another clock or a transcription issue. Withhold a replacement value. |
| Results, median follow-up 10 years | Printed durations sort to 2, 4, 7, 13, 20 and 23. Their median really is 10. If row 2 alone were between zero and under six years, the median would be 5.5 to under 6.5 years holding the other displayed durations fixed. | This tests sensitivity only. All six were reported alive with disease. The table supplies no median time to death. |
| Table 1 row 6, two months of pazopanib | The dated history puts starting for progression in October 2014 and stopping for progression in December 2015. Those labels are 14 months apart. No intervening holds are documented here. | Elapsed time and time taking a drug can differ. Neither account establishes duration of benefit. The next treatment spans two listed cycles with a later assessment. |

[Checks and interpretation](checks.csv) keep lung measurements, disease progression and therapy separate. For example the second history reports roughly 40% growth of several nodules before sampling. The fifth records growth of lung nodules at rapamycin discontinuation. Neither supplies serial target sums. The unpublished observations required to settle timelines are outside this audit.

## What the proposed marker shows

[Figure 3A](https://pmc-oa-opendata.s3.amazonaws.com/PMC5400622.1/PMC5400622.1.pdf#page=5) compares RET expression. A reading of the chart supports the reported p below 0.0002 **when liposarcoma is excluded and a common variance is assumed**. This is a comparison between groups of samples. No response comparison between people with high and low RET on sunitinib appears in this cohort.

- We inferred 68 bar positions across 17 labeled groups from their widths and spacing. We used the center of each position and the height above the bottom axis to the highest blue pixel, treating no visible bar as zero. A common linear scale within each panel cancels in a t test. The six EMC and 57 comparator positions after excluding the five liposarcoma slots give a two-sided pooled p near 0.000065. Panels B–G in order give about 0.896, 0.684, 0.928, 0.486, 0.631 and 0.448 under that same contrast.
- For RET the sample standard deviations are roughly 102 versus 52 pixels. Welch's unequal-variance test gives about 0.051. Shifting the two sets of heights by one pixel in opposite directions with a floor of zero gives about 0.048 or 0.054 for Welch. These trials illustrate sensitivity. Bar visibility, specimen independence, analysis units and any transformations remain unknown. We cannot establish an exact p or choose a test from these results.
- A [later report](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280406/) repeats the threshold in the Davis paragraph citing reference 8 without repeating the liposarcoma exception. Restoring that group in the same pooled calculation yields about 0.174. Keep the exception when describing the original comparison. The omission alone cannot establish how the later authors interpreted it.

## What recurred and what can be assigned to a sample

The abstract's broad statement about absence of other recurring abnormalities needs qualification. S13 and S21 both report gain of chromosome arm 1q. The [later genome report](https://pmc.ncbi.nlm.nih.gov/articles/PMC11285543/) reads four of six from Figure 2, plausible visually. These arm changes can coexist with the absence of clinically significant focal alterations. Check both vertical scales before digitizing. Ratio 1 is near the center on the right while the left log2 scale centers near 2. The base-two logarithm of 1 is zero.

In S11 the first three entries pair EWSR1 with chromosome 9 and NR4A3 with 22. The Introduction, other supporting tables and [EWSR1](https://www.ncbi.nlm.nih.gov/gene/2130) and [NR4A3](https://www.ncbi.nlm.nih.gov/gene/8013) records place them on 22 and 9 respectively. Reciprocal products do not explain those gene locations. S3 independently labels its expression column with a different code from its patient column. Verify the exports before attributing values. Neither discrepancy demonstrates exchanged specimens.

The 28 distinct changes in S10 are called 28 in S13 despite a textual maximum of 26. The [coverage ledger](coverage.csv) distinguishes figure labels, library material, count definitions, archival testing and residual questions. No new burden estimates follow. Among 268 parsed read or concordance percentages, five one-decimal values fell just outside nearest rounding with the displayed high-quality reference plus variant count denominator, all within 0.056 percentage points. Intermediate rounding is plausible. We do not classify these as errors.

## Overlap, public sources and review limits

- Retain the previous checks for [CTOS poster 198](https://www.ctos.org/Portals/0/PDF/2015%20CTOS%20Final%20Program.pdf#page=279), the archived sample spelling and the cited survival ranges. Possible overlap with the Michigan five precludes adding five to six. Program name searches did not identify a reliable patient crosswalk.
- The [R1507 trial](https://clinicaltrials.gov/study/NCT00642941), [phase 2 publication](https://pubmed.ncbi.nlm.nih.gov/24797726/) and [combination study](https://pubmed.ncbi.nlm.nih.gov/22525224/) are possible leads for histories 4 and 5 by agent and timing. The histories lack unique registration links. Do not assign trial responses. The supplementary citations for [PPARG](https://pubmed.ncbi.nlm.nih.gov/18855877/) and [chromosomal gains](https://pubmed.ncbi.nlm.nih.gov/12598313/) support biological context.
- PubMed links to SRA and GEO returned no dataset. [A later paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374579/) reports obtaining six profiles through editors and declining survival analysis on them. Its Data S1 sheet contains twelve sample columns. It cannot simply substitute for the six. [Passage checks](passages.csv) cover 28 OpenAlex leads with inaccessible passages marked. PubMed returned 19 linked citations. We found no linked correction in the [PubMed record](https://pubmed.ncbi.nlm.nih.gov/28423517/) or [Crossref metadata](https://api.crossref.org/works/10.18632/oncotarget.15568). Direct publisher retrieval failed. Missing links cannot rule out a correction or another dataset.
- AI review of the published materials only. Human verification pending. First compare the two intervals above with their original histories and check whether the same clocks are intended. Next seek a public treatment timeline and the exact Fig. 3 group definitions and comparison data before using either result quantitatively.

Run `python -B check.py` here with NumPy and SciPy for the arithmetic and [derived heights](heights.json). Add a local directory argument and PyMuPDF to verify [retrieval hashes](sources.json), parse source tables and repeat image measurement. Keyed source files remain outside the repository. Exact pixel recovery can depend on the PDF decoder.
