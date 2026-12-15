---
id: DOC-EMC-MOURA-IMMUNOSARC-BENEFIT
title: How much does the IMMUNOSARC marker report tell us about EMC?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Evaluate a reported risk ratio and the overlap of four people with EMC across sources.
scope: The original nivolumab and sunitinib cohort, associated records and a separate search for Italian scan captions.
audience: [external reviewers, maintainers]
---

# Four EMC profiles and a reported thirteenfold association

**At least two of the four people with EMC fell into the low EZH2 group.** We cannot tell which group contained the person with a partial response. The reported relative risk of 13 across sarcoma types cannot be reproduced as a simple ratio of the chances of response or stable disease in the two groups using the original trial counts.

## How the four fit

The [2022 Moura conference report](https://doi.org/10.1200/JCO.2022.40.16_suppl.11549), checked in [Crossref](https://api.crossref.org/works/10.1200/JCO.2022.40.16_suppl.11549) and [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1200/JCO.2022.40.16_suppl.11549), gives 52 high and therefore 12 low among 64 participants with EZH2 measurements. The four extraskeletal myxoid chondrosarcoma cases, abbreviated ECM there, had a median expression score of 461.42. The two smaller scores must be below the 570.15 cutoff. EMC thus accounts for between two and four of the twelve low results, even though it accounts for only four of 64 overall. The cutoff was calculated using MAXSTAT in this cohort. The mix of diagnoses could influence any pooled association.

[Martin-Broto et al., Table 1 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) report four EMC participants, all in phase II. The 2022 abstract cites the same trial identifier, treatment and 65 soft-tissue participants. The [later correlative manuscript](https://iris.unito.it/bitstream/2318/2019431/1/ccr-24-1782.pdf), PDF pp. 10, 17 and 45, and [supplemental flow diagram](https://ndownloader.figshare.com/files/50517486) identify 64 baseline profiles, 34 paired profiles and three paired EMC cases. Assuming these are the same four, at least one with low EZH2 also had a week 13 tumor profile. [The original chart](../../2026-12-14-emc-lung-growth/mixed/README.md) shows lengthy progression-free follow-up for all four. None of this identifies changes in lung lesions or whether treatment worked better in one marker group. Keep these reports together, separate from the later EMC expansion.

## Why the reported quantity needs clarification

The 2022 report defines clinical benefit as response or stable disease versus progression as best response. It reports a relative risk of 13 with a 95% confidence interval of 3.0–56.9. It omits the underlying outcome table. Test the ordinary interpretation of the probability of benefit in the low group divided by that in the high group. Assume unique profiles from the same 65 people, the original RECIST assessments and retention of all cases with known outcomes and profiles.

| How much information we use | Largest possible simple ratio |
|---|---|
| Phase II alone supplies 1 complete response, 5 partial responses and 33 stable cases in 46 evaluable people. At most one of those 39 can be missing from the 64 profiles. Even giving all 12 low cases benefit leaves at least 26 in the high group. | 1 divided by 26/52 = **2.00** |
| Phase Ib adds 7 partial responses and 3 stable cases among 14 evaluable people. Only two evaluable people had bone sarcomas, so at least eight additional soft-tissue cases meet the definition. At least 46 in total have both a profile and a favorable outcome. | 1 divided by 34/52 = **1.53** |
| Restrict both groups to people with a profile and an evaluable outcome. The trial reports 58 evaluable soft-tissue cases. Enumerate which outcome category lost the single missing profile and all splits between groups. | **1.32** (45/34 exactly) |

The first two upper bounds even allow every unknown outcome to be counted as unfavorable. Among tables with a defined finite crude odds ratio in this direction the maximum is 22/7. If every evaluable low case benefited, the denominator would be zero and the odds ratio could be infinite. The 2022 report may use different outcome coding, exclusions, review times, an adjusted analysis or another statistic. No replacement estimate is established. **Request the two-by-two table, coding, assessment source and model specification if this is pursued.** The numbers give no basis to use EZH2 for EMC treatment decisions.

The [2024 correlative analysis](../../2026-12-14-emc-pediatric/immune/README.md) studies a separate score. Its introduction gives 85% clinical benefit, compatible with 39/46 in phase II. It does not establish the numerator for the marker analysis. Searches of the manuscript text and [nine supplements](https://api.figshare.com/v2/collections/7541193/articles) including OCR of five figures did not locate an EZH2 outcome table. OCR can miss text. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT03277924) had no posted results. The abstract index, seven PubMed hits and targeted citation checks supplied no clarifying version. No Crossref update surfaced. Direct ASCO access failed, leaving the presentation unverified.

## How this surfaced

The [original question](plan.txt) concerned [Italian sunitinib monotherapy](../../2026-12-15-emc-followup/italy/README.md). Semantic Scholar returned 92 citing records for the 2014 series. The 55 citation excerpts from 36 records contained none of the tested chest or figure cues. The 2016 update led via Semantic Scholar and OpenCitations to [a 2017 article, reference 57](https://pmc.ncbi.nlm.nih.gov/articles/PMC5455204/), which discusses drug activity without identifying either chest sequence. Two Italian-language OpenAIRE matches preceded the study. The [twelve tumor profiles](https://pmc.ncbi.nlm.nih.gov/articles/PMC6766969/) refer to the earlier analysis methods but provide no case-to-scan key. No caption or linked organ outcome was recovered. Excerpts cover only part of the literature. A ten-record OpenAIRE search for sunitinib and the disease identified the combination report assessed above. It cannot answer the monotherapy question.

[Searches, source links and hashes](sources.json) include access limitations. Run `python -B check.py` for arithmetic or `python -B check.py ../raw` with the archived files named by key, lxml and pdftotext for selected source and search checks. Human adjudication and independent review of the original presentation are outstanding. Keep this incidental finding outside the fixed retrieval study.
