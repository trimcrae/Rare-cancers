---
id: DOC-EMC-IMMUNOSARC-PRIOR-LINES
title: What the six-month estimates imply about previous treatment in the first trial
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test whether the original sunitinib and nivolumab trial can establish treatment line or a paired progression ratio for EMC.
scope: Initial phase II soft tissue sarcoma cohort and exploratory growth modulation analysis.
audience: [external reviewers, maintainers]
---

# The previous treatment counts narrow the possibilities

**Five to seven of the 49 people in the efficacy analysis appear to have started without previous systemic therapy.** This result covers all diagnoses. Even if the [EMC partial responder had prior antiangiogenic therapy](../../2026-12-15-emc-criteria/median/README.md), the data allow that person to have had one or multiple previous treatments.

## How the counts constrain each other

1. The [supplement, p. 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf#page=9) gives 45 of 52 participants with prior systemic treatment and 24 with more than one prior line. Thus seven had no prior line and 21 had exactly one. Three people were left out of the efficacy analysis because they never received nivolumab. Between 21 and 24 with multiple prior lines could remain.
2. [Table 3, p. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/#T3) reports central progression-free survival at six months of 47% with multiple prior lines and 49% with zero or one. Without early censoring, the estimate is just a fraction of the starting count. No fraction with denominator 21 through 24 rounds to 47%. None with denominator 25 through 28 rounds to 49%. Both groups therefore require early censoring.
3. [Figure 3, p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf#page=6) shows only two arrows before six months. Each group must have one. An arrow represents follow-up ending without progression. We counted other endings as events. Shifting every bar and both axis anchors by up to three pixels leaves the same two arrows. One nearby event can cross the boundary.

With one censoring among N starters after e events, and r people still followed at six months, the Kaplan–Meier estimate is (N − e)/N × r/(N − e − 1). Checking all possible positions, with events counted before same-time censoring, gives only these pairs under nearest whole percent rounding.

| Prior lines | Efficacy participants | Still followed without progression at six months |
|---|---:|---:|
| Multiple vs zero or one | 21 vs 28 | 9 vs 13 |
| Multiple vs zero or one | 23 vs 26 | 10 vs 12 |

Both require 22 still followed at six months in total. **At least one and possibly all three excluded participants had multiple prior systemic treatments.** That leaves 42 to 44 previously treated among 49, tightening the [earlier minimum of four untreated](../../2026-12-15-emc-criteria/esmo/README.md) to five. This assumes consistent prior-line definitions, a complete split of the same 49, standard unweighted survival estimates and correct percentages, chart and censor markings. Truncation, a different denominator or a transcription error could change the result.

Four deliberately chosen synthetic allocations reproduce these rates, rounded medians of 4.1 and 5.6 months and a two-sided log-rank P value rounding to 0.28. Either group size is possible with all four EMC cases having multiple prior lines or none having multiple lines. Both extremes allow the [earlier example](../../2026-12-15-emc-criteria/median/check.py) with 11 previous antiangiogenic recipients including the EMC responder. A person can have a single prior line that included such a drug. These examples use plot order with distinct times and a one-pixel right shift as in the earlier analysis. They do not recover actual treatment histories or fit survival after progression or the reported intervals.

## What could the reported 31% mean?

A growth modulation index compares the time to progression on one treatment to that on the previous treatment. [Reference 28 of the trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC4271084/) reports 81/279 exceeding 1.33 in a different study. [The GEISTRA report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7917652/) also uses consecutive treatment intervals. Neither supplies IMMUNOSARC patient data.

The [initial trial, p. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) gives 31% above 1.33 without an explicit count. If all and only previously treated efficacy participants had paired intervals and the percentage is a rounded raw fraction, **13/42** is the only possibility. If all 45 previously treated entrants contributed, **14/45** fits. Missing prior intervals or a different treatment of censored follow-up allow other answers. The [Seville repository PDF, p. 6](https://idus.us.es/server/api/core/bitstreams/0491b969-c0e9-431e-8179-6290a792b62b/content#page=6) repeats the figures. Neither copy resolves the [earlier ambiguity about ranges](../../2026-12-14-emc-lung-growth/mixed/README.md). Sensitivity of a diagnosis to a drug class is different from having received that class. No prior lung growth rate or treatment comparison specific to EMC follows.

## Coverage and verification

[Plan](plan.txt) · [Sources and search receipts](sources.json) · [Published bar coordinates reused](bars.csv). Searches on 16 December covered OpenAlex, Europe PMC, Crossref, OpenAIRE, DataCite and university repositories, including disease, drug, trial, growth index and prior exposure terms. The combined trial and growth-index search in Europe PMC and the OpenAlex search for IMMUNOSARC with 26.82 each retrieved the initial report alone. OpenAIRE yielded 27 trial title leads, including overlapping abstracts. [A registry review, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10698259/) describes a different diagnosis, alveolar soft part sarcoma. An XML text scan of all eight Word supplements to a [2025 growth index review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12081581/) found no trial name, initial publication DOI or “nivolumab and sunitinib” in displayed text. Alternative wording and images may escape. French thesis access and some index queries failed. This was a targeted search. No direct prior treatment assignment surfaced. The [previous conference search](../../2026-12-15-emc-criteria/esmo/README.md) remains incomplete.

Run `python -B check.py` for bounds and log-rank checks. Add the raw directory as an argument for hashes, source passages and figure pixel checks. AI analysis awaits human review. A cross-tabulation of previous lines, efficacy inclusion, paired intervals, censoring and best response by subtype could settle the question.
