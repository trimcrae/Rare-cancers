---
id: DOC-EMC-DSS-QUARTILES
title: What 41 months can tell a reader about metastatic EMC
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test whether reported survival summaries can describe the same curve in three registry articles.
scope: The Japanese EMC report, two related primary papers and the limits of aggregate survival data.
audience: [external reviewers, maintainers]
---

# What 41 months can tell a reader about metastatic EMC

**Cite 41 months as reported median follow-up in the group with distant spread at diagnosis. Do not use it as the time by which half were estimated to have died of EMC.** The same distinction applies to 38 months for all 171 patients. [Masunaga and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/) describe both figures as survival and follow-up in Results. Table 1 identifies them as follow-up. At five years, estimated disease-specific survival was still 75.8% among the 29 patients with distant spread and 88.6% overall. The estimates cannot establish any individual's prognosis or the benefit of a treatment.

## A check any reader can repeat

A survival curve can stay flat or fall. Once it reaches half, it cannot later rise above half. Compare the printed median with a later point estimate for the same group, event, starting date and curve. If disease-specific survival remains above 50%, the reported median cannot describe that curve. This reasoning also applies when a program reports the midpoint of a flat stretch at 50%. It does not tell us whether the median was reached later.

We applied this check to the [three full reports and initial stage groups](clinical/README.md) identified by a targeted search after the EMC finding. The articles cover distinct cancers. We did not pool patients, count overlapping subgroups as independent evidence or use the mechanical check to estimate a rate of reporting errors.

| Cancer and extent at diagnosis | Printed months called median survival | Later survival point used for the median | Result for the median |
|---|---:|---|---|
| [EMC](https://doi.org/10.1186/s13018-025-06245-6), all | 38 | 88.6% at 60 months | Incompatible |
| EMC, no distant spread | No separate median identified | 91.3% at 60 months | Follow-up only |
| EMC, distant spread | 41 | 75.8% at 60 months | Incompatible |
| [Mesenchymal](https://doi.org/10.1051/sicotj/2024043), all | 31.5 | 62.7% at 60 months | Incompatible |
| Mesenchymal, no distant spread | 33 | 79.8% at 60 months | Incompatible |
| Mesenchymal, distant spread | 18 | 53.0% at 24 months | Incompatible |
| [Dedifferentiated](https://doi.org/10.1051/sicotj/2025011), all | 11 | 56.1% at 12 months | Incompatible |
| Dedifferentiated, no distant spread | 14.5 | 37.1% at 60 months | Inconclusive |
| Dedifferentiated, distant spread | 5 | 23.4% at 12 months | Inconclusive |

The metastatic mesenchymal group illustrates why the choice of time matters. Five-year survival of 19.9% alone would not resolve the question. The published two-year value excludes an 18-month median if these estimates describe one curve. A fourth article available to us as an abstract has a possible additional discrepancy. We excluded it because group and time alignment could not be checked in full. The [selection record](clinical/README.md) retains it and the other exclusions.

## What the figures add

The [EMC paper’s Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/#Fig1) plots the groups separately. The curve for people with metastases falls below half well after five years. The uncertainty band is wide and the figure lacks numbers at risk. The [earlier curve check](../2026-12-13-emc-trials/japan/README.md) shows why late steps can be unstable. The pooled curve is absent. We did not extract a new survival median. EMC has a historical name. The source describes a mesenchymal tumor of uncertain differentiation. The other two cancers serve as reporting comparisons only.

For dedifferentiated chondrosarcoma without distant spread, [Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11905765/) suggests survival was still above half at 14.5 months. This is a visual assessment. The independent numerical test keeps this comparison inconclusive on printed percentages alone. The six conflicts are unchanged. [Bibliographic records](articles.json) include the six PubMed results and statistical references.

## What can the accompanying ranges mean?

We asked a separate, conditional question. Could the endpoints of the published interquartile ranges be survival-time quartiles estimated from the same curves? The first and third quartiles of time to an event correspond to estimated survival reaching 75% and 25%. See [SAS documentation](https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_lifetest_details03.htm), [R survival documentation](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/quantile.survfit.html) and [Clark et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2394262/) on survival and follow-up. The papers do not establish that the authors intended that interpretation.

- **Five lower endpoints** conflict with the stated survival estimates if read this way, in both EMC comparisons and all three mesenchymal groups. For metastatic EMC the range starts at 14.5 months. Even at 60 months the estimate is above 75%.
- **Two upper endpoints** fail this interpretation in the dedifferentiated report. For example, 37.1% at 60 months in the group without distant spread precludes reaching 25% survival by 36.8 months. It does not exclude reaching 50% by 14.5 months. Table 1 labels 14.5 (5.8–36.8) as follow-up for that group.
- These are checks on overlapping summaries. They are not additional contradictions in the medians. The Results may describe the observed time until death or last contact, including patients still alive. Only the authors or the underlying analysis can establish how they calculated the statistics. The EMC paper separately gives 33 months among the 19 disease deaths.

## Decision and limits

Prioritize one focused clinical clarification of the EMC report, with the two other histologies as context. Request separate labels for observation time, time among deaths and survival estimates. Ask for the follow-up method, handling of other causes of death, and Kaplan–Meier medians with confidence intervals if estimable. Do not substitute a new median. The EMC analysis excluded 22 patients followed for less than six months as well as patients missing size or grade. Its published five-year estimates and confidence intervals apply to a selected cohort.

There is no demonstrated treatment change or patient harm. No linked correction was found in the sources checked on December 13. Recheck if the authors explain the statistic, if the papers change or if aggregate curves and risk tables become available. A different endpoint, origin or population could resolve a comparison. [Journal routes and limitations](venues/README.md) distinguish corrections from a broader report. This checkpoint grants no authority to send or submit anything.

## Evidence and reproduction

The [analysis choices](plan.txt) are retrospective. From this folder run `python check.py` with Python 3.12. It checks the [nine rows](landmarks.csv), including missing and inconclusive results, against every available 12-, 24- and 60-month point in those rows. The test allows ±0.5 months and ±0.05 percentage points and checks both time orderings. The three last columns give percentages. The reported interquartile endpoints are q1 and q3. The clinical text supplies the interpretation.

Add `--fetch` to verify the three exact full-text XML hashes, Results sections, stated month ranges, and stage-specific and overall percentages. Group definitions and sample counts were checked manually. [Source receipts](clinical/sources.json) include the targeted PubMed search. Run `python clinical/check.py` separately for the simpler median check including the provisional abstract. [Independent PDF calculation](independent.py) uses the precision of each printed number, checks only later survival points and supplies [page locations](independent.tsv). The main script verifies that the two calculations give identical flags.

One lead integrated this work starting from 55811a9e21. The public-data audit, journal search and independent statistical challenge used separate Codex agents within a seven-slot campaign. The statistical reviewer knew the hypothesis. Both approaches used the same published evidence. No independent human review, patient records or paid computation are represented.
