---
id: DOC-EMC-LOCAL-20261217
title: What do the published numbers tell us about local control and survival?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Compare patient groups, surgical margins, recurrence and treatment claims against the public reports.
scope: Seven complete AI audits, selected comparisons in nine reports and one inaccessible commentary. Human verification is pending.
audience: [external reviewers, maintainers]
---

# What do the published numbers tell us about local control and survival?

**The clearest new survival issue is in Bishop.** If median disease-specific survival after relapse were 57 months, the survival curve would already have fallen to half by then. The same passage reports 75% at 60 months and 51% at 120 months. Those numbers cannot describe that median on the same curve. The 57 months may summarize observed durations. We cannot determine the correct median from this report. The ten-year local control comparison survives the audit.

## Which numbers should readers use?

These are proposed interpretations of the public evidence. No public correction was established for the discrepancies below. Most clinically important is the distinction between control of one site and control of the disease overall.

| Printed statement or use | Evidence and proposed reading | What remains open and why it matters |
|---|---|---|
| [Bishop](bishop/README.md), Outcomes After Relapse, 57 months | Preserve the reported time-specific percentages with the endpoint and the small relapse group of 15. Withhold a median on the evidence above. | Check the authors’ definition and individual observation times before using this in prognosis. |
| [Bishop](bishop/checks.csv), ten-year local control | 100% with combined treatment and 63% with surgery alone is the published descriptive comparison. The groups were 33 and eight. | Later reporting of 31 combined cases needs correction. Allocation was observational. This comparison cannot determine the benefit of adding radiation for an individual. |
| [Fice](fice/README.md), eight of nine free of disease after surgery and radiation | Table 2 gives eight alive without disease among ten with any radiation flag. Restricting to surgery plus radiation gives seven among nine. Setting aside the two radiation flags for metastases leaves seven among seven. Both survival curves and intervals reproduce. | The table cannot reconstruct the reported combination. These alternative counts are cross-checks. None supplies a substitute primary-site recurrence-free probability. |
| [Positive margins](record/README.md), 25% to 41.6% recurrence | Direct local counts are 3/12 in Drilon and 5/12 in Chiusole. The cited US abstract instead reports 25 relapses across 60 people, also printed as 41.6%. | A matching US subgroup remains possible. Keep both later uses under one question. These small cohorts do not bound patient risk. |
| [Chiusole](record/checks.csv), four metastatic events after surgery with negative margins | Results and abstract give 15.4% and Table 2 gives 15.2%. Four divided by 26 agrees with the prose. | Use 4/26. Do not substitute local recurrence or combine overlapping events. |
| [US primary cases](record/README.md), 12 locoregional events at 30.0% | Twelve among 44 would be 27.3%. Forty is the only integer denominator consistent with 30.0% out of at most 44. | Check surgical eligibility and missing observations. Do not invent four exclusions. |
| [Omote](record/README.md), lung control and 15 months without progression | Lung control is described on pazopanib. Pelvic enlargement was treated by month nine. The dated salvage radiation is 17 months after surgery versus seven in Discussion. | Need formal progression rules, dates and fields. No measured lung shrinkage or corrected duration established. |
| [Takagawa](brachy/README.md), first dose expressed as 13.0% | Table 1 gives 13.0 Gy. The figure reference supports a dose unit. The three treated sites were outside the lungs. | Check the original treatment plan. No pulmonary response can be assigned to these procedures. |
| [Drilon](drilon/README.md), measured tumor sizes | If the same size definition applied, 68 known in 86 would leave at least 55 known in the subset of 73. The table gives 53. | Verify any extra analysis exclusions. The recurrence comparisons by size depend on who entered. |
| [Italian series](paioli/README.md), 47 months median survival | Indexed 2014 text also gives five-year survival of 88%. These cannot both describe the same survival curve. A later relapse diagram allows several patient counts. | Verify the printed conference page before assigning the inconsistency to the authors. Avoid pooling overlapping reports or quoting a general distant relapse rate over 80%. |
| [Aigner](lenz/README.md), two collagen II positive specimens | Table 2 and text agree on two, but identify the second as 11 and 12 respectively. Four S100 zeros in the table differ from five in prose. | Check specimen labels and counting rules before linking markers to morphology. |

The [complete comparison ledger](evidence.csv) preserves the printed claim, locator, arithmetic, status, reader guidance and root for every check, including those that agree. [Linked records](reports.csv) distinguish earlier checks from new ones. The [independent review questions](priorities.csv) identify what a human reviewer should check first.

## How much work moved?

| Measure | [Previous](../2026-12-17-emc-eribulin/README.md) | Current |
|---|---:|---:|
| Known records with paired AI metadata readings | 3,552 | 3,675 |
| Pending | 3,201 | 3,316 |
| Partial | 300 | 300 |
| Fully audited by AI | 38 | 45 |
| Inaccessible | 1 | 2 |
| Excluded | 12 | 12 |
| Reports with checks | 347 | 354 |
| Checks | 2,926 | 3,157 |
| Documented human verification | 0 | 0 |

**Seven reports finished AI audit.** Five were already partial, namely Drilon, Bishop, Fice, Takagawa and [Jo and Demicco](lenz/README.md). Two went from pending through full audit, the [Xia and Omote cases](record/coverage.csv). Five other reports moved from pending to partial. The inaccessible Italian author reflection stays open. Of 300 partial records, 34 have established eligibility and 266 still require a scope decision. A full audit records coverage of the available report including unresolved claims. It does not certify the paper or imply human verification.

The [tracker](../../emc-review-progress/README.md) counts 45 complete audits plus 12 exclusions as 57 resolved records among 3,675 known (1.55%). There are 3,618 open records. The denominator includes uncertain leads, contextual work and distinct versions. It cannot tell us how many papers will qualify. The 231 new checks in 16 reports consist of 77 compatible, 95 conditional, 34 unresolved and 25 conflicting as printed. These include linked checks. Neither independent error counts nor an error frequency follow.

## Evidence and next decisions

The [plan](plan.txt) follows the [systematic protocol](../2026-12-16-emc-systematic/protocol.md), both scope amendments and the 15 December 2026 cutoff. [Discovery](additions/README.md) added 123 candidates. [Paired readings](screen/README.md) found 11 differences between AI readers. All have explicit routes. Every new record remains open. Recheck uncertain dates and newly available publications separately at synthesis. No private correspondence was used.

A patient-facing synthesis should preserve the onset of recurrence, time after relapse, control of the original site and response at a distant site as separate outcomes. Before estimating how often results change, finish the candidate decisions, resolve overlaps, verify high-impact comparisons independently and refresh all language searches. The [handoff](handoff.txt) prioritizes the next full reports and the evidence needed to resolve each open question.

From this directory run `python -B replay.py` for offline checks or `python -B replay.py /archive` with the archived original files under each section's raw directory by key. [Section ledgers](reports.csv) and each sources.json identify public inputs. Use Python 3.12, lxml, Pillow, Poppler and the workbook dependencies openpyxl and XlsxWriter. Rebuild the cumulative evidence workbook with `python -B workbook.py /tmp/EMC-local.xlsx`. The tracker uses its own [documented commands](../../emc-review-progress/README.md). Raw files are outside the repository. Hash checks and arithmetic do not replace independent visual and clinical review.
