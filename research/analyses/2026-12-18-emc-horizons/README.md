---
id: DOC-EMC-HORIZONS-20261218
title: What happened by five years in EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile treatment comparisons, recurrence timing, lung outcomes and diagnostic claims.
scope: Packet 29 of the systematic review, through amendment 3. Public evidence and AI review only.
audience: [external reviewers, maintainers]
---

# What happened by five years in EMC?

**The conclusion of [ESTRO MO-0147](https://user-swndwmf.cld.bz/ESTRO-2022-Abstract-Book/136/) points in the opposite direction to its primary results.** In this 78-patient retrospective study, five-year local recurrence-free survival was **86% after radiation plus surgery and 68% after surgery alone**. The abstract concludes that combined therapy was associated with lower recurrence-free survival. [Figure 1a and the adjusted hazard ratio](radiation/README.md) support the higher survival estimate. Death from any cause also counts as an event. The difference of 18 percentage points cannot be interpreted as 18 fewer local recurrences per 100 patients attributable to radiation.

The [human review list](priorities.csv) places the direction, the pathology denominator and the adjusted disease-free survival test first. The source gives 18 extensive pathological responses and 54.5%. There were 45 combined-treatment patients. Eighteen of 45 is 40%. The printed percentage fits 18 of 33, potentially an evaluable subset. The size of that subset and the intended wording both require verification. No public correction was established.

## What the comparison supports

| Claim or question | Best-supported reading | What still matters for the reader |
|---|---|---|
| [2025 review graphic](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) gives 30–50% local recurrence by five years | In [Meis-Kindblom](https://pubmed.ncbi.nlm.nih.gov/10366145/) 40 of 83 recurred during observation. The abstract reports survival at five years. | The review text cites this study for an untimed range. Verify the [original pages](geis/README.md) before assigning a time-specific risk. |
| [Mayo case table](geis/README.md) records three recurrences | Two by five years and one at eight years. At the second event 17 patients remained at risk. The article excluded local recurrence from its survival analysis. | Neither the crude fraction nor the review's illustrative competing-risk calculation can be transferred to the 117-case series. |
| [Two Japanese reports](japan/README.md) describe lung disease after surgery | Age, site and treatment suggest the same first patient. One report describes no further enlargement of nodules after chemotherapy. The other reports no evidence of metastasis at a different time. | No linked scans or lesion measurements. Do not count two responses or infer complete lung clearance. |
| [Alliance A091401](alliance/README.md) tested immunotherapy | One EMC assignment per arm, with treatment initiation established on the combination arm. The later expansion included three other diagnoses. | The mixed six-month percentage cannot establish the numerator or an EMC benefit. The initial appendices remain missing. |
| [Gunma cohort](cyto/README.md) included eight EMC cases | The residual histology group contains 70 people with eight nodal events. From zero to eight of those events could belong to the EMC patients. | No EMC nodal rate can be extracted. In the separate aspiration series, an individual discrepancy cannot be assigned to the binary false-negative count. |
| [Two case reports](cases/README.md) include a foot caption and a prior cohort total | Read fourth metatarsal in Gala. Mohroo repeats 87 while the site distribution sums to 86 as in the earlier Drilon table. | The latter adds another affected report, with one shared discrepancy group. The reason for the earlier mismatch remains unknown. |
| [Okayama case](okayama/README.md) and [two pathology papers](path/README.md) report rearrangements and marker results | The cited 15q partner is printed at q21 in reference 12. A different patient's 17q band varies by figure and text. Four bibliography discrepancies affect retrieval. | No reclassification of either patient. The staining threshold ambiguity belongs to the research stream. |
| [Turkish and Brazilian cases](turk/README.md) discuss proliferation and prognostic factors | In the Turkish plate the hemorrhage panel is B. Panel İ shows S-100. A prior mitotic analysis exists despite the authors' search experience. | Do not extrapolate one patient's prognosis from that comparison. The Brazilian paper received three additional checks without a second completion. |

## What changed since packet 28

[Eleven new full AI audits](transitions.csv) include ten Tier 1 and one Tier 2. Eight were pending and three partial. One separate report received targeted credit. Four meeting reports now have documented access barriers. No exclusions. Five existing records moved to Tier 1, three from Tier 3, the aspiration cohort from Tier 2 and one unassigned Japanese report. None had already been counted as fully audited. Four contextual additions entered Tier 3. The focused pool remains 558 with 495 citation counts. Sixty-three lack counts, so the ranking remains provisional.

- [178 additional comparisons](evidence.csv) on 27 reports comprise 77 compatible, 29 conditional, 49 unresolved and 23 conflicting entries. Eleven conflicts concern mixed context or external indexing and one concerns research scoring. Neither category enters the clinical flag totals.
- **Eight more flagged records.** Six supply ten new primary or secondary discrepancy groups. One additional record repeats the existing Drilon group. One earlier Mayo group now qualifies through eligibility, with two checks retained under one size issue. No public correction, merged root or reversal of a previous clinical flag was identified. All are AI flags awaiting human verification.
- [Discovery log](additions/discovery.csv) links 196 observations to existing keys and adds [four candidates](additions/records.csv). Sources include a PubMed recurrence query, focused forward links to the 1999 study, French, Spanish, Portuguese and Turkish variants and two cited book editions. Crossref title probes reviewed ten returns per language, retaining four French and two Spanish leads including a sinus tumor of uncertain origin. The Turkish Crossref returns were unrelated title noise. Failed queries supply no negative evidence. See [receipts](geis/sources.json), [input hashes](screen/roster.csv) and [paired readings](screen/votes.csv). Newer versions require separate checks. The original cutoff remains 15 December 2026.
- [166 independent challenges](challenge.csv) include all 115 routed tasks and 51 additional checks, including report coverage, the earlier Mayo flags and risk-based checks. The first competing-risk reading removed a censor a month too early. Replaying all event times gave 19 people at risk at month 23. All single deletions still give a 9 cm median. Both corrections to the independent reading are preserved. The index byline difference was moved out of the primary stream. The low-cost screening shortcut remains suspended.
- The [run log](run.csv) records 11 net completions and backlog 6,326 to 6,319 by the historical full-or-excluded definition. This includes targeted records. Five successive checkpoint gains including this one are 14, 12, 13, 5 and 11, mean 11 versus the earlier 27.2. Case mix, coverage and policy differ. No measured usage or financial saving is available.

## Verification and handoff

Run `python -B replay.py` here to test the packet. An optional cache-root argument verifies public source bytes and reruns discovery. `python -B workbook.py review.xlsx` builds the reviewer workbook. Use [component coverage](geis/coverage.csv), the component folders above and the [progress tracker](../../emc-review-progress/README.md) alongside the [protocol](../2026-12-16-emc-systematic/protocol.md). The prior Mayo rows remain in the [diagnosis packet](../2026-12-16-emc-diagnosis/eleven/mayo.csv).

**Next** compare actual radiotherapy passages in [PMID 39099398](https://pubmed.ncbi.nlm.nih.gov/39099398/) and any linked definitive report with MO-0147. Record even an absence of propagation only after checking the full passage. Verify which endpoint and denominators travel with the comparison. Seek an institutional copy of the 1999 pp 636–650 or the 1987 Japanese p 182 on a new route. Keep unresolved results separate and refresh the multilingual searches at synthesis.
