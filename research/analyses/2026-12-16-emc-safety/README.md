---
id: DOC-EMC-SAFETY-20261216
title: What do the lung scans show?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check whether published counts and labels support conclusions about lung metastasis, recurrence, safety and treatment.
scope: Sixth interim packet for the systematic review, including linked clinical, secondary, pathology and research material.
audience: [external reviewers, maintainers]
---

# What do the lung scans show?

**Five people with extraskeletal myxoid chondrosarcoma (EMC) were included in a lung surgery study. We cannot confirm that all five had malignant nodules.** The authors say every patient did. In [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7230600/#jcm-09-01209-f002), the sixth person in row four has only a blue dot. Blue denotes a benign nodule. The figure accounts for every lesion in the study. A misplaced dot could explain the difference. No diagram identifies the person's diagnosis.

[22 questions for independent review](priorities.csv) · [Correction table](evidence.csv) · [Original reports](reports.csv) · [Screening](screen/README.md) · [Next steps](handoff.txt)

## What readers can use now

| Original statement | Best-supported interpretation | What remains uncertain and why it matters |
|---|---|---|
| [52.4% of malignant lung nodules had poorly defined edges](nodules/README.md) | Table 2 gives 34/139 malignant (24.5%) and 11/21 benign (52.4%). The mean malignant count across all 71 people is 139/71 or 1.96. Results gives 3.2. | The group was selected for surgery across many sarcoma types. Neither fraction estimates whether a new spot in someone with EMC is cancer. |
| [Four local recurrences within 2–4 years](bleed/README.md) | Section 3.5 of the 13-person study reports four among nine followed and gives 5–19 months. A further recurrence affected someone already counted. | Use four of nine with follow-up. Four outcomes are unreported. Check the operation dates and meaning of “within” before using either interval in prognosis. |
| [All five treated patients had a severe fall in neutrophils](trab/README.md) | Tables 2 and 3 imply both people with EMC were affected if the safety population is the same five. Neutrophils are infection-fighting blood cells. | This preserves a result that checks out. It establishes neither a diagnosis of infection nor a reliable individual risk. |
| [Three EMC entries in early trials](phase/README.md) | The supplement gives two advanced and one localized entry. Across diagnoses the reported 19/214 is 8.9%. Both printed rates fit 200 assessed under a common-denominator assumption. | Repeat entry is possible. Verify the assessment population. There is no linked EMC response or lung measurement here. |
| [A median of 23.7 weeks with an interval of 18.1–20.0](geddis/README.md) | The EU register gives 18.1–28.0 weeks for the same combination arm. The plotted curve supports that limit under one method. A later paper repeats 20.0. | Cite the registry with dates. The primary 24-week comparison stands. One treated person was reclassified as EMC. Individual exposure to both drugs and response remain unknown. |
| [A review reports 1,004 patients underwent lung surgery](lung/README.md) | The study sizes add to 1,004. The operated rows give 940. Even the more inclusive reading leaves at least 56 without surgery. | These mixed series cannot establish that surgery extends survival in EMC. Do not merge them with the separately described EMC operation. |
| [Figure labels in a study of matched treatment](smart/README.md) | Read B as time without progression and C as overall survival using headings, numbers and Results. B's starting risk counts are reversed relative to the groups. | The individual outcomes of three people labeled EMC cannot be recovered from the overall curves. |

[Checking downstream use](margin/README.md) found a citation about the size of nodules that did not repeat the disputed numbers. Another citation remains unresolved. These passages are tracked separately from the claim ledger.

## Distinguish diagnosis, specimen and model

- [Lymph node study](nodes/README.md). The control patient with EMC and lung spread had both markers in the original tumor. No staining result from the lung lesion follows. Verify the manuscript's six controls against the journal version before correcting the count.
- [Spinal cases and pathology](spine/README.md). The chromosome 9 and 15 exchange belongs with TCF12 in the cited molecular evidence. EWSR1 is on chromosome 22. The distinction affects how diagnostic reports are interpreted.
- [Two GENIE studies](partners/README.md). No common denominator up to 450 fits all eight reported fusion-partner percentages. Counting multiple events could reconcile them. The hypothetical solution demonstrates why an error in the rates is unproven. The two studies may include the same NTRK finding.
- [Laboratory model](culture/README.md). The displayed stain and the Results sentence point in opposite directions. A sensitivity check on the image supports the narrower reading. Model identity remains disputed and the animal survival results cannot establish clinical benefit.

## Review status and limits

This [planned extension](plan.txt) follows the [previous handoff](../2026-12-16-emc-diagnosis/handoff.txt), [protocol](../2026-12-16-emc-systematic/protocol.md) and its dated amendments. Follow-up tests prompted by findings are exploratory. The [screen](screen/README.md) adds 401 paired AI readings of records, including 385 available abstracts. Forty-seven disagreements remain open. An additional pass over tables and figures recovered 23 matches missed in main text. That is how we found the five-person lung subset. Screen priority does not establish eligibility.

The 320 new checks concern 63 report keys. Nine keys appeared in the previous five ledgers. In this batch, 117 checks agree, 101 flag conflicts as printed, 64 depend on assumptions, 37 remain unresolved and one verifies a public affiliation correction. Across all six ledgers there are **1,479 checks on 236 report keys**. These are working counts. They mix controls, overlapping studies, external comparators, repeated claims and follow-up on existing issues. The root field links related comparisons. It is provisional and requires reconciliation between packets. These totals cannot estimate an error rate or a number of independent errors. See [report matching and notice checks](additions/README.md).

A useful paper remains feasible around reproducible corrections to specific claims, with separate results for the broader clinical context and research materials. The search, report-level eligibility, full audits, overlap checks, public corrections and independent human adjudication remain incomplete. No manuscript claim has been promoted.

## Reproduce

Keep the six adjacent December 16 directories ending in `emc-systematic`, `emc-tables`, `emc-recurrence`, `emc-survival`, `emc-diagnosis` and `emc-safety`. Run from this directory with Python 3.11 or later, NumPy and SciPy.

1. `python -B replay.py` verifies this batch's calculations, transcriptions, screening and catalogue joins offline. Earlier ledgers have separate replay instructions.
2. `python -B replay.py /path/to/archive` adds available source checks against the keyed files in each section's `raw` directory. See each section's source receipts for URLs and hashes. Install PyMuPDF, lxml, Pillow, openpyxl and Poppler. External originals are excluded from this packet. A fresh download can differ. Some checks rely on manual transcription and code cannot verify clinical interpretation.
3. `python -B workbook.py /path/to/EMC-safety.xlsx` uses XlsxWriter. Start with **Verify first** for 99 blank review questions before opening the AI comparisons. The evidence sheet combines six ledgers. The paired screen shows this batch. Some links require earlier repository folders.
4. `python -B reader.py /path/to/EMC-safety.pdf` uses ReportLab, PyMuPDF and Linux DejaVu fonts to create a one-page summary.
