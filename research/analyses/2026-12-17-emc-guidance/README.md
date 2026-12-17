---
id: DOC-EMC-GUIDANCE-20261217
title: How trial design, patient counts and treatment labels change the EMC evidence
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Extend the systematic review with primary checks, contrary evidence and traceable corrections.
scope: Public reports through 15 December 2026 and later discovery under the two dated amendments.
audience: [external reviewers, maintainers]
---

# How trial design, patient counts and treatment labels change the EMC evidence

[Progress tracker](../../emc-review-progress/README.md) · [Claim comparisons](evidence.csv) · [Report links](reports.csv) · [Independent review questions](priorities.csv) · [Next work](handoff.txt)

## What matters for interpretation

| Source | Public evidence and consequence |
|---|---|
| [R1507 trial and clinical review](overview/README.md) | The planned smaller cohorts had 88.3% power under the printed assumptions, compared with 94.5% stated. The registry shows zero confirmed responses among 11 with EMC. Separately, 23 of 67 patients received surgery plus radiation in an Italian series. That is 34%, compared with 18% in the review. Treatment frequency alone cannot establish benefit. |
| [Lung metastases and drug exposure](dosecheck/README.md) | The original abstract supports lung spread in nine of ten patients. A later report says all ten. This small series cannot estimate individual risk. A historical remission after repeat surgery does not erase the earlier recurrence. |
| [Combination treatment and mixed reviews](toxicities/README.md) | One molecularly supported EMC patient had stable disease as best response over 19 months of pazopanib treatment and progression during two months on combination. No isolated lung measurement. Among four patients benefiting across diagnoses, three appear ongoing in the body versus four in the abstract. The survival estimator needs dates. In another review two regorafenib durations in weeks became months. Those estimates concern other disease evidence. |
| [Immunotherapy](immunoreview/README.md) | A supplemental row confirms progression on pembrolizumab in a patient with lung and soft tissue disease. Which site progressed remains unknown. A pediatric series has one probable EMC case. Reproduced curves and sensitivity to model coding limit the case for a statistical correction. |
| [Clinical guidance](ukguide/README.md) | The cited consensus uses NR4A3 and the UK adaptation prints NR3A3. A subsequent report explicitly used the chemotherapy characterization when describing a treatment decision under suspected EMC. The final diagnosis was synovial sarcoma. No demonstrated effect of the gene typo. |
| [Lung prediction models](huvalidation/README.md) | Two earlier versions document 122 plus 32 patients and reproduce all 26 histology cells in a later table totaling 154. It is unclear whether the 122-person model included the three EMC cases. The plotted validation score of 0.867 reproduces the interval attached to 0.894 under the stated reconstruction assumptions. |
| [Diagnosis and sequencing](morphology/README.md) | Recovered Agaram supplement. In another study the printed counts 6, 3 and 24 match unique genes in primary, lung and pelvis. Counting exact changes instead gives 6, 4 and 26. The diagnosis and treatment rows include evidence against overinterpreting an isolated marker or a drug label. |

## Accounting for the work

The [previous checkpoint](../2026-12-17-emc-outcomes/README.md) had 103 complete public-report audits. Another 32 reached that level, including 11 previously partial, 18 previously pending and three new. This includes two preprints and a registry record. It does not represent 32 independent cohorts. Two previously completed reports received additional checks. [Screening](screen/README.md) covered 450 new records and one restored title, including 33 disagreements retained as uncertain. All 5,424 keys have paired AI readings. The original 2,930 records and cutoff are unchanged.

**170 of 5,424 records resolved (3.13%)** comprises 135 full AI audits and 35 exclusions. The rest include 4,960 pending, 292 partial and two inaccessible. An unknown number still need a full audit. No independent human verification has been recorded. Full coverage means all applicable EMC components in the available report were reviewed, including unresolved claims. It does not certify the results.

363 new comparisons on 45 keys bring the ledger to 4,800 checks across 440 records. This batch contains 103 compatible, 130 conditional, 43 unresolved, 86 conflicts as printed and one public authorship correction with parent relevance pending. None of those counts measures distinct errors. Keep shared root issues together, including the repeated Starzer observation and the earlier apatinib safety analysis. Retain contrary evidence and version links. Do not promote provisional findings to manuscript conclusions.

## Reproduction

See [plan](plan.txt), [protocol and amendments](../2026-12-16-emc-systematic/) and [intake](additions/README.md). From this directory run `python -B replay.py` for offline checks or `python -B replay.py /archive` for frozen sources at `/archive/section/raw`. Each section records public links, retrieval details and limits. Raw articles and patient data are excluded. Independent verification requires reopening the sources.

Run `python -B catalogue.py --write` to rebuild the crosswalk and evidence ledger. Refresh and check the tracker from the repository root before generating `python -B workbook.py /path/to/EMC-guidance.xlsx` from this folder. Use Python 3.12 with NumPy, SciPy, Pillow, lxml, python-docx, openpyxl, XlsxWriter and Poppler. See section scripts for further dependencies.
