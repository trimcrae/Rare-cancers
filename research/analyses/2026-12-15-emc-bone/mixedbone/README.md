---
id: DOC-EMC-BONE-LUNG-MIXED
title: Counting lung and bone involvement in mixed sarcoma reports
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Bound paired sites at diagnosis and test whether irradiated lung lesions have attributable EMC outcomes.
scope: Registry tables and a targeted search of mixed cohorts outside Tokai.
audience: [external reviewers, maintainers]
---

# How many had both lung and bone metastases?

**Four to six of the six patients with bone involvement must also have had lung involvement** if the same site analysis underlies the published tables. These are records classified as extraskeletal myxoid chondrosarcoma (EMC) at diagnosis. Later spread, the order of onset and response to treatment remain unknown.

## Why a range is possible

[Liu et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9303001/) give 25 with distant spread among 164. Of those 25, 23 had lung involvement. Only two places remain outside the lung group, so at least four of the six with bone involvement must also have lung involvement. All six could overlap. Both extremes and the intermediate value of five are feasible even if the four sites must cover all 25.

| SEER group | Records | Source |
|---|---:|---|
| Full subtype, ICD-O-3 9231 | 459 | [S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9303001.1/Table_1.docx) |
| Bone at diagnosis | 6/164 | [S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC9303001.1/Table_3.docx) |
| Brain | 1/164 | [S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC9303001.1/Table_4.docx) |
| Liver | 1/164 | [S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC9303001.1/Table_5.docx) |
| Lung | 23/164 | [S6](https://pmc-oa-opendata.s3.amazonaws.com/PMC9303001.1/Table_6.docx) |
| Nodes, separate analysis | 7/99 | [S7](https://pmc-oa-opendata.s3.amazonaws.com/PMC9303001.1/Table_7.docx) |

The US registry extraction covers 2000–2018, excluding primary site codes C40.0 through C42.1 as described in Methods. This is a histology code with a site filter. There is no individual molecular confirmation here. The analysis of distant sites excludes unknown status. Do not treat the 295 records outside the 164 as free of metastases or infer percentages among all EMC patients.

[All 38 shared categories](sites.csv) have matching denominators across the five tables. Totals reproduce 35,987 patients and 4,299 with distant disease. Site totals reproduce 1,160 bone, 205 brain, 1,571 liver and 2,744 lung. Table 1's extra parenthetical epithelioid sarcoma row (30/171) is excluded from the sum. S1 groups that subtype under sarcoma NOS. These checks support common membership without proving it. If the tables concern different sets of 164, there is no positive lower bound. If they share the 25 and all four sites exhaust that group, 17–19 had lung involvement alone among these sites.

## Lung radiation delivered to five people in Bologna

[Longhi et al., PDF pp. 4–6](https://pmc-oa-opendata.s3.amazonaws.com/PMC11544818.1/PMC11544818.1.pdf) report all 102 patients received lung stereotactic body radiation therapy (SBRT) at least once. Table 2 lists five EMC among 51 soft tissue sarcomas. The authors mention 12 exclusions but repeatedly describe 102 treated. Methods give enrollment in 2010–21 with follow-up through 2023. The abstract gives 2010–23. Bone relapses occurred in the overall cohort. There is no EMC-specific bone or response breakdown. Table 4 only labels bone versus soft tissue primaries.

- The [journal Results](https://www.mdpi.com/2072-6694/16/21/3593) report 276 nodules irradiated. Complete, partial, stable and progressive counts of 168, 18, 24 and 61 sum to 271. Adding three unevaluable **patients** as if they were nodules produces 274. This is the only denominator up to 276 reproducing all five percentages with the displayed precision. Three patients could have five unevaluable nodules. That could explain the number left over but not the common denominator. Ask for counts by patient, nodule and assessment eligibility before interpreting 61.3% as a remission rate.
- [Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11544818.1/cancers-16-03593-g001.jpg) gives 560 recurrences by bar heights. The [Table 3 counts](episodes.csv) sum to 546. Both give a median of five, compared with four in the text and Table 1. Subtracting the first episode for everyone gives four but changes the minimum from one to zero. Shifting a single episode for 14 people could connect the distributions arithmetically. Excluding an initial event for all 25 with lung disease at diagnosis cannot alone account for 14. Table 4 includes four initially metastatic people with one to three listed episodes, without explaining how the initial event was classified.
- Results mention 40 survivors after 60 deaths. The breakdown of 22 with disease and 20 without implies 42, agreeing with the abstract and 102 minus 60. Five-year survival from SBRT is 36% in the abstract and 37% in Table 1 and Results, which also differ in interval limits. Verify definitions and rounding. The data statement directs requests to the author. No attached data supplement appeared in the XML. Crossref returned zero indexed updates.

## Retrieval consequences

The [previous discovery list](../../2026-12-13-emc-lung-outcomes/search/discovery.csv) includes the Bologna article under “other title”. Its tables sit outside the XML body in a separate floats group. Adding tables, captions and floats with space-separated text produced **30 extra flags**, including Bologna and [a separate irradiation cohort, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10073839/). The latter explicitly shows one EMC, zero liver and one lung irradiation. No response can be assigned from that row. [Another table](https://pmc.ncbi.nlm.nih.gov/articles/PMC7761870/) lists M2 with EMC, lung spread and prior radiotherapy but an unusual MEAF6-PHF1 finding. Verify diagnosis and irradiated site before using it.

[Plan](plan.txt) · [Search receipts](sources.json) · [Screen](screen.csv). PubMed q1–3 sought mixed bone studies and aliases. One quoted spine phrase was missed. PMC pm0–1 and Europe PMC long0–1 used disease names, NR4A3 and site or treatment terms. Among 611 identifiers, 161 were index-only, 66 unavailable, 23 without XML bodies and 361 scanned. The broad pattern flagged 201 bodies and another 30 after expansion. The extra flags include false positives and changes due to spacing. This was targeted review, with other leads pending. [EORTC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8993578/) and [Italian skeletal survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC3637638/) pool other histologies. Their results cannot be assigned to EMC.

Run `python -B check.py` offline. Append the source folder for verification with lxml and pdftotext. Two AI readings agreed on Figure 1. Human verification is pending. Next, rerun broader lung searches on tables outside the body and seek linked histology and nodule response records. Keep these observations out of efficacy comparisons.
