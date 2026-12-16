---
id: DOC-EMC-SEQUENCING-WITNESSES
title: Can the earlier-treatment comparison run in either direction?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test whether the published drug-class comparison determines the direction of a first-line comparison.
scope: Synthetic compatibility checks for the dedicated EMC cohort in ASCO 2025 abstract 11513.
audience: [external reviewers, maintainers]
---

# Both directions are possible in a first-line comparison

**The reported comparison by previous use of drugs targeting the tumor’s blood supply leaves a first-line advantage unresolved.** We held artificial survival histories fixed and changed only who had received other previous treatments. Both the six-month and one-year comparisons reversed.

[Hindi et al., ASCO 2025 abstract 11513](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) report 13 treatment-naïve participants among 24. Among 23 evaluable participants, six had previous antiangiogenic therapy. The [abstract text](https://api.crossref.org/works/10.1200/JCO.2025.43.16_suppl.11513) compares these six with 17 others. The [earlier count check](../../2026-12-15-emc-criteria/expansion/README.md) found that at least four of the 17 must have received some other prior treatment, assuming complete, consistent classification. Earlier use could cover several lines. The published comparison does not directly test first-line use.

## A counterexample with fixed survival times

**All percentages in this table are synthetic.** They illustrate missing information. They cannot estimate anyone's chance of benefit. Suppose 13 of the 23 had no previous treatment. Keep the six previously exposed to antiangiogenic drugs together. Of the other 17, choose four as previously treated with other therapies. Each person keeps their own progression and survival observations and their antiangiogenic exposure group.

| Synthetic choice for those four | Six-month progression-free survival, first line vs later | One-year overall survival, first line vs later |
|---|---:|---:|
| Four with early progression including both early deaths | 100% vs 44% | 100% vs 75% |
| Four followed without progression beyond month six and alive beyond year one | 69% vs 89% | 82% vs 100% |

This comparison uses 13 vs 10. Both directions still reverse with 12 vs 11 if the excluded person was treatment-naïve. The examples were deliberately chosen to demonstrate ambiguity. They give no information on how likely either pattern is. Prior disease severity and choice of therapy could confound any real comparison.

### What was matched?

The [calculation](check.py) assumes ordinary Kaplan–Meier curves from enrollment, the first time estimated survival reaches half or lower and two-sided asymptotic log-rank tests without ties at event times. The abstract does not specify every method. A and B in the code denote prior antiangiogenic exposure and no such exposure. Negative times denote censoring at the absolute value. The histories were constructed entirely from scratch.

| Measure | Synthetic check against the reported value |
|---|---|
| Six-month progression-free survival (PFS) | One censoring, five events and another censoring leave 16 of 23 under observation. Estimated survival is 17/22 or 77.3%. |
| Median PFS | 13.2 months overall. 7 vs 13.2 months by prior exposure, rounding to 7 vs 13. Log-rank p = 0.10905, rounding to 0.11. |
| Overall survival (OS) | 90% at one year, with a linear Greenwood 95% interval of 77–100% after rounding and clipping. Median unreached overall, 28 months vs unreached by prior exposure. Log-rank p = 0.03846, rounding to 0.038. |
| Time followed for OS | Median 18 months, range 8–29. Reversing event and censoring indicators also gives a median follow-up of 18 months. Every PFS observation ends by the corresponding OS observation. |

These choices match only the listed summaries. We did not fit the median PFS confidence limits, accrual dates, visit windows, missing assessment reasons, best response counts, demographic or site information. Relabeling other previous therapy cannot change any statistic calculated solely from the antiangiogenic exposure groups.

## Two checks on uncertainty

**How many deaths could the reported p value reflect?** With 23 starters, ordinary Kaplan–Meier and a linear Greenwood 95% interval, the printed 90% (77–100%) at one year requires two deaths by then. Three would give at most 20/23. A single death producing 90% would give a wider interval. Five possible pairs of numbers at risk just before the two deaths reproduce the printed percentages. Each requires at least three censorings before the second death. These are conditional implications. Actual event counts remain unknown.

The table above uses five deaths in total. A separate example with only **three deaths** also gives the OS medians, follow-up, one-year estimate and interval, with p = 0.03766. Only one exposed participant is still at risk at month 28 in that example. The reported p value cannot tell us how much information remained that late. Other test or interval methods and different analysis sets would affect these checks.

**Could the shortest follow-up be eight months?** Yes for OS in these examples. The [version 8 protocol, pp. 62 and 65–66](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download) permits OS follow-up to last known alive and, in specified circumstances, PFS censoring at an earlier tumor assessment. If 8–29 months meant complete PFS status through month six for everyone, 16 of 23 with no event would give 69.6%, even by Kaplan–Meier. The meaning of the parentheses and the follow-up method are unclear.

The reported median PFS interval of 5.7–20.7 months adds a question. Under the [previous six-month interpretation](../../2026-12-13-emc-response/endpoint/boundary.md), 13 of 128 exit orders leave 16 still observed at six months and give 77% after rounding. Across all 13, the smallest lower 95% pointwise limit at any event through month six is 58.5% by linear Greenwood and 52.4% by log-log Greenwood. Neither falls to 50% by then. A median interval defined by first crossings of those limits cannot start at 5.7 months. A different interval method, a [24-week assessment](../../2026-12-15-emc-criteria/registry/README.md) before 5.7 months, or a different meaning of the count could explain this. No specific reporting error follows.

## Reproduction and decision

[Plan](plan.txt) · [Source receipts](sources.json). The earlier expansion search and [protocol review](../../2026-12-13-emc-response/endpoint/README.md) were reused. This is a conditional check on a public abstract. We lack the original observations. The earlier mixed trial was excluded because the recruitment periods differ. No lung outcomes can be inferred. Run `python -B check.py` offline or add a raw directory containing the two files in the receipts to verify passages with PyMuPDF and cross-check survival calculations with SciPy 1.17 [ecdf](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ecdf.html) and [logrank](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.logrank.html). AI-assisted calculations await independent human review.

Prioritize a three-way breakdown by no previous treatment, prior antiangiogenic treatment and other previous treatment. Counts at risk, events and censoring by six and twelve months, estimator definitions, confidence interval method and the history of the one unevaluable entrant would distinguish explanations. Keep the sequencing analysis exploratory. No change to the clinical letter or treatment recommendations follows.
