---
id: DOC-EMC-INTERVALS-20261217
title: EMC evidence on recurrence, response and diagnosis
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Verify clinical, secondary and molecular results and preserve disagreements and null checks.
scope: Twenty-second dated packet. Public evidence through the original cutoff. AI review only.
audience: [external reviewers, maintainers]
---

# EMC evidence on recurrence, response and diagnosis

**Use four responses among 22 evaluable patients for the published pazopanib result.** A later review gives 18% in its table, consistent with the original trial. Its graph appears closer to 19%, and its adverse-event table omits details available in the trial abstract. The [review comparison](drug/README.md) distinguishes a correct table entry from an unresolved plot and a reporting gap. None of these comparisons measures lung lesions separately.

## What to verify first

| Public claim | Best-supported reading | Open question and consequence |
|---|---|---|
| [TrObs](series/README.md) gives 46% progression-free at six months overall and 92%, 84% and 50% by best response. | The three strata permit at most 160 failures even including everyone outside them. At least 196 are needed under ordinary nested Kaplan–Meier assumptions. | The published labels cannot all stand together. Seek original output. These pooled rates cannot predict individual EMC response. |
| [TrObs subtype supplement](series/README.md) has one explicitly labeled EMC, later three. | The later subset reports two stable and one progressive. Both reports concern the same study. | Preserve the different labels and avoid summing the counts. Other chondrosarcomas cannot be relabeled by arithmetic. |
| [Italian surgical series](origin/README.md) reports 55% local recurrence-free survival for women at ten years. | A two-event example gives 55.56%. Truncation can reproduce the labels. | The rounding rule matters. The separate age interval issue persists. No replacement subgroup estimate. |
| [Molecular study](markers/README.md) labels a column as standard errors. | All 26 cells use the mean divided by the square root of seven. | Check raw dispersion and downstream use. No demonstrated change to the underlying differential-expression analysis. |
| [Case appendix](markers/README.md) assigns two fusion partners to different case numbers from the text. | The metastatic thigh case maps to NR4A2 in the clinical description. | Confirm specimen identifiers before linking outcome to partner. |
| [Pulmonary surgery](growth/README.md) and [systemic therapy](sites/README.md) reviews combine outcomes. | One review changes the survival endpoints. Another comparison uses an angiosarcoma row under a different histology. | Check individual data transfers. Mixed results cannot be presented as EMC treatment effects. |
| [Radiotherapy and imaging](radiation/README.md) include a pelvic EMC plan and local recurrence follow-up. | Registration and dose labels need checking. | Preserve simulated, observed and clinical outcomes separately. |

See [all new checks](evidence.csv), [the report list](reports.csv), [independent AI challenges](challenge.csv) and [human verification questions](priorities.csv). Different comparisons can describe one root problem. No public correction is inferred from internal inconsistencies. These findings merit a structured verification paper. They do not estimate an error frequency.

## Progress and pilot

The [previous checkpoint](../2026-12-17-emc-reconciliation/README.md) had 221 complete AI audits, 50 exclusions and 6,038 open records. The [current tracker](../../emc-review-progress/README.md) has **262 complete AI audits**, 54 exclusions, 5,763 pending, 267 partial and two inaccessible. A total of 316 of 6,348 known candidates are resolved for tracking, with 6,032 still open. The number eligible remains unknown. No independent human review has been recorded.

[Transitions](transitions.csv) include 26 completions from partial and 15 from pending. Four exclusions concern published content only. Eight papers moved from pending to partial. Twenty partial reports received checks and remain open. One completed meeting report gained another comparison. [Discovery](additions/README.md) added 39 new candidates from 86 links, all with [paired metadata review](screen/README.md). New checks total 319 across 66 reports, including 72 primary, 67 secondary, 173 mixed-context and seven downstream. The [run log](run.csv) describes an interrupted efficiency trial. The 41 completions exceed the earlier five-run mean of 27.2 but came after rework and additional strong-reader batches. The lower-cost screening route is suspended. No cost comparison is possible.

See the [plan](plan.txt), [protocol and amendments](../2026-12-16-emc-systematic/protocol.md), [decision ledger](../../emc-review-progress/audits.csv) and [handoff](handoff.txt). Keep the original 15 December cutoff. A [second reader](challenge.csv) supplies AI observations, including limits on what could be verified. Pending sources and differences require human verification.

Run `python -B replay.py` in this directory. Optionally pass a receipt root containing one raw directory per section to verify downloaded originals. Keep public sources outside Git. Run `python -B workbook.py /path/to/EMC-intervals.xlsx` with XlsxWriter for cumulative checks and blank reviewer fields. The tracker records current decisions independently of the frozen packet.
