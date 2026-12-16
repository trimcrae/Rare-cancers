---
id: DOC-EMC-RECURRENCE-20261216
title: What the surgery and survival records support
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Give readers proposed corrections and verifiable exceptions across EMC clinical, molecular and secondary literature.
scope: Follow-up of the 16 December table review, paired screening of the remaining explicit table matches and linked checks.
audience: [external reviewers, maintainers]
---

# What the surgery and survival records support

**Start with the drug units and the survival calculations.** The first is a direct contradiction in a report about people with extraskeletal myxoid chondrosarcoma (EMC). The second is a reproducible explanation for a potentially misleading prognosis estimate. Both warrant independent review. No treatment choice or patient-specific prognosis follows from these checks.

[Source comparisons](evidence.csv) · [Questions for an independent reader](priorities.csv) · [Report links](reports.csv) · [Screening decisions](screen/decisions.csv) · [Handoff](handoff.txt)

## What readers can use now

| Claim to check | Best-supported reading | Why it matters and what remains open |
|---|---|---|
| [Sunitinib, abstract p. 1 and second case p. 3](lung/README.md) | The same increase appears in milligrams and grams per day. The quantities differ by a factor of 1,000. The publisher and archived versions preserve the discrepancy. | Withhold the gram entry from any dosing summary. The printed conflict establishes neither actual administration nor harm. No public repair identified in the checks performed. |
| [Metastasis at diagnosis in a 12-person survival study](prognosis/README.md) | The paper gives a 95% range of 1.71 to infinity for a relative hazard of 5.28. Reconstructing the stated model gives about 0.54 to 710. A value of one means equal hazards and is inside the reconstructed range. | The study remains inconclusive for this predictor, consistent with its own p-value. Five observed deaths leave enormous uncertainty. These are conditional calculations. The original analysis files are unavailable. |
| [Positive surgical margins in the same study](prognosis/verified.txt) | The same method gives about 1.40 to 1,914 in place of 4.06 to infinity. Repeating a conversion already made by the statistical package reproduces **all four** published limits. | This association still passes the study's statistical threshold. Its size is very uncertain. Treat both intervals as one possible processing problem. No causal inference about surgery. |
| [Which subtype was sequenced?](identity/README.md) | A report uses both extraskeletal myxoid and extraskeletal mesenchymal for one case. The shared key, figure and EWSR1–NR4A3 result favor myxoid. | Count one case. Twelve alteration rows cannot supply twelve tumors. Distant spread is marked, with no organ or date specified. Tissue identity remains unverified. |
| [Disease control after genomic profiling](genomics/README.md) | Four partial responses and four stable cases among 11 assessed give 72.7% under the usual definition. The paper gives 81.8%. The three EMC patients on pazopanib had one partial response and two stable results. | The discrepancy concerns the mixed group. An unreported response definition could matter. No evidence for a lung-specific response from that table. |
| [Mixed cohort mortality](margins/README.md) | Among 219 people, 86 died. Sixty deaths were attributed to the index cancer, 19 to other causes and seven had unknown cause. | Even classifying all seven as cancer deaths gives 67. Preserve the overall survival endpoint. The pooled category cannot supply an EMC-specific death count. |

## Three different outcomes after surgery

A scan disagreeing with pathology can be an accurately reported clinical observation. These examples should survive a review of publication errors.

* [Ahn, Figure 4](ultrasound/README.md) shows suspected residual tumor on two MRI assessments. The next operation found scar. There was one patient. Separately, the mixed data imply 25 positive dynamic scans among 32 (78.1%), while the text gives 22 beside that percentage.
* [Hand surgery, case 1](hand/README.md) describes no mass visible after excision. Wider surgery found residual EMC. The report records no later local recurrence over 64 months.
* [Park, Table 3 case 4](ultrasound/README.md) records a confirmed local recurrence with a 12-month interval. Ultrasound identified a nonpalpable lesion. The exact scan date and how much sooner detection occurred than with scheduled MRI remain unknown.

