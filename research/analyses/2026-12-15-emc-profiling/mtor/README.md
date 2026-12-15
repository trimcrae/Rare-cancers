---
id: DOC-EMC-MTOR-EXPOSURE
title: A confirmed EMC treatment with rapamycin and lung progression
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Reassess the earlier claim that no patient with EMC had received an mTOR inhibitor in published reports.
scope: One Michigan treatment history, archival search limits and two candidate trials.
audience: [external reviewers, maintainers]
---

# A published EMC patient received an mTOR inhibitor

**The zero-exposure conclusion is superseded.** [Davis et al., Table 1, MO-1381](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/) record 55 months of rapamycin and 24 months of cyclophosphamide. [Supplementary material, patient history](https://pmc-oa-opendata.s3.amazonaws.com/PMC5400622.1/oncotarget-08-21770-s002.docx) connects that treatment to biopsy-confirmed lung metastasis and growth before and at the end of treatment. Rapamycin is [sirolimus](https://pubchem.ncbi.nlm.nih.gov/compound/5284616), an [mTOR inhibitor](https://pubmed.ncbi.nlm.nih.gov/22525224/). The study describes six patients with EMC. This treatment record contributes one of those six, also covered in the [Michigan review](../michigan/README.md).

## What the scans can tell us

| Date | Public observation |
|---|---|
| March and May 2008 | CT showed nodules in both lungs. Surgical sampling confirmed metastatic EMC. |
| September 2009 | Chest CT showed nodule progression. The thigh mass also grew. |
| November 2009 | The patient started cyclophosphamide and rapamycin in a clinical study. |
| November 2011 to January 2012 | The thigh was irradiated. The history says cyclophosphamide was held and rapamycin continued. |
| June 2014 | Growing lung nodules led to stopping rapamycin. |

The [date calculation](timeline.csv) independently agrees with the published duration. The first and last months differ by 55 months. It cannot show uninterrupted dosing, 55 months without progression, 31 months on a single drug, or whether growth slowed. The report lacks serial sizes of matched nodules, a documented best response and a dated first scan showing progression after treatment began. The record does not establish treatment selection by TSC1 or TSC2 status. It gives no evidence of response to a particular component.

## Two trial participants and one detailed case history

[Yang et al., Methods and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3342254/) place two people with EMC in the 49-person Michigan sarcoma trial of sirolimus with cyclophosphamide. A third person with EMC was in a separate comparison group. The trial description matches [the registered study](https://clinicaltrials.gov/study/NCT00743509?tab=results) on institution, regimen, 49 enrolled, age 57 at the median (19–82) and 28 men with 21 women. The registry records 49 starting, 49 in the safety denominator and 47 completing. This supports exposure at cohort level. The records do not identify the individual doses or outcomes.

Of 49, 41 gave serum after one cycle. Anywhere from zero to two of those 41 could have EMC. A blood marker measurement cannot show that a lung lesion shrank. The same zero-to-two range applies to the 47 completers because two people withdrew. The [expanded treatment search](../rapasearch/README.md) distinguishes cohort and response evidence. Do not assume these two participants and the detailed case are three distinct people.

## Does the detailed case belong to the trial?

* The [Michigan registry record](https://clinicaltrials.gov/study/NCT00743509?tab=results) and [Schuetze et al.](https://pubmed.ncbi.nlm.nih.gov/22525224/) are plausible companions. The paper describes 49 enrolled from September 2008 through December 2009. The regimen and enrollment period fit. Previous chemotherapy was required in the registry and is undocumented in this history. The article reports two participants completed 12 cycles. Continued treatment outside a protocol cannot be settled. The case history names no registry number. Do not count two cases.
* The registry reports 10 of 47 evaluable participants alive without progression at six months. The paper's abstract uses 24 weeks and reports ten without progression, plus one partial response. These are mixed-sarcoma results. There is no public link to this person in the records examined. The trial's full article and a proposed supplementary file were unavailable through the tested routes.
* [The other matching sarcoma study](https://clinicaltrials.gov/study/NCT02821507) began in June 2014, too late to explain a November 2009 start. Inclusion criteria or shared treatments never establish exposure.

## Why the earlier search missed it

The [August memo](../../../manuscripts/dependency/emc-tsc-mtor-route.md) and [dated findings](../../../literature/emc-tsc-mtor-findings-2026-08-24.json) already cited Davis in checking TSC alterations. A search of indexed abstracts can truthfully return zero while a treatment table gives an explicit exposure. The targeted PubMed combination search again returned zero here. The report's purpose was genetic profiling. The supplementary histories are essential for the clinical question. [Source queries and retrieval receipts](sources.json) include the trial, primary publications and update checks. The publisher and repository copies are compared in the Michigan review.

**Decision.** The third reopening condition is met for evidence review. Leave the proposed TSC paper on hold. This result changes the historical exposure claim and warrants checking other clinical tables. It does not establish a biomarker-selected treatment result, change the published mutation count or support prescribing. Separate [diagnostic and copy number checks](../us/README.md) affect interpretation of the earlier comparison group. Next seek a public report with a named EMC diagnosis, the treatment rationale and dated lung measurements, or a trial supplement identifying the relevant subtype and outcome. Keep the [unconfirmed second lead](../differential/README.md) separate.

Run `python -B check.py` for timing and `python -B check.py PATH_TO_RAW` to check report hashes and source fields. These are AI-assisted checks. Human confirmation is pending.
