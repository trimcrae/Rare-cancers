---
id: DOC-EMC-ITALY-CHECK
title: What could explain the treatment and lung counts in Chiusole 2020?
kind: memo
date: 2026-12-13
last_verified: 2026-12-13
status: live
audience: [maintainers, external reviewers]
scope: Aggregate checks of the 59-person Padova and Villejuif series.
purpose: Determine which uncertainties warrant a private request for clarification.
---

# What could explain the treatment and lung counts?

**One short query to the authors is worthwhile.** Two summaries from [Chiusole and colleagues](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2020.00828/full) cannot be recovered under common definitions. The survival graph offers a useful clue about the number of people with lung metastases. It also illustrates why guessing a replacement figure is risky. [Searches for another version](coverage.md) did not settle either question.

## Can a different set of patients explain both?

**A change in headcount alone falls short.** The [earlier treatment audit](../../2026-12-13-emc-audit/coherence/README.md) reconciles the first line, including two patients without an assessable outcome. For the second line, the Table 3 component percentages and response descriptions imply five people with disease control and nine without, counting each treated patient once. Dropping decimal digits from 6/13 gives 46.1%. This is the only such fraction with at most 14 people.

- Excluding one person from the 14 can never turn five controlled outcomes into six. Deduplicating courses with unchanged outcomes cannot do so either.
- Moving from 5 controlled, 9 progressing and 0 unassessable to 6, 7 and 1 requires at least two people to change category. For instance, one progression could be classified as controlled using a different outcome rule, and another could be excluded. These are hypothetical changes.
- If the component percentages are set aside, the narrative leaves the third trabectedin outcome unclear. Counting it as controlled and excluding a progression works arithmetically, but then all three trabectedin recipients would have disease control, inconsistent with the published 66%.

The study gives no cross-tabulation linking treatment, site and eligibility. A different data cut or analysis rule could affect both summaries. We found no evidence identifying that rule. Do not substitute 5/14, assume 6/13, or infer drug benefit.

## What the whole survival graph adds

In a standard Kaplan–Meier survival curve each downward step records one or more deaths. Its size depends on how many people were still under observation. [Figure 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC7308468.1/fonc-10-00828-g0004.jpg) compares **sites of spread**. It cannot establish the value of lung surgery. A [2020 editorial](https://pmc.ncbi.nlm.nih.gov/articles/PMC7659953/) repeated the authors’ favorable interpretation for “solitary lung metastases.” Disease confined to the lung could involve more than one nodule. Figure 4 supplies no nodule counts and reports P = 0.137 for the site comparison.

| Site group | Minimum still under observation at first drop | Approximate successive survival percentages |
| --- | ---: | --- |
| Lung only | 10 | 80, 70 |
| Lung plus another site | 12 | 83, 65, 37, 25, 0 |
| Outside the lung only | 4 | 75, 50, 25, 0 |

Those minima already sum to **26**, the reported metastatic population. Under the assumptions below, 26 therefore forces the split 10, 12 and 4, with nobody lost before their group's first death. The 22 lung cases in the Results fit that split. The 4 bone and 12 other cases would have to be disjoint to account for the 16 people with any spread outside the lung. Table 1 instead gives 23 lung, 4 bone and 14 other. With only 26 people, 23 lung cases leave at most three outside the lung only.

Two sensitivity checks matter.

1. A blue plus appears near time zero, before the first drop. If it marks someone leaving observation then at least 27 people are needed. The article does not explain this symbol. With a hypothetical 27, assigning this mark to lung only would permit Table 1's site counts at 11, 12 and 4, with two people in both the bone and other categories. That scenario contradicts Table 1's stated total and cannot also give the prose counts at the same time. Six patients presented with metastases and 20 later developed them among the 49 treated with curative intent. Four of 59 remain outside that arithmetic. Their status cannot be filled in from this graph.
2. The published P value of 0.137 can arise if events shown in the same year occurred at different times. Treating them as exact ties yields different answers in the tested scenarios. We have no basis for claiming the P value is wrong. The precise clock, unrounded times and censoring are unknown.

The most useful request is for the actual group sizes, date used for assigning sites, survival time origin and treatment counts. A [private draft](draft.md) is ready for review. Nothing was sent. This is a clarification candidate. The [earlier citation screen](../../2026-12-13-emc-audit/forward/README.md) found limited evidence of the specific treatment rate spreading, and a stand-alone treatment or prognosis paper is unwarranted.

## Reproduce the checks

Run `python replay.py | cmp - results.json` for an offline check. With Pillow installed, `python replay.py --cache /tmp/emc-italy --fetch` also checks the graph and selected article and archive records. It reports changed hashes. [Inputs](heights.csv), [outputs](results.json), [design](design.md) and [source log](sources.json) accompany the script.

The 656 × 599 image uses zero-based rows 21.5 and 497 for survival 1 and 0. Flat sections and drop years were read from the graph. The optional check detects red or blue intensity peaks in the specified horizontal strips, excluding the terminal drops to zero. Starting at one person and increasing the group size, the script tests every decreasing integer sequence of numbers at risk until a fit occurs. At risk count n, one death multiplies survival by (n−1)/n. Consecutive deaths include ties and skipped counts allow losses to follow-up, even within an apparent drop. The minima held with 1, 2, 3 and 5 pixels of vertical tolerance. This assumes unweighted survival, no late entry, visible plateaus and three mutually exclusive classes. For the site check, bone and other non-lung sites together cover all spread outside the lung.

The timing check takes the minimum split and treats later plus signs as censoring. The [R survival plotting code](https://github.com/cran/survival/blob/3.1-8/R/plot.survfit.R) supports placing such a mark midway down a drop when a death and censor coincide. The paper states R 3.6.1 but does not specify this plotting function or package version. Lung deaths number 2 and 1 at the two drops. Seven lung censors are allocated over years 6, 12, 14 and 20, at least one each. Mixed deaths number 2, 2, 3, 1 and 1, with one censor each at years 2, 6 and 13. Each other-only step has one death. With the ordinary three-group log-rank test, deaths before censoring at ties, 20 annual allocations gave P from 0.042 to 0.104. Allowing distinct orders within each year, preserving the per-group steps, 17 of 3,780 schedules round to 0.137. These are existence checks, without probabilities for any schedule or a joint fit to every other survival summary. They do not reconstruct patient histories.
