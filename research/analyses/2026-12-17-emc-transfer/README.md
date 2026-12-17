---
id: DOC-EMC-TRANSFER-20261217
title: How many people with EMC responded to sunitinib?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check treatment counts, diagnoses, linked reports and review progress.
scope: Clinical, secondary and pathology streams under the 15 December 2026 cutoff and both December 16 amendments.
audience: [external reviewers, maintainers]
---

# How many people with EMC responded to sunitinib?

**Six of ten had partial responses.** The [original series](https://pubmed.ncbi.nlm.nih.gov/24703573/) also reports two stable and two progressive cases. A [later paper](https://pubmed.ncbi.nlm.nih.gov/27764830/) describes an initial two responses followed by eight more patients, six responding and two stable. Adding the numbers would give eight responses and lose both progressions. Use the original totals. Check the typeset wording before attributing the discrepancy to the final version. The series does not establish an individual chance of benefit or a lung response rate.

[Comparison table](evidence.csv) · [Reports](reports.csv) · [Independent review questions](priorities.csv) · [Tracker](../../emc-review-progress/README.md) · [Handoff](handoff.txt)

## Comparisons that matter for interpretation

| Evidence | What to use | What stays open |
|---|---|---|
| [Treatment sources](meeting/README.md) | Keep the conference's treatment discussion separate from a nearby series of 147 people with extraskeletal osteosarcoma. | The earlier two sunitinib patients may overlap the ten. Avoid pooling. |
| [Primary pathology](wang/README.md) | The Wang case reports both absent and local necrosis. Two editions of one meeting abstract give 35 marker positives overall against 19 + 14 by grade. | Neither discrepancy has a unique resolution. The two editions give one counting issue. |
| [Lung outcomes](pulmonary/README.md) | A review of mixed primary pulmonary tumors contains 46 patient rows. A report summarized as eight months stable includes intervening progression. | These are not estimates for patients with EMC metastatic to lung. |
| [Immunotherapy](mixed/README.md) | In a cohort of 90, a safety table splits patients into 15 and 76. Figure 1D and percentages support 15 and 75. | One myxoid chondrosarcoma appears in two plots. Its exact subtype and response remain unclear. |
| [Treatment denominators](ews/README.md) | A 58.6% mixed-sarcoma figure can be reproduced by adding 50 stable cases to 25 responses among 128. Objective responses alone give 19.5%. | Do not transfer either figure to EMC or infer the authors' calculation. |
| [Gene names and radiation](leg/README.md) | NR4A3 is the supported symbol. Two papers share the spelling NRA3. Separate the radiation plan from delivered treatment. | Citation cannot establish copying. A display unit problem does not show a dosing error. |
| [Drug identity](ifos/README.md) | The earlier internal screening lead misread cyclophosphamide as ifosfamide. The article has the right drug. | No established EMC response in the case. |
| [Pulmonary diagnosis](canon/README.md) | Two cited titles specify extraskeletal myxoid disease. A public slide-access correction concerns the viewing route. | Do not reclassify the index patient or imply confirmation of a clinical error. |

## Screening versus full audits

[Paired reading](screen/README.md) adds 167 original candidates and 133 later records. The original screen moves from 2,403 to 2,570 of 2,930. [New leads](additions/discovery.csv) comprise 136 new records, 19 additional identifiers on existing records and 11 existing matches. These include mixed cohorts, notices and contextual sources. Recheck the earliest publication dates of 2026 discoveries at the cutoff before synthesis. Do not infer eligibility from year or a database match.

The [backlog comparison](backlog/README.md) tracks ten older articles with substantive checks. The initial 236 partial records are still open. The previous total of 265 partial records changes by 23 new partial records and two completions to 286. A separate meeting report closes directly. Two other records are excluded after reviewing their content. Full AI audits rise from 14 to 17 and exclusions from one to three. Hence **20 of 3,383 known records resolved** at this checkpoint, up from 15 of 3,247. This measures dispositions. The eligible total and remaining effort cannot yet be estimated from this percentage.

[The 197 comparisons](evidence.csv) across 29 records include 61 compatible, 62 conditional, 31 unresolved, 42 conflicting as printed and one linked public notice about access. Three reports already had checks. That brings the total to 2,230 comparisons on 306 records. Prior work on a report is retained. Rows can share an issue, cite another study or concern a different disease. Human verification is pending throughout. No error frequency, pooled treatment comparison or manuscript conclusion follows.

## Reproduction

Use Python 3.11 or later. From this folder run `python -B replay.py` for offline checks. Use `python -B replay.py /path/to/archive` for the original receipts stored outside Git under each section's name then `raw/` then the key in the section manifest. Use Poppler, PyMuPDF, lxml, Pillow, NumPy, SciPy and the dependencies in the individual scripts. An HTTP success alone is insufficient. Challenge pages and failed retrievals do not establish the contents of an article. Inspect the PDFs and imagery independently.

Run `python -B workbook.py /path/to/EMC-transfer.xlsx` with XlsxWriter to combine nine packets and prepare the blank human review log. The [tracker](../../emc-review-progress/README.md) has separate rebuild and verification commands. Source availability and some metadata can change.
