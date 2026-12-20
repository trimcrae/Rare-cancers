---
id: DOC-EMC-BENCHMARKS-20261220
title: What can six-month outcomes establish in extraskeletal myxoid chondrosarcoma?
kind: memo
status: live
date: 2026-12-20
last_verified: 2026-12-20
purpose: Distinguish trial decision counts from survival estimates and compare the denominators behind selected EMC treatment claims.
scope: AI-only synthesis of historical chemotherapy, trabectedin, pazopanib and two successive sunitinib plus nivolumab cohorts.
audience: [external reviewers, maintainers]
---

# What can six-month outcomes establish in EMC?

[Comparison workbook](EMC-six-month-benchmarks.xlsx) · [Source table](benchmarks.csv) · [Reproduce the tests](check.py) · [Broader synthesis](../2026-12-20-emc-synthesis/README.md)

**Sixteen successes would clear both written GEIS-52 thresholds if the investigators drew both decision groups from the 23 evaluable participants.** That guarantee disappears if selection could include the 24th enrollee. The [2025 abstract, Methods and Results](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) leaves the mapping open. It supports a signal of activity in advanced extraskeletal myxoid chondrosarcoma (EMC). It cannot establish the contribution of nivolumab, an advantage over chemotherapy or the best treatment order.

## What would settle the trial result?

The expansion enrolled 24 people. It reports 23 evaluable, 16/23 free of progression at six months and a six-month progression-free survival (PFS) estimate of 77%. The two partial responses, 18 stable and two progressive cases add to 22. That total alone cannot identify the 22 used for the planned decision. Best response describes what happened at any qualifying assessment.

