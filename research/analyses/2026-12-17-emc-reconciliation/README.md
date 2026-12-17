---
id: DOC-EMC-RECONCILIATION-20261217
title: EMC survival, tumor response and diagnostic claims
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Compare reporting with original sources and document what changes for patients and readers.
scope: Dated AI audits of clinical, secondary and laboratory literature with linked comparator reports. Human review pending.
audience: [external reviewers, maintainers]
---

# EMC survival, tumor response and diagnostic claims

**Do not quote 47 months as the typical survival after surgery for localized EMC.** The original [2014 meeting abstract](https://web.archive.org/web/20220322162826/https://ascopubs.org/doi/abs/10.1200/jco.2014.32.15_suppl.10589) says this was median overall survival in a series of 69 people. It also reports 88% alive at five years and 82% at ten years. A median is the first point where survival falls to half. If both percentages describe the intended curve, that point must come after ten years or still be unobserved. The source does not establish a replacement value. We have now confirmed the wording in the archived journal abstract. This strengthens [one earlier finding](../2026-12-17-emc-comparisons/README.md). It adds no new patient group.

[All 328 comparisons](evidence.csv) · [22 questions for independent readers](priorities.csv) · [45 report links](reports.csv) · [Status changes](transitions.csv) · [Review progress](../../emc-review-progress/README.md) · [Next work](handoff.txt)

## What the evidence changes

| Source and claim | Best-supported interpretation | What remains open and why it matters |
|---|---|---|
| [Paioli, Results](resection/README.md) gives 20 lung recurrences and three partial responses among 13 treated for metastatic disease. | Preserve the separate numbers. The abstract does not specify which tumors shrank. | The sites, drugs, evaluability and overlap with a later study are unresolved. Neither 3/20 nor 3/13 is a lung response rate. |
| [Terao, cases and Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13005408/) describes an operation on the hand after a negative scan. | Residual EMC was found on pathology. Clear margins were achieved, with no recurrence reported through 64 months. | One case cannot tell us how often a scan misses residual disease. The [mixed studies](resection/README.md) use different margin and imaging definitions. |
| [Pulmonary surgery review](lungsites/README.md) infers almost three quarters had no decrease from a 26% response rate. | The cited mixed trial reports 60 responses among 227 in one arm. Smaller reductions can miss the threshold for a response. | Neither the amount of shrinkage in the remaining 167 nor a preoperative lung subgroup is given by that calculation. Do not apply this to EMC lung nodules. |
| [EMC model paper](pathset/README.md) places EGFR and MET on chromosome 8. A [later review](https://pubmed.ncbi.nlm.nih.gov/37686615/) suggests that different fusions could help predict lung spread. | Both genes map to chromosome 7. The model comparison used only two people, sampled at different stages. Only one history documents lung metastasis. | The figure and original segment assignments need independent review. The comparison cannot establish a predictor or a patient treatment effect. No evidence here that the later review repeated the chromosome error. |
| [Diagnostic series](https://doi.org/10.1038/bjc.2017.4) lists 14 positive tests and 13 plus three fusion transcript entries for suspected EMC. | The test totals and the transcript table each have coherent arithmetic within their own columns. | Check specimen identifiers and units before assuming 16 different people or changing 14. The test populations differ. |
| [Diagnostic comparisons](urology/README.md) describe complete absence of keratin in EMC. [A pulmonary differential](lungsites/README.md) uses negative S100 in excluding EMC. | Later molecularly supported cases include keratin staining. Some cellular EMC cases lack S100 staining. | These examples qualify blanket rules. They cannot determine the diagnosis of a new patient or estimate marker sensitivity. |
| [Mixed trial](trialcut/README.md) lists 35 all-cause deaths across eight groups. | The survival estimates and later medians together require at least 81 deaths under ordinary fixed-entry survival analysis, or 79 with wider rounding. A separate FDA analysis of one group documents a shorter window for the safety count. | Keep registry safety counts apart from long-term survival. The registry windows still require verification. This establishes neither a safety omission nor a death count for EMC. |
| [Systemic treatment reports](meds/README.md) include a 22.6-month median in eight people with other chondrosarcoma subtypes. | Four early events would bring the curve to half by about eight months. A censored observation could change the result. | The table and figure have different endpoint labels. Event indicators and timing must be verified. Do not assign either estimate to EMC. |
| [Russian review](falx/README.md) assigns 44% recurrence to radiation alone in a mixed skull-base comparison. | The underlying series reports 44% for surgery alone, 19% for radiation alone and 9% for both. The adjacent citation addresses mortality. | Check the original language, case overlap and endpoints. These observational estimates cannot establish a treatment advantage in EMC. |

The [trial analysis](trialcut/README.md) also tests a competing explanation for the mortality difference. The published FDA safety table counts seven deaths in 62 during treatment and up to 30 days after the last dose. A survival plot shows 30 events in 59 of those patients. The group had epithelioid sarcoma. Dates and follow-up rules can vary. The registry's eight deaths in that group therefore cannot simply be read as the total deaths at the survival analysis date. This qualification supersedes any interpretation of the earlier difference as proof of incomplete safety reporting.

## What was completed

Compared with the [prior checkpoint](../2026-12-17-emc-comparisons/README.md), the [tracker](../../emc-review-progress/progress.csv) moved from **238 of 5,890** records resolved (4.04%) to **271 of 6,309** (4.30%). This measures disposition of the current search inventory, including contextual sources. It cannot measure the fraction of all eligible EMC papers audited. The inventory is growing.

| Status | Earlier | Current | Change |
|---|---:|---:|---:|
| Fully audited by AI | 190 | 221 | +31 |
| Excluded with reasons | 48 | 50 | +2 |
| Partial | 297 | 287 | −10 |
| Pending | 5,353 | 5,749 | +396 |
| Inaccessible | 2 | 2 | 0 |

Seventeen partial reports reached full coverage. Thirteen previously pending and one new report also reached it. Seven entered partial review. Three previously full records received additional checks without counting them again. Two meeting abstracts with no specific EMC content remain linked to the trial as contextual exclusions. The 31 additions comprise five [surgery](resection/README.md), six [treatment](meds/README.md), five [pulmonary](lungsites/README.md), four [pathology and model](pathset/README.md), four [cranial](falx/README.md) and seven [pelvic and urinary](urology/README.md) reports. Secondary comparisons can qualify without providing new EMC patients. The [French thesis and case report](urology/README.md) may describe the same person. Both remain partial. Two Rashed reports are also linked provisionally.

The [604 discovery links](additions/README.md) yielded 419 new records, 184 prior matches and one alias. The [screening log](screen/README.md) records 838 AI votes, including 28 pairs based on titles alone. All 419 remain visible. A negative screen alone never closes a record. Verify dates against the 15 December 2026 cutoff, especially later print years, and refresh multilingual and citation searches at synthesis.

Across the review, 523 records now have 5,737 checks. The 328 added here include 115 compatible comparisons, 104 conditional readings, 55 unresolved items and 54 conflicts as printed. These are checks across mixed settings, with repeat tests of the same issues. They cannot count independent errors or estimate frequency. Study links and root keys preserve related findings. No public notice or publisher determination resolving the leading survival inconsistency was established.

## Decision and reproduction

A systematic paper remains worthwhile. The original survival wording and documented downstream changes justify independent verification. The endpoint and diagnostic counterexamples show why a review needs both corrections and findings that survive challenge. Keep the synthesis open until the unresolved papers, alternate diagnoses, original tables, versions, shared patients and independent human decisions have been addressed. The [priorities](priorities.csv) are proposed checks. No human verification is recorded here.

Follow the [dated protocol and amendments](../2026-12-16-emc-systematic/protocol.md), [run plan](plan.txt) and individual section plans. Six additional AI agents worked on separate source packets with one coordinator. The two screeners per batch share model limitations. Further retrieval was targeted. Source receipts in each directory give public URLs and file digests. Third-party source files are kept outside the repository.

Run `python -B replay.py` here for the offline checks. With source bytes stored by section and receipt key in `SECTION/raw/`, pass the parent of those section directories to `python -B replay.py /path/to/archive` for the additional source tests. URLs may change. This mode includes PDF and optical text comparisons. For a rebuild run `python -B catalogue.py --write` here, refresh and verify the tracker from the repository root per its instructions, then use `python -B workbook.py /path/to/EMC-reconciliation.xlsx` here. The checks use Python 3.12 with SciPy, NumPy, lxml, python-docx, Pillow, openpyxl, XlsxWriter, Poppler and Tesseract with English data. The workbooks link to the public report or analysis directory, with separate blank fields for human review.
