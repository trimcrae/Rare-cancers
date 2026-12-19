---
id: DOC-EMC-RESPONSE-ATTRIBUTION-20261219
title: Does the MRI association predict first recorded spread after surgery?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Test what can be inferred about later spread, mortality, molecular subgroups and duration of treatment response.
scope: Packet 56. Six existing Tier 1 records through 15 December 2026.
audience: [maintainers, external reviewers]
---

# Does the MRI association predict first recorded spread after surgery?

**The published summaries leave the direction of that association open.** The study reports a relationship with metastatic disease overall. Some patients already had evidence of spread before surgery. An imaging feature associated with spread at any time could give a different result if the question is who will develop it later.

[Nine comparisons](evidence.csv) · [Independent challenges](challenge.csv) · [Coverage](coverage.csv) · [Access decisions](decisions.csv) · [Impact](impact.csv) · [Tracker](../../emc-review-progress/README.md)

## Test the distinction with the published counts

[Ashburner and colleagues](https://doi.org/10.1007/s00256-025-05050-w) report 44 patients. In [Table 2](https://link.springer.com/article/10.1007/s00256-025-05050-w/tables/2), rows 1–4 have preoperative nodal spread and rows 5–7 have preoperative lung disease. Five rows record postoperative lung detections. Two of the five, rows 3 and 4, already showed nodal spread. Rows 8–10 have their first listed distant or nodal detection at 128, 14 and 61 months after surgery. Blank cells cannot confirm negative staging.

[Table 3](https://link.springer.com/article/10.1007/s00256-025-05050-w/tables/3) reports 6 solid and 28 other enhancement patterns, with P = .035. Use the [prior reconstruction](../2026-12-14-emc-nagoya/toronto/README.md) of 4/6 vs 6/28 with metastases as **one hypothetical table**. This puts all ten affected patients among the 34 with contrast. Keep every margin fixed. Assume that the 27 without recorded preoperative spread underwent surgery. Vary only how many of the three first postoperative detections had solid enhancement.

| Solid among the three | First recorded postoperative spread, solid | Other enhancement |
|---:|---:|---:|
| 0 | 0/2 | 3/25 |
| 1 | 1/3 | 2/24 |
| 2 | 2/4 | 1/23 |
| 3 | 3/5 | 0/22 |

All four allocations leave room for two nonsolid nodal cases as illustrated in [Figure 6](https://link.springer.com/article/10.1007/s00256-025-05050-w/figures/6) and [Figure 8](https://link.springer.com/article/10.1007/s00256-025-05050-w/figures/8). [Figure 2](https://link.springer.com/article/10.1007/s00256-025-05050-w/figures/2) refers to 42 operated patients. If one or both unoperated patients were among the 27, only 26 or 25 would contribute. No dates of censoring or individual links to surgery and contrast are available here. The examples cannot estimate a risk, a hazard or a useful surveillance interval.

An uncorrected likelihood-ratio test on 4/6 vs 6/28 gives P = .034706. A hypothetical restriction excluding one affected and one unaffected solid case yields 3/4 vs 6/28 and P = .035330. Both round to the printed value. Two-sided Fisher tests give .047749 and .057230. Neither the actual cells nor the procedure can be identified by matching a rounded P value. These tests leave the published overall association plausible.

## What survives the other comparisons

| Report and claim | Supported reading | Clinical limit |
|---|---|---|
| [Kandoussi](https://pubmed.ncbi.nlm.nih.gov/39256245/), 14 patients with metastasis entries, six with persistent metastatic disease and eight deaths | [Table 1](https://link.springer.com/article/10.1007/s00256-024-04800-6/tables/1) has 14 Yes and 14 No among 28 with follow-up. Even assigning all six persistent cases to Yes leaves zero through eight deaths possible in that group. [Table 2](https://link.springer.com/article/10.1007/s00256-024-04800-6/tables/2) counts both abdominal cases as invasive, including case 4 without follow-up if the cases align. | The equality 6 + 8 = 14 cannot link deaths to metastases. Eight or nine of ten site-table invasions would have follow-up. The abstract counts eleven. No reliable outcome contrast follows. |
| [Qin](https://pubmed.ncbi.nlm.nih.gov/41644428/), 7 local recurrences and 2 distant events among 14 followed | The Chinese and English abstracts give 15 of 16 with NR4A3 rearrangement on FISH and 14 classic tumors. At least six local recurrences involve FISH-positive tumors, at least five involve classic tumors and at least four involve both. | All distant events could be in either subtype. A named fusion is confirmed by sequencing in four. Their individual outcomes remain unknown. |
| [Rubinger](https://pubmed.ncbi.nlm.nih.gov/7606973/), qualitative response on interferon | The [Figure 2 caption](https://web.archive.org/web/20240418214208id_/https://www.sciencedirect.com/science/article/abs/pii/S0012369216386305) supports 16 months of treatment. [Drilon](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) and [Han](https://pmc.ncbi.nlm.nih.gov/articles/PMC3029822/) describe one partial response. [Jiang, Table 1 row 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5059262/) may refer to the same patient. | A film at month 28 could precede progression at month 29 even under a shared clock. Row linkage, clock origin, stable duration and indication remain unverified. Retain the original description of pulmonary metastasis. |
| [Galitskiy](https://doi.org/10.1016/j.annonc.2025.08.310), profiling and immune treatment | The [JSMO programme, PDF p. 82](https://site2.convention.co.jp/jsmo2025/program/jsmo2025_program_Day1.pdf) confirms P35-1 and the presenter. The [earlier registry extraction](../../data/emc-clinical-registry.json) attributes 15 pembrolizumab cycles and near-complete response to a sponsor abstract. | Cycles describe exposure. The poster and sponsor abstract remain unverified. No measurable lung response, duration, formal response class, mTOR treatment or assay benefit can be inferred. |
| [Tsang and Nguyen](https://pubmed.ncbi.nlm.nih.gov/3861047/), metastatic EMC in the title | The abstract describes a retroperitoneal aspiration and three cell appearances. The [correct July–August issue](https://archive.org/metadata/sim_acta-cytologica_july-august-1985_29_4) is restricted. | The sample description cannot confirm a modern disease assignment, origin or metastatic timeline. |

## Reproduce and reopen

Run `python -B research/analyses/2026-12-19-emc-response-attribution/replay.py` for the calculations and public manifest checks. A local source cache root as the optional argument also verifies [39 existing source versions](versions.csv), stored responses and original table cells. The program enumerates compatible allocations without constructing patient histories.

[45 distinct new routes](sources.json) produced 42 stored responses and three request failures. These include a service timeout inside an HTTP 200 response and archived pages that predate the meeting. One storage pause before a request was resolved. The two archived Springer pages are previews. The programme and three sponsor index captures yielded no poster. Earlier archive, publisher and repository evidence contributed to each separate decision. No new full text was verified.

[Run record](run.csv) · Six independently checked access closures. Six partial reports, including one previously inaccessible poster with a new attribution check. Tsang and Galitskiy retain pending eligibility. Nine new comparisons and 45 previous checks used. No new Major finding or full audit. AI judgments, with no external confirmation implied. Next compare the rare variants at ranks 277 and 312 and sites at ranks 199 and 278.