[Diffusion MRI](diffusion/README.md) leaves residual disease versus recurrence unresolved for two EMC observations. A later review calls 16 nodules malignant and 21 benign. The source split 37 confirmed tumor nodules by **size**. The relabeling does not drive the pooled estimate checked here. [MRI after reconstruction](reconstruction/README.md) reports two postoperative findings for one EMC patient and no recurrent lesion. In [intraoperative radiation](brachy/README.md), all recorded local events belong to other histologies by subtraction. Neither the two EMC cases without recorded recurrence nor the mixed two-year estimate can establish treatment benefit.

## Treatment and downstream reporting

* [Trabectedin](trial/README.md) had 69 treated and 66 assessed for efficacy. Nine target measurements crossed the shrinkage threshold. The earlier overall response table gives eight partial responses. The difference is in synovial sarcoma. Both EMC patients had stable disease overall, including one with a 27% decrease in measured lung tumors. The publications share participants.
* [Pazopanib](exposure/README.md) was given alone to seven of ten people and with sirolimus to one more. The EMC patient had lung involvement and stable disease. The first two drops of both survival plots exceed what ten equally weighted observations allow under ordinary Kaplan–Meier estimation. Eleven observations fit, leaving the actual analysis unit unknown. Do not add a patient.
* [Combined treatment](combination/README.md) gives 16 outcomes for 15 people in the group containing EMC. Several repairs are possible. The progression-free survival graph supports the six-month estimate and median, while disagreeing with the three- and nine-month figures. Another subtype's disputed response rate reappears in a later publication.
* [Trial versions and actual citation use](links/README.md) resolve why the number 50 appears in an IMMUNOSARC review. Its baseline values match the meeting abstract. Six responses are documented in the later study among 46 evaluable people. The cause of the combined figure remains unknown. A separate public correction restored a general surgical margin table. It did not address the ultrasound claim.

## How much is covered?

The [protocol and amendments](../2026-12-16-emc-systematic/protocol.md), [earlier table checks](../2026-12-16-emc-tables/README.md) and [dated plan](plan.txt) govern this extension. Selected questions were pursued after seeing earlier findings. The collection favors available full texts. No rates of error, risk or benefit can be estimated from these rows.

* [Screening](screen/README.md) now covers all 309 explicit table matches within the 1,625 readable article bodies in the frozen archive. Two AI readers screened each of the remaining 150. A third AI review revisited all 16 routing, unit or count differences. Of 117 additional title and abstract pairs, 35 led to clinical checks after tables were read, including three with two nonclinical votes. Keep exclusions provisional.
* [Inventory extension](additions/README.md) recovered a duplicate identifier, 24 linked candidates, two comments and one public correction outside the original search records. The 24 await eligibility assessment. The initial multilingual inventory, full-text retrieval, supplement checks, study linkage and independent screening remain incomplete.
* The [new ledger](evidence.csv) has 274 checks across 53 report keys. It retains 111 compatible results, 61 printed conflicts, 60 conditional findings, 41 unresolved checks and one public repair. The three cumulative ledgers hold 622 checks across 110 report keys. One issue can span multiple rows, papers or versions. Root labels help group related checks. They are provisional and can also group controls. Mixed populations and contextual comparisons are separate from direct EMC findings.
* All checks here are AI-assisted. Independent calculations in Python and a separate R package replication are computational checks. No human verification is claimed. Use the [reader questions](priorities.csv) with originals before consulting the answers. This supports further development of a correction catalogue. A review-wide prevalence claim or submission would be premature.

## Reproduce

Keep the three December 16 directories together. From this directory run `python -B replay.py` with Python 3.11 or later, NumPy and SciPy. The optional `python -B replay.py /path/to/archive` expects a directory per section with a `raw` subdirectory. The section receipts specify original sources, file names and hashes. Source mode also uses Pillow and Poppler utilities. Public source files are external. Changed or inaccessible versions can prevent byte-for-byte replay. The [package log](prognosis/verified.txt) explains the separate R run with synthetic ranks. Calculations do not independently reproduce clinical judgments.

Run `python -B workbook.py /path/to/EMC-recurrence.xlsx` with XlsxWriter for a sortable workbook including the earlier checks, blank review fields and both table screens. Each rank is local to its screen. Recheck ambiguous accessions and [remaining source questions](next.csv) before expanding the manuscript.
