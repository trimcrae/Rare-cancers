---
id: DOC-EMC-LUNG-OUTCOMES
title: What happened to the lung tumors during treatment?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test how much pulmonary response information can be recovered from EMC clinical reports.
scope: All 34 earlier evidence entries, selected historical series and a targeted search for individual courses.
audience: [external reviewers, maintainers]
---

# What happened to the lung tumors during treatment?

**A study can call the cancer stable even when the measured lung tumors shrink substantially. A different study can report overall tumor shrinkage without saying whether any lung tumor shrank.** For extraskeletal myxoid chondrosarcoma (EMC), both situations occur in published reports. This matters when trying to learn which treatments help people with cancer in the lungs.

[Trial evidence](lung/README.md) · [Growth before treatment](growth/README.md) · [Other entries](broader/README.md) · [Earlier series](history/README.md) · [Case reports and search gaps](search/README.md)

## One person, three different numbers

In the [Japanese trabectedin study, Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/#Fig2), the authors explicitly identify the selected tumors as lung lesions. The measure is the sum of their diameters. It does not tell us how much each tumor changed.

| When | Change from the start | What it means |
|---|---:|---|
| Enrollment | Starting sum of 38.4 mm | Table 1, subject 2 |
| Four months | 27% smaller | Below the usual 30% decrease required to call it a partial response. The best overall result was stable disease. |
| 9.2 months | 50% larger | The decrease did not last. The study had already recorded progression at 7.4 months. |

Table 2 gives 8.9 months on treatment. The [graph check](growth/README.md) helps reconcile the dates without guessing why treatment continued. The larger 58% decrease in the next figure belongs to a different cancer. The study diagnosed both cases as EMC, but a related report confirms the characteristic gene rearrangement in only one and does not identify which.

In the [cabozantinib study, Figure 2C](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/), the patient had a confirmed partial response after ten cycles. Later scans show chest improvement with disease in the lungs and their lining. There is no separate percentage for the lung tumors.

## What we can learn by separating sites

1. **Growth elsewhere can be missed.** [Two case reports](search/README.md) describe lung disease as controlled or stable while a pelvic tumor grew, one on pazopanib and one during a later interval on trabectedin. In the second case the lung nodules first appeared on treatment. Reporting only that later stable interval would be misleading.
2. **The starting site does not locate the response.** In an [11-person chemotherapy series](history/README.md), three people with lung involvement had partial responses. All three had other tumor sites. Of the four with lung alone listed at treatment, two were stable and two progressed. This small comparison cannot establish a difference in drug sensitivity.
3. **Some clues survive missing labels.** In the [apatinib report](broader/README.md), if the archived site codes and subtype labels hold, every way of matching the three cases to the chart gives the lung-only case a decrease. It could be as little as 2%, within ordinary measurement variation. A formal partial response cannot be assigned.
4. **Stability means more when we know the previous pace.** Of the five trial groups with clear overall outcomes in the [earlier 659-paper comparison](../2026-12-13-emc-validation/README.md), two required recent progression. None of the [seven detailed reviews](growth/observations.csv) supplied comparable untreated lung measurements for the indexed cases. Slow growth without systemic treatment is documented.

## Research decision

**Shelve the standalone paper on lung treatment effectiveness.** The site distinctions are supported, clinically useful for reading the literature and drawn from previously published observations. They do not establish a new drug effect, a response rate, a predictive biomarker or a preferred treatment. They also do not show that trial authors misclassified these patients. The evidence is too selected for comparisons. An independent check of the strongest figures confirmed the Japanese site label and found no separate lung measurement in the cabozantinib panel. An additional review could differ because of missing reports, images or patient identifiers.

The highest-value next step is to look for **linked, dated lung and other-site measurements** from consecutive patients, including those who progressed. For each course, capture two scans before treatment where possible, a baseline, follow-up, new lesions, local procedures and reasons for stopping. Keep changes in measured lesions separate from symptoms and survival. A paired series with documented prior growth could reopen the question. One more favorable anecdote would leave the decision unchanged.

The immediate retrieval priorities are the unresolved titles and [case gaps](search/README.md), the 2014 sunitinib series and [McGrory report](history/README.md), the cemiplimab supplement, and the missing link between apatinib site and outcome. In parallel the broader question of how often full reports recover trial outcomes remains separate. No manuscript is ready from this analysis.

## Scope and reproduction

We reconciled [seven entries](lung/evidence.csv) and [27 others](broader/evidence.csv) against the [previous 34](../2026-12-13-emc-validation/outcomes.csv). These are clinical evidence entries including exclusions and aggregate reports. [Additional search decisions](search/decisions.csv) overlap the earlier material. We never add these counts as people. The exploratory PMC search has [54 unresolved titles](search/discovery.csv) and used a title filter for the additional case checks. No exhaustive claim is justified.

Run `python replay.py` in this directory with Python 3.10 or later. The checks use the saved records and existing repository tables, with no network dependency. They validate coverage, arithmetic, selected source hashes, the historical regrouping and the sensitivity to chart readings. They cannot independently check clinical interpretation. Each subdirectory describes the underlying evidence and the limits of verification.