The [public protocol](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/5d6465dd-b2e6-4a5e-a375-19a0763a4f68/download#page=106) and [registry](https://clinicaltrials.gov/study/NCT03277924) describe an interim requirement of at least 13 successes among 20 and a final requirement of at least 15 among 22. The two decisions both belong to the EMC expansion. They are distinct from the two recruitment periods in the wider trial.

| Assumption about the 16 successes | Fewest among the first 20 | Fewest among the 22 | What follows |
|---|---:|---:|---|
| Same 16 known binary successes, both groups drawn from 23 | 13 | 15 | Even setting every other outcome to failure, both thresholds hold for any ordering. |
| Same 16 known successes, both groups drawn from 24 | 12 | 14 | Both thresholds can be missed together. Put eight non-successes first, followed by all 16 successes. |

These bounds require the same endpoint, follow-up rule and success classification at each decision. They do not identify the actual interim tally or replace the statistical analysis plan. Separately, the [written design](../2026-12-13-emc-response/endpoint/boundary.md) has a 6.69% chance of passing under independent binary outcomes with a true success probability of 50%. This exceeds its stated 5%. Any 15 successes among 22 require at least 13 among the first 20. The design calculation stands independently of what happened in the trial.

### Can 16/23 and 77% coexist?

Yes. The simple fraction is **69.6%**. For example, start 23 people together on the analysis clock. Suppose follow-up ends early for one person, five experience progression or death and follow-up ends early for one more. Sixteen remain observed. The Kaplan–Meier estimate is 17/22 or **77.3%** because the final withdrawal does not lower the curve. The fraction 17/22 in this illustration has no necessary connection to the 22 response classifications.

The workbook joins [earlier event ordering checks](../2026-12-16-emc-context/landmark/README.md) to the [decision population question](../2026-12-17-emc-sunitinib/course/README.md). Assume an ordinary unweighted Kaplan–Meier estimate, no delayed entry, exactly 16 people still observed event-free immediately after six months, seven individual exits, events before censoring for ties, and rounding to the nearest whole percent. Of 128 possible orders of events and withdrawals, 13 yield 77%. Each contains five events and two withdrawals. The orders have no assigned probabilities.

- **Both withdrawals strictly before month six.** With no further information, only 21 people have directly observed binary outcomes from those data, 16 event-free and five events. Any decision group of 22 drawn from the 23 would need a rule or additional information for at least one person. Even counting early withdrawals as failures leaves at least 15 successes among any 22 of those 23.
- **Boundary challenge.** Two compatible orders end in a withdrawal. If the final withdrawal occurs exactly at six months after event-free status is documented, 22 outcomes could be known even though only 16 remain under observation afterward. The 21-person limit then fails. The example above permits this interpretation.
- **Other explanations.** The abstract does not label the estimator or define the 16 as the people remaining under observation. Eight-week imaging permits a week-24 visit before six calendar months. The reported follow-up range of 8–29 months does not identify the date of the last valid tumor assessment. The [protocol, p. 66](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download#page=66) allows continued assessment after treatment stops and censoring at the last assessment in specified circumstances.

**Next test.** Check a public analysis plan, final report or results table for the counts entering each decision, replacements, event-free observations through month six, withdrawals before and exactly at the landmark, and the estimator for 77%. Aggregate counts could resolve this. Keep both published figures and the existing Not major decision for the numerical pairing. No protocol deviation, new error or public correction follows. [Dey et al., p. 8 ref 61](https://doi.org/10.5603/ocp.114539) repeat the pairing without resolving it.

## Why these percentages cannot rank treatments

| Source | What a reader can retain | Limit on comparison |
|---|---|---|
| [Drilon, Tables 4–5 and Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) | 40% PFS from chemotherapy initiation and median 5.2 months. Eight of 32 assessable courses had stable disease lasting at least six months. | The trial rationale [attributes 25% to six-month PFS](../2026-12-18-emc-versions/geis/README.md). Correct the citation to 40%. The study spans 39 courses in 21 people with timing for 29 courses. Patient linkage, risk counts and comparable progression requirements are missing. No evidence that the miscitation set the 50% null. |
| [Italian anthracycline series, Table 2 and Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) | Four partial responses among ten assessed. Keep preoperative observation time. | With 11 common starts, five at risk and two earlier surgical withdrawals, [the lower bound](../2026-12-17-emc-completion/riskset/README.md) is 5/9. Withhold the 50% text figure and roughly 52% plot reading pending dates and risk counts. The bound is conditional. |
| [Trabectedin, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) | All five treated patients reached six months. The two with EMC had PFS times of 13.0 and 7.4 months. | All three supportive-care controls had mesenchymal chondrosarcoma. There is no randomized EMC comparison within this subgroup. |
| [Pazopanib interim report](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062) and [later report](https://pubmed.ncbi.nlm.nih.gov/31331701/) | Interim 65% clinical benefit includes a stability duration criterion. Later objective response was 4/22. | Neither value estimates six-month PFS. Keep versions linked. The [registry](https://clinicaltrials.gov/study/NCT02066285) adds a symptom condition. The content of the [correction](https://pubmed.ncbi.nlm.nih.gov/31579002/) remains unverified. |
| [First combination cohort, Table 1 and Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) | The central estimate of 48% fits the mixed group of 49. All four EMC bars extend past ten months. One partial response was reported. | The difference between 48% and the later 77% cannot measure improvement in EMC. The four bars are a graphical observation. The 46-person response set lacks the EMC denominator. |

The first combination study required recent progression, induction and nivolumab exposure for inclusion in the efficacy analysis. The subsequent EMC expansion allowed an exception to the progression criterion for certain newly metastatic patients. The first cutoff in February 2020 preceded the second accrual window of May 2020 to July 2024. The [prior anti-PD-1 exclusion](../2026-12-14-emc-lung-growth/membership/README.md) argues against re-entry if applied. Version 8 postdates the start of the expansion and version 12 postdates the abstract. No participant key proves independence. Keep the two series separate because the early signal helped select the expansion. Neither the previous antiangiogenic subgroup nor these comparisons isolates a treatment effect.

## Verification and handoff, December 20 UTC

This is a focused AI-only synthesis, without independent human or laboratory verification. It preserves the December 15, 2026 publication cutoff and separate notices. The 13 rows include repeated uses, controls and versions. They are not an inventory of every systemic regimen. Three separate original-source readings covered the historical course series and the two combination cohorts. Independent AI challenge checked the historical median, graph, clocks, enrollment rules, decision bounds and withdrawal timing. It identified the exact-landmark exception now included above. Other rows reuse previously checked results. There were no new screens, grade changes or paper completions.

Run `python -B research/analyses/2026-12-20-emc-landmarks/check.py` at this revision. It resolves 38 existing check IDs through tracker aliases, tests arithmetic including threshold counterexamples, and compares the workbook byte for byte using XlsxWriter 3.2.9. Use `--write` to regenerate. The [tracker](../../emc-review-progress/README.md) and [synthesis findings](../2026-12-20-emc-synthesis/findings.csv) retain 111 Major findings across 85 eligible priority reports.

- The 01:55 UTC run began at `27ad494af3`. Binary and tracker checks passed before the offline queue. Packet 49 had already been reconciled. There were no actionable texts. Among 22 unresolved access gaps, three rank in the first 100. Deduplicated prior routes, then checked [the linked trial and notice](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=31331701,31579002&retmode=json) and Crossref publisher links for [the historical study](https://pubmed.ncbi.nlm.nih.gov/1253108/) and [the fusion report](https://pubmed.ncbi.nlm.nih.gov/28383167/). No distinct public file lead, download or new closure. Resume on a released notice, newly deposited manuscript or public issue scan.
- Through 02:08 UTC, all audit, closure, eligibility, reopening, tier, exclusion and backlog deltas were zero. The empty screening and completion batch routed no tasks. The independent synthesis challenge was additional. Five previous tracker checkpoints recorded 0, 2, 0, 0 and 0 net full audits. They describe coverage changes. No attributable usage data or savings estimate is available.
- Continue synthesis with public final analysis and correction versions, other treatment series and focused ranking coverage. Preserve uncertainty about eligibility, source gaps and reporting. No therapy ranking or submission decision is warranted from these selected comparisons.
