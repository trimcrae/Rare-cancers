---
id: DOC-EMC-REGISTRY-20261217
title: What does the evidence show about survival, lung disease and radiation in EMC?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Resolve six report audits and distinguish overall survival, time without progression and recorded recurrence.
scope: Dated evidence and analysis covering clinical, secondary and research claims. Independent human verification is pending.
audience: [external reviewers, maintainers]
---

# What does the evidence show about survival, lung disease and radiation in EMC?

**A shorter observed survival in a small comparison does not establish that trabectedin extended life in EMC.** A [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) calls overall survival with supportive care “significantly shorter.” The [original table](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) shows that none of the three people receiving supportive care had EMC. Both participants with EMC received the drug. The other six participants had mesenchymal chondrosarcoma, a different cancer.

[Evidence and reader guidance](evidence.csv) · [Questions for independent verification](priorities.csv) · [Report counts and original links](reports.csv) · [Progress](../../emc-review-progress/README.md) · [Handoff](handoff.txt)

### Two different survival questions

The mixed subgroup had five treated patients and three receiving supportive care. [Reanalysis](italian/README.md) preserves every recorded censoring time. The reported medians check out. The ordinary two-sided log-rank test gives P = 0.138 for overall survival (26.4 versus 6.4 months) and P = 0.017 for time without progression (12.5 versus 1.0 months). The source reports no subgroup test establishing a statistically significant overall survival difference. A separate AI reading checked all eight printed observations and reproduced both results. The [broader trial update](https://pmc.ncbi.nlm.nih.gov/articles/PMC5553952/) reports P = 0.296 for overall survival in the larger mixed comparison.

Retain the shorter median as a description. The word “significantly” might indicate magnitude informally. Ask for the specified statistical comparison before describing a statistically established survival difference. No subgroup treatment effect for EMC can be estimated from this comparison.

### Other decisions for the correction table

| Claim or question | What the public evidence supports | Limit and next test |
|---|---|---|
| [Japanese registry](jseries/README.md) of 171 people | 27 of 29 with distant spread at presentation had lung involvement. The report does not identify separate lung responses. The supplementary odds ratios can be reproduced under one plausible aggregate model. | Verify the actual model and event times. A paper cited for trunk recurrence excluded local recurrence from its analysis. This affects that reference, leaving other evidence to assess separately. |
| [Did the surgical margin imbalance explain the recurrence fractions?](margins/README.md) | Two of 24 irradiated people versus 14 of 110 others had local recurrence. Standardizing the recorded fractions to the same overall margin distribution leaves the irradiated fraction lower across all 45 possible splits of those 16 events. | One additional hypothetical recurrence could reverse the finding. Counts ignore differing observation times and treatment selection. The confidence interval for the unadjusted hazard ratio spans 0.11–2.25. No efficacy conclusion. The guideline comparison still needs the full subgroup evidence. |
| [Stability without drugs](ankle/README.md) | The cited prolonged stability occurred on pazopanib with local radiation. Two other patients had slowly growing lung nodules while free of pulmonary symptoms. | Distinguish scans from symptoms. Indolent untreated disease remains possible. This extends the earlier check on the chemotherapy claim in the same passage. |
| [Case evidence for combined treatments](italian/README.md) | A striking measured reduction was in a gluteal mass. The original article itself claimed synergy between radiation and trabectedin. | Reverse the earlier suggestion that a later article introduced the stronger statement. Repetition does not show that the combination was responsible or quantify lung benefit. |
| [Pulmonary differential](lungmass/README.md) and [diagnostic names](edges/README.md) | Some genetically supported EMCs stained negative for S100. Four selected cases described in [the ankle audit](ankle/README.md) expressed keratin and EMA. INSM1 stained 28 of 31 EMCs and 11 of 187 comparison tumors. | Avoid excluding EMC by one stain. No individual misdiagnosis is inferred. Two disease-free labels in a separate pulmonary myxoid sarcoma review cannot enter EMC outcome counts. |
| [Six tumor profiles](chugh/README.md) | A printed 20-plus years since diagnosis conflicts with one case history if the same clock is intended. Another row reports two months of pazopanib across dates 14 months apart. The table's median of ten years follows from its displayed values. | Verify dates, interruptions and specimen origin. The supplement also reverses two chromosome labels. Recheck the comparison population and variance assumptions before using the RET result. |
| [Hip imaging](joint/README.md) | The cited table covers 19 people. Twelve is the male count. One variant also has discordant imaging descriptions between table and figure. | Distinguish a single image from an overall assessment. Preserve the direction of the reported pattern and verify its statistical method. |
| [Eribulin](eribulin/README.md) | Both reports describe one surveillance study. The EMC response is stable disease. The 8.0 months refer to time to treatment failure. All 35 subgroup response records reconcile. | A separate time-to-treatment-failure total is short by one if the supplement is exhaustive. Verify the missing category. No specific error in the EMC row follows. |

### Where the review stands

The [working plan](plan.txt) began with earlier partial records. The dated protocol and both amendments continue to apply. [Discovery](additions/discovery.csv) added 66 candidates, seven aliases and four links to known records. All additions remain separate from the frozen search. The six newly indexed 2026 dates precede the December 15 cutoff in available metadata. Recheck earliest publication at synthesis.

Two AI readers have now [screened](screen/README.md) every one of the original 2,930 candidates, up from 2,734. Across sources, 299 new pairs brought the total to 3,491 of 3,491, including title-only records. This milestone does not determine how many reports are eligible. There were 19 new split readings with individual follow-up routes. Newly discovered candidates will reopen the queue.

Full AI audits rose from 25 to 31. Five came from partial reports and one was previously untouched. The new full audits are the registry, the ankle case, Filannino, Davis, the hip case and Chen's secondary differential. Three new exclusions bring the total to nine. Ten other previously pending records received checks, leaving 295 partial, 3,156 pending and zero entire reports classified as inaccessible. The missing virtual slide remains an access gap within a partial audit. **40 of 3,491 known records have an AI disposition (1.15%)**, up from 31 of 3,425 (0.91%). Independent human verification remains pending throughout.

The [231 new comparisons](evidence.csv) on 20 records comprise 64 compatible, 99 conditional, 39 unresolved and 29 conflicting as printed. Cumulative totals are 2,675 comparisons across 333 records. Repeated tests, secondary uses, issues outside confirmed EMC and hypotheses must remain separate. These counts yield no rate of error. The review still warrants continued work given the treatment and diagnostic implications. Hold manuscript conclusions until coverage, source adjudication and human checks permit.

### Reproduction

Use Python 3.11 or later with NumPy, SciPy, lxml, PyMuPDF, Pillow, openpyxl, XlsxWriter and Poppler. From this directory run `python -B replay.py`. Add a directory argument for archived public source checks. Each receipt file sits below the section name then `raw/` and the source key. Raw documents are outside Git. For the complete earlier XML expansion also run `python -B edges/check.py /archive/edges/raw /earlier/bodies/raw`. Check figures and conditional assumptions independently. The earlier source logs record download locations and failures.

Run `python -B workbook.py /path/to/EMC-registry.xlsx` to combine eleven evidence packets with the verification questions. Follow the [tracker workflow](../../emc-review-progress/README.md) to refresh the cumulative progress workbook.
