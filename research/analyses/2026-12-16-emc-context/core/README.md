---
id: DOC-EMC-CABO-GRADES-20261216
title: Checking toxicity grades and duration in the cabozantinib trial
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Establish which reported percentages and follow-up intervals can be reconciled.
scope: O’Sullivan Coyne et al., 54 treated participants with different sarcomas and one reported EMC response.
audience: [external reviewers, maintainers]
---

# Three figures for the same high blood pressure event

**The abstract gives 7.4%, the Results give 11.1%, and Table 3 gives nine patients among 54, or 16.7%.** The abstract also gives 16.7% for neutropenia, a low count of a type of white blood cell. The corresponding table row gives four patients, or 7.4%. These are trial-wide figures. Only the authors can verify the underlying records or whether different analyses were intended.

## What to check in the original report

Compare [the abstract on p. 279](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/PMC8776602.2.pdf#page=1) with [Adverse events and Table 3 on p. 284](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/PMC8776602.2.pdf#page=6). Table 3 counts patients by their worst grade for each event at least possibly related to study drugs. The denominator is 54. There are 55 enrolled and one never started. A person may contribute to several different rows.

| Event and severity | Abstract | Results | Counts in grades 2, 3, 4 | Percentage from the indicated grades |
|---|---:|---:|---:|---:|
| High blood pressure, grades 3–4 | 7.4% | 9 patients, 11.1% for grade 3 | 21, 9, 0 | 9/54 = **16.7%** |
| Decreased neutrophils, grades 3–4 | 16.7% | 4 patients, 7.4% for grade 3 | 7, 4, 0 | 4/54 = **7.4%** |
| Hand–foot syndrome, grades 2–4 | — | 14 patients, 29.5% | 11, 3, 0 | 14/54 = **25.9%** |

- Neither of the first two events has grade 4 cases in the table. Moving from grade 3 to grades 3–4 cannot explain the reversal. Thromboembolism also has four patients across grades 3–4. The paper reports both grade 4 events, one thromboembolism and one elevated lipase.
- No whole-number denominator up to 55 makes nine patients round to 11.1% or 14 to 29.5%. The same page correctly gives 14/54 as 25.9% for a separate dose reduction outcome. The other five common grade 2–4 percentages differ from their calculations by less than 0.1 percentage point, consistent with rounding or truncation.
- Both the [author manuscript](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.1/PMC8776602.1.xml) and [journal version](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/) give the same counts for all 30 adverse event rows. A separate extraction from the PDF column positions agrees with both XML tables. This validates our reading of one report. It cannot establish which values were intended.

## What the supplement actually adds for EMC

[Supplementary Figure S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/ccr-21-2480_supps2.pdf) codes grade 2 or higher hypertension in red. All 54 bars were checked. The 30 red bars agree with 21 + 9 in the table. The first bar shares the printed label of the sole ongoing extraskeletal myxoid chondrosarcoma (EMC) responder in [Figure 1A and C](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/279fig1.jpg) and [Figure 2C](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/PMC8776602.2.pdf#page=5). It is red. **This supports grade 2 or higher hypertension for that participant. It cannot establish severe hypertension, its timing, causation or any relationship to response.** S2 cannot confirm the grade 3 subset. [S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/ccr-21-2480_supps3.pdf) shows grouped biomarkers without a patient key.

The [registry](https://clinicaltrials.gov/study/NCT01755195?tab=results) lists 43, 13 and 29 affected people, respectively, in its other adverse events section. This lacks the table's grade and attribution breakdown. Regulatory seriousness and clinical severity measure different things. The Methods on p. 280 name CTCAE version 4.03. [Protocol §7.2](https://cdn.clinicaltrials.gov/large-docs/95/NCT01755195/Prot_SAP_002.pdf#page=46) describes a 2018 reporting transition from version 4.0 to 5.0. Reporting and publication analysis could differ. The registry figures cannot decide the arithmetic question.

## Can we time the response on the chest scans?

The authors report two years of observation of lung nodules before treatment, partial response after ten cycles, improvement in chest disease after 98 cycles and ongoing treatment after 99 at the October 2020 cutoff. Figure 2C shows disease in both lung tissue and the lining around the lungs. There are no separate measured lung changes or paired sizes to estimate previous growth. The original [lung review](../../2026-12-13-emc-lung-outcomes/lung/README.md) and [previous treatment check](../../2026-12-16-emc-sequence/switches/README.md) still stand.

| Record | Observed or reported | What prevents a duration claim |
|---|---|---|
| Figure 1A and Results | 99 cycles, still on study | Time on treatment includes time before response. |
| [S1B](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/ccr-21-2480_supps1.pdf) and S2 | Both first bars measure about 98 cycles with a separate ongoing arrow. Five control bars in each match 75, 54, 33, 24 and 20 cycles in Figure 1A. | Possible snapshots or plotting choices. Figure 1C itself stops at 80 with an arrow. An arrow gives no event date. |
| Table 2 and Methods, pp. 281 and 283 | Median response duration 16 months, range 4–78. Kaplan–Meier estimation. | The maximum has no diagnosis label. Whether or how an ongoing response entered the range is unknown. |
| Figure 1B | Last visible horizontal segment around months 72–75 | This curve for all 54 concerns progression or death from treatment start. It does not identify the final individual, censoring date or full follow-up. Even 78 months exceeds the visible end. |
| [Registry versions and protocols](../history/README.md) | The 86-month, three-day interval already appeared during active follow-up. | The field covers the response assessment window. Neither version reports individual duration. |

**Stress test.** If the reported cycle 10 response and cycle 98 image were exactly at their nominal end dates, the separation would be 88 × 28 = 2,464 days. The corresponding gap to cycle 99 is 2,492 days. Even 78.5 months of 31 days each is shorter. These calculations assume that the reported range covers the same scans and that the response observation continued through cycle 98 or 99. Neither assumption is established. The scans need not have fallen exactly on those boundaries. The later protocols allow longer intervals between assessments and start the response clock at first meeting criteria. An earlier analysis, different censoring or a different definition of the reported range could matter. Only actual assessment dates, analysis populations and censoring rules could settle this. No demonstrated duration error follows.

**Other EMC participants.** The 17 diagnosis counts in Table 1 sum to 55, including three EMC. We cannot tell from that table which diagnosis belonged to the nonstarter. There were at least two and at most three treated EMC participants. Only the responder is labeled EMC among the 21 who completed six or more cycles. Any other treated EMC participant therefore completed fewer than six cycles if the plot and classifications are complete. Stopping early can have many causes. Neither progression nor a response category can be assigned to those individuals.

## Reproduction

[Plan and amendment](../plan.txt) · [Receipts](sources.json) · [Grades](grades.csv) · [S2 bars in printed order](s2_rows.txt). Blanks in grade columns are read as zero. Run `python -B check.py` or give the raw directory as its argument for source checks. Raw mode uses [bars.py](bars.py) for the two axes, three color thresholds and late survival plot coordinates. For S2 the input is the embedded 1762 × 2473 image. Three adjacent columns and four thresholds yield identical readings. The legend, common row label and lung versus pleural descriptions were read visually by AI. Two independent extractions of the same report are not independent human review. [Citation tracing](../safetycite/README.md) and [other reports](../cabotrail/README.md) describe the public search and its gaps.
