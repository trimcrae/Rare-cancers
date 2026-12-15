---
id: DOC-EMC-NAKATA-MATCHED-PFS
title: What can the Japanese profiling study tell us about follow-up on pazopanib?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check a survival plot against the underlying treatment table and bound follow-up in three EMC cases.
scope: The Okayama profiling cohort and a related nationwide Japanese analysis, including their supplements.
audience: [external reviewers, maintainers]
---

# How long were the three EMC cases followed?

**At least two of the three appear to have remained under observation without a recorded event at one year, including at least one whose best response was stable disease.** This is a conditional deduction from a mixed sarcoma figure and its treatment table. The study defines time from genomic testing. It cannot establish one year of benefit on pazopanib, an effect on lung tumors or the amount of time spent in stable disease.

## The article gives two one-year estimates

In [Nakata et al., Cancer Medicine](https://pmc.ncbi.nlm.nih.gov/articles/PMC12320126/), the Results count 12 of 136 people receiving treatment classified as genotype matched. Eleven had an efficacy assessment. [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12320126/#cam471098-tbl-0002) includes all three patients with extraskeletal myxoid chondrosarcoma (EMC) on pazopanib, one partial response and two stable by best overall response. The paper reports 43.3 months to progression and two times not reached for EMC. The arrangement of the cells cannot securely pair the 43.3 with a response category.

**The treatment counts also need verification.** The abstract gives 9.6% treated and the Discussion gives 13 (9.6%). The Results give 12 (8.8%). Table 2 sums to 12, with one missing assessment. All five breakdowns of treated patients in [Table S14](https://pmc-oa-opendata.s3.amazonaws.com/PMC12320126.1/CAM4-14-e71098-s012.docx) independently sum to 12. The apparent 11-person denominator for Figure S1 is inferred from the curve. Its first step to about 0.909 fits one event among 11.

The following estimates concern **all assessed diagnoses together**.

| Source | One-year progression-free survival | 95% interval |
|---|---:|---:|
| [Journal PDF, p. 8, §3.4](https://pmc-oa-opendata.s3.amazonaws.com/PMC12320126.1/PMC12320126.1.pdf#page=8) | 31.8% | 0.01–0.48 |
| [Supporting Information caption, p. 13](https://pmc-oa-opendata.s3.amazonaws.com/PMC12320126.1/PMC12320126.1.pdf#page=13) | 14.3% | Unspecified |
| [Figure S1, original PowerPoint](https://pmc-oa-opendata.s3.amazonaws.com/PMC12320126.1/CAM4-14-e71098-s003.ppt), reconstructed at month 12 | 31.8% | About 0.08–0.60 |

**The central curve supports the Results estimate.** Its dashed bands at one year differ from the printed interval. The final step, at about 43.3 months, gives 15.9% with limits of 0.01069 and 0.47496 under the same calculation. Those limits are close to the printed interval. Rounding the upper limit directly to two decimals gives 0.47. The proximity does not establish how the interval was chosen. Neither the one-year nor final plotted step supports 14.3%.

## What the three censor marks allow

We interpreted the horizontal axis, labeled only “Time”, as months. The eight decreases align with every numeric time in Table 2 within 0.09 month. The three plus signs mark follow-up ending without an observed event. They fall near months 4.6, 17.5 and 56.6. Starting with 11 people, the numbers at risk just before the eight decreases are 11, 10, 9, 8, 6, 5, 4 and 2. Three people remain under observation at month 12. At each event we multiplied the preceding estimate by (n−1)/n and used Greenwood's sum of 1/[n(n−1)] with a two-sided log–log interval. All eight estimated levels and both bounds agree with the image within one pixel vertically.

Suppose the plot includes exactly the 11 evaluable patients, the eight numeric entries denote its eight events and “not reached” denotes its three censored records. The EMC case with a 43.3-month event crosses month 12. Of the other three records without events, two are EMC and one is an inflammatory myofibroblastic tumor. Only one censor mark precedes month 12. Therefore two or three EMC patients must be among the three still being followed at month 12. At most one of those EMC patients had a partial response. We cannot say which one or when a response was first observed. Losing follow-up early does not mean progression.

This interpretation goes beyond the [earlier response inventory](../../2026-12-13-emc-audit/treatment/README.md). The key limitation is that [Methods, assessment of outcomes](https://pmc.ncbi.nlm.nih.gov/articles/PMC12320126/#cam471098-sec-0016) define progression-free survival from testing to progression or death, whereas Table 2 labels its times “time to progression” without specifying the same origin. Matching numbers support the link. A different population, endpoint or time origin would break the deduction. Do not convert this bound into an EMC response rate or assume it begins on the day treatment started. No dated lung measurements or pretreatment growth are provided for these three people.

## Are there more cases in the national study?

The [related C-CAT analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC12775561/) includes 1046 patients registered from August 2023 through October 2024. The single-center testing period was November 2019 through October 2024. The reports share investigators and calendar time. **Do not add the patient counts.**

- [National Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12775561/#cas70214-tbl-0001) records two reclassifications to EMC, one previously called desmoplastic small round cell tumor and the other sarcoma of unspecified type. Both were assessed with FoundationOne CDx. These are diagnostic revisions within the study. Table 3 lists the EWSR1 and NR4A3 pair in both orders.
- [National Table S6](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/CAS-117-156-s006.docx) gives five EMC cases tested by FoundationOne CDx and one by GenMineTOP. [Table S7](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/CAS-117-156-s003.xlsx) has six matching histology rows, only two with gene entries in the amino-acid-change columns. Blank fields do not exclude the reported fusions. There is no therapy or response key.
- The [hospital Table S6](https://pmc-oa-opendata.s3.amazonaws.com/PMC12320126.1/CAM4-14-e71098-s008.docx) and [Table S7](https://pmc-oa-opendata.s3.amazonaws.com/PMC12320126.1/CAM4-14-e71098-s002.xlsx) have three EMC cases. The hospital report describes one reclassification from an unspecified sarcoma. Neither an initial label nor the order of fusion partners establishes patient identity across papers. National aggregate survival comparisons cannot extend the hospital treatment series.

## Verification and decision

We retrieved both complete reports and all 27 listed supplements. We screened the Word and Excel tables for EMC, chondrosarcoma, relevant fusions and treatment links and checked the survival graphic against the journal PDF. Other supplemental plots are aggregate analyses. Both reports offer underlying data on request. No linked correction appeared in Crossref's update queries or PubMed. The original publisher page for the hospital paper was inaccessible in this run. The archived journal PDF and XML agree on the conflicting percentages.

Run `python -B check.py` for the [treatment data](treatment.csv), [plot readings](plot.csv) and all three possible allocations. The image is 1022 by 672 pixels. From the top left, x=149 to 949 spans 0–60 time units and y=546 to 96 spans probabilities 0–1. Add the local archive directory for hash checks and verification of the article fields, supplements and pixels with lxml, Pillow and openpyxl. See [receipts](sources.json) and [plan](plan.txt).

**Priority for human review.** Compare pp. 8 and 13 against Figure S1. Confirm the analysis set, time origin, censoring and one-year interval before using this observation in a paper. This AI-assisted check supports a clarification question and a provisional follow-up bound. It does not establish clinical efficacy.
