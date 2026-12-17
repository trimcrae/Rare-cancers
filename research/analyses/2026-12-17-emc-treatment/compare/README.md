---
id: DOC-EMC-TREATMENT-COMPARE-20261217
title: Testing the reported wound risks and treatment-free interval in sarcoma radiotherapy series
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Separate internally checkable clinical counts from uncertain subgroup claims
scope: Mixed preoperative treatment series and one pulmonary case
audience: [external reviewers, maintainers]
---

# What a patient can take from these papers

**The overall wound complication count holds up. Some subgroup estimates do not.** Two reports each include two people described as having EMC. Neither supplies enough individual information here to estimate their lung response or the risk of surgery for EMC. Keep these findings with mixed sarcomas. A third report involving treatment of three lung nodules lacks confirmation of the exact sarcoma type.

These are partial AI assessments awaiting independent human review. No public correction was established by the targeted Crossref update searches. Check the final typeset versions against the public manuscripts before attributing discrepancies. The original review cutoff stands. This extension followed the localized comparison after encountering it in the metastatic report. Preserve the earlier [reuse](../../2026-12-17-emc-eribulin/reuse/checks.csv) and [foot](../../2026-12-17-emc-eribulin/foot/checks.csv) rows. Count related discrepancies once pending adjudication.

## Checking a trial's own data

In the [HYPORT-STS manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC9817485/), Figure 1 separates 157 screened, 37 excluded and 120 treated. The 117 completing 120 days and the 119 retained for sarcoma-specific analysis answer different questions. Three patients died without a prior major wound complication and one diagnosis changed to melanoma. [NCT03819985](https://clinicaltrials.gov/study/NCT03819985) gives 122 actual enrollees. The difference from 120 remains unexplained. The [later follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC11695168/) explicitly links its 119 to the earlier trial. Do not pool the reports.

The major wound counts in Results and Table 2 agree at 37 of 120. Kaplan–Meier estimation starts at surgery. If the three deaths before day 120 were censored, the overall estimate is bounded by 37/120 and 37/117. Deaths on days 39, 49 and 76 preserve earlier observation time. The reported 31% is plausible. Table 4 separately accounts for 115 assessed for late toxicity.

For a subgroup with n initially at risk, d first events and c censors before the horizon, the ordinary unweighted Kaplan–Meier event risk lies between d/n and d/(n−c). Moving a censor before an event reduces the risk set for that event, increasing the estimated risk. We allowed all three censors to fall anywhere, including before all events, and accepted both endpoints of the rounding interval of half a percentage point. The actual event median of 37 days further restricts possible orders. Ignoring that constraint favors agreement. This is a necessary condition only, with complete entry at surgery and follow-up as reported.

| Table 3 comparison | Published 120-day risks | Test against 37 events |
|---|---|---|
| Age ≤60 and >60 | 38% among 61 and 35% among 59 | Across all possible allocations of three censors the integer bounds require 43 events. Even moving all deaths ahead of events cannot explain these entries with 37. |
| Upper extremity, lower extremity and trunk | 5%, 35%, 41% | The text gives 1, 28 and 8 events. Even 28/78 before censor adjustment gives 35.90%. Only 1, 27 and 9 pass the bounds for all three percentages together with 37 events. These are hypothetical counts. |
| Remaining 13 comparisons | See check.py and Table 3 | Each passes this necessary test separately. Exact event order, log-rank P values and joint consistency remain open. |

The location row also illustrates a reason to check the original output. Truncation could explain the lower-extremity percentage on its own. It would leave 8/22 in the trunk group needing all three early censors to approach 42%. A different rounding convention cannot plausibly account for the age gap alone. Keep the broad finding of fewer upper-extremity events. The P value and exact risks need verification. The analysis makes no change to the trial's reported overall count. It supplies no evidence of ten missing patients despite Table 1 prior surgery categories summing to 110. Table 3 and the Table 1 footnote support 69 without and 51 with prior surgery. See [checks](checks.csv) for the remaining discrepancies.

## Time without systemic treatment

In [Arifin et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13158947/), the [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/41579133/) and manuscript abstract both give a larger median primary size than Table 1. Results clarify that the four adjuvant recipients began by three months. Figure 1D plots time without systemic therapy. The text associates 15 months with those without planned adjuvant therapy. The graph crosses halfway at approximately 15.2 months, so the median itself looks reasonable.

The group behind the graph needs checking. On the retrieved D raster the 0–4 year axis spans x=183 to 1186 and 100% to zero spans y=114 to 722. The first step near month 3.3 falls about 34 pixels. Allowing two pixels each way on each reading gives at most 38/604, smaller than a single event among 15. A censor before that step only increases the minimum drop. Ten distinct steps and nine censor marks fit a starting population of 19 under ordinary Kaplan–Meier assumptions. At one coincident step and tick the reconstruction allows the tick first. Event risks use the displayed plateaus as a sensitivity check, without asserting the underlying records. The four early drug starts are also hard to reconcile with simply plotting all treatment starts. Planned therapy may differ from therapy received. Event definitions, time origin, risk counts and handling of adjuvant treatment are necessary before applying this median.

Figure 1A–C heights support the main two-year percentages. Example risk sets in the script reproduce rounded estimates with approximate log-log Greenwood intervals. The B lower limit of 9.49% is close to the threshold for printing 10% and reconstructed histories are nonunique. For pain relief the exact normal quantile matters at the Wilson rounding boundary. The [2024 meeting report](https://doi.org/10.1016/j.ijrobp.2024.07.952) is a likely overlapping version. The underlying meeting data and regression appendices remain unavailable.

## Pulmonary report and sources

The [Nakamura case](https://pmc.ncbi.nlm.nih.gov/articles/PMC7709054/) retains its mucinous label. See [Japanese search ledger](japan.csv) for all 59 National Diet Library hits including 28 candidate records and retained aliases. The query in receipt jpnd and related PubMed and OpenAlex searches sought alternate terminology and site linkage. No positive linkage emerged. Different site descriptions and a mesenchymal case used as a reference cannot settle this diagnosis. Dose comparisons in Figures 1–3 concern treatment planning. [Passages](passages.csv) separates downstream uses from bibliography matches.

## Recheck

Run `python -B check.py` here for the arithmetic, CSV and bounds checks. Supply the directory of matching receipt keys as an argument for source hashes, manuscript cells, registry and plotted pixel checks with Pillow. [Receipts](sources.json) include URLs, acquisition metadata and failures. Several attachment and PDF requests returned preparation pages. Neither these nor missing supplement listings establish absence of supplemental results. Raw documents stay outside the repository. [Coverage](coverage.csv) lists open work. Next obtain the HYPORT supplemental analysis and published trial tables, independently reproduce age and site counts and check whether the metastatic analysis describes the Figure 1D risk set in its final appendix.
