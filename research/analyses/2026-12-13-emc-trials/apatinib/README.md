---
id: DOC-EMC-APATINIB-TIMING
title: What the apatinib dates can explain
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test the reported EMC response duration against the public appendix.
scope: One retrospective series and a possible earlier overlap.
audience: [external reviewers, maintainers]
---

# What the apatinib dates can explain

**Withhold the 21.2 months and a single response rate.** Starting the clock at treatment initiation reproduces all three times under one simple assumption. The study defines duration of response from the first documented objective response. The appendix supplies no such dates.

[Xie and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/) reviewed records of 40 people who received apatinib across five diagnoses and lost seven to follow-up. Three of the 33 analyzed cases were classified as extraskeletal myxoid chondrosarcoma (EMC) following pathology review. Individual molecular confirmation is unavailable. The [registry](https://clinicaltrials.gov/study/NCT04260113) lists an interventional design, but the official title and paper specify retrospective review. First registration followed the analysis cutoff. Keep this evidence separate from prospective trials.

## A test of the clock

We subtracted each apatinib start date from the date in the appendix progression field. For the one blank field coded as no progression, we tried the study cutoff of February 2, 2020. The other two records carry a code for deterioration in general condition. Neither code establishes a progression date.

| Interval in increasing order | Days | Using 30 days per month | Using 365.25 days per year |
|---|---:|---:|---:|
| Shortest | 327 | 10.9 months | 10.7 months |
| Middle | 636 | 21.2 months | 20.9 months |
| Longest, assuming cutoff | 843 | 28.1 months | 27.7 months |

The first conversion reproduces the range and median in Treatment Activity. This suggests that a summary of elapsed time from treatment start may have been labeled as response duration. It cannot establish the authors’ method. Last contact could precede cutoff. Deterioration, stopping therapy, documented progression and death are distinct events. The calculation cannot verify progression-free survival or time on treatment either.

## A separate disagreement on response

The [September census](../../../literature/emc-census-2026-09-12/REPORT.md) already flagged the count conflict. The [December audit](../../2026-12-13-emc-audit/treatment/README.md) used the article text. Both analyses concern the same three people.

| Source | EMC partial response and stable disease | All 33, partial response / stable / progression |
|---|---|---|
| Treatment Activity and Table 2 | 1 and 2 | 6 / 23 / 4 |
| [Appendix Table 1 transcription](../../../literature/emc-census-2026-09-12/apatinib-2020-extraction.json) | 2 and 1 | 8 / 22 / 3 |

[Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7237692.1/CMAR-12-3513-g0001.jpg) favors the narrative. Only one of three brown bars reaches 30% shrinkage. Target measurements alone cannot establish confirmed responses. Table 3 gives 24.24% overall, consistent with eight of 33. Table 2 specifies confirmed responses. Confirmation or different reads might explain some differences, but moving two partial responses to stable alone would yield 24 stable and three progressing. An adjudicated breakdown and response dates are needed. Either version includes stable cases without an objective response.

[Figure 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC7237692.1/CMAR-12-3513-g0004.jpg) compares treated subtypes. Its EMC hazard ratio of 0.31 has a 95% interval from 0.07 to 1.44, compatible with differences in either direction. Without an untreated comparison, slower natural growth could explain apparent benefit.

The [historical A3 sum](../../2026-12-13-emc-audit/treatment/baseline.csv) gives 13/58 from the text, 14/58 using the appendix or 12/55 excluding this study. Its cohorts differ. These sums test arithmetic only. The historical 6/47 and 42/47 exclude this study. [Xie 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5889565/) described three chondrosarcomas without specifying EMC. Only one of the later EMC treatment starts preceded that study’s January 2017 database lock. Assuming the same initial treatment dates, at most one could overlap. Do not combine them.

## Reproduction

Run `python3 check.py` here for offline arithmetic. Add `../../../literature/emc-census-2026-09-12/apatinib-2020-extraction.json` as its argument to verify inputs against all 33 archived rows. A new [publisher appendix](https://www.dovepress.com/get_supplementary_file.php?f=253201.docx) request returned HTTP 403. We used the September transcription. A limited Europe PMC search returned only the original paper. [Source receipts](sources.json) include dates, query and hashes.
