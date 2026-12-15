---
id: DOC-EMC-POLLACK-PLOTS
title: Can the Pollack plots establish an overall result for EMC?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Audit the group labels and assess the proposed sixth response.
scope: All bars in Figure A, Table 1 and the diagnosis panels of supplementary Figure 4.
audience: [external reviewers, maintainers]
---

# The diagnosis counts differ between the table and chart

**Stable disease is still plausible for the person with EMC. Keep it out of the five verified trial groups.** [Pollack, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7489365/) counts 37 people given doxorubicin and pembrolizumab. One stopped before the first follow-up scan. The [waterfall chart in Figure A](https://pmc-oa-opendata.s3.amazonaws.com/PMC7489365.1/jamaoncol-e203689-g001.jpg) contains the expected 36 bars, but its color groups cannot be obtained simply by removing one person from Table 1.

| Diagnosis group | Table 1 | Bars by color |
|---|---:|---:|
| Undifferentiated pleomorphic sarcoma | 3 | 3 |
| Dedifferentiated liposarcoma | 4 | 4 |
| Leiomyosarcoma | 11 | 9 |
| All other subtypes | 19 | 20 |
| Total | 37 | 36 |

These [bar assignments](bars.csv) use the legend printed on the chart. If there is one bar per evaluable person, changing at least one category is necessary. Omitting one person with leiomyosarcoma then moving one bar to Other would fit. If the missing person were in Other, two shifts would fit. The latter includes the possibility that the person with EMC lacked a scan. This is a sensitivity check of the **waterfall alone**. We do not know which, if any, bars changed groups. A difference in grouping or a coloring mistake could explain the discrepancy.

## What about the five chondrosarcoma curves?

The [supplement, page 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC7489365.1/jamaoncol-e203689-s002.pdf#page=7) has four rows covering selected diagnoses. It omits most diagnoses in Other and has no key for the three chondrosarcoma subtypes. The three visible trajectories for undifferentiated pleomorphic sarcoma and four for dedifferentiated liposarcoma are compatible with the counts above. Overlap in the leiomyosarcoma panel makes exact counting uncertain. A color discrepancy for a trajectory in the first row was noted [previously](../../2026-12-13-emc-validation/adjudication/README.md).

The bottom panel again shows five separate brown lines at two mid-panel positions, agreeing with the earlier twelve-position check. Brown means stable disease. If each is a different Table 1 chondrosarcoma, all five including EMC were stable. The discrepancy in Figure A does not prove this panel is wrong. It removes a potential independent check on the composition of Other. The report names one conventional case with a 26% reduction and says three chondrosarcomas regressed. The person with EMC could be among either the three with regression or the two without it. A reduction in selected lesions can coexist with stable disease. No one can assign the example CT or a lung outcome to EMC from these data.

The [protocol, section 2.4](https://pmc-oa-opendata.s3.amazonaws.com/PMC7489365.1/jamaoncol-e203689-s001.pdf) allowed continued therapy pending confirmation of progression. Chart length cannot establish progression-free time. The [external record check](../companion/README.md) addresses the separate claim of complete responses. It does not use the chart totals to overturn Table 1's exhaustive response counts.

## Verification

[Plan](plan.txt) · [Sources](sources.json). Run `python -B check.py` for counts and minimum category changes. With `../raw`, verify source hashes, passages and JPEG bar colors. In the 3,892 by 1,450 image we detect spans six pixels above and four below the zero axis, then sample three adjacent interior rows at three horizontal positions to avoid black outlines on very short bars. An initial single edge sample mislabeled bar 16. All three interior samples agree with each other on each bar. The supplement check repeats two published cross-sections. The article XML and figures were accessible. No publisher PDF was independently checked for this analysis. PubMed and Crossref showed no linked correction. The next decisive check is an explicit mapping of the five curves or a published best overall response by subtype. This is an AI audit of an already disputed record.
