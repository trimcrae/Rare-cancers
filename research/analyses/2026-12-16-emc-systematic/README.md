---
id: DOC-EMC-SYSTEMATIC-ERRORS-20261216
title: Corrections readers can use in the EMC literature
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Find and correct consequential errors in original papers and assess how affected results were used later.
scope: First checkpoint of an ongoing systematic review of extraskeletal myxoid chondrosarcoma literature across clinical and nonclinical settings.
audience: [external reviewers, maintainers]
---

# Corrections readers can use in the EMC literature

**A change of one word moves two patients across a tumor-size boundary. Reversed risk labels can change which group appears to have worse survival. A scan has two different chemotherapy labels.** These examples concern how original papers report their own data. All three warrant practical advice for readers, with different levels of certainty about the correction.

This is an ongoing systematic review of extraskeletal myxoid chondrosarcoma (EMC). The [evidence table](evidence.csv) records what the paper says, where to check, what can be reproduced, and wording that stays within the evidence. It includes compatible results and open questions. AI systems performed the checks. Independent human verification remains outstanding. Proposed corrections below have no official status. [Public notices](notices/README.md) are a separate category.

## What changes for a reader?

| Finding | Use this interpretation | Limit |
|---|---|---|
| [A 13-person surgical study](surgicalseries/README.md) uses “above 11 cm” in its discussion. | **At least 11 cm** reproduces the analysis. Six belong in the larger group, including two at exactly 11 cm. Following the discussion literally leaves four. The survival comparison changes from P = 0.0142 to about 0.080. | The authors selected this threshold in the same small group. It cannot establish a decision rule. A separate statistical concern about the area under a curve could be explained by the test used. |
| [A prognostic study](biomarkers/README.md) assigns the worse curve to “low risk” in Figure 3B. | Four of five deaths fall in the higher-scoring half in Figure S3C. The supplied expression data reproduce those halves. The main figure's labels and risk table disagree with that assignment. | A second AI implementation reproduces the comparison. Its P value is unchanged if group names are swapped. The exact mapping and prediction performance require verification. Do not infer personal risk. |
| [An anthracycline series](surgery/README.md) describes Figure 1 as doxorubicin alone in the text and epirubicin plus ifosfamide in its caption. | **Withhold the drug attribution for this image.** Retain four partial responses among ten evaluable patients, with 11 treated. | A whole-patient response does not establish what happened to a lung tumor. The image labels time only. |
| [A Japanese registry](registry/README.md) lists seven patients receiving chemotherapy before surgery. | The two stage columns add to five. Elsewhere the columns give 31 treated for advanced disease against 30 overall. Quote both versions until resolved. | The original treatment records are unavailable. Do not guess which cell should change. The 38 and 41 months match follow-up and cannot be conventional survival-curve medians given the five-year estimates. |
| [An apatinib report](pairs/README.md) pairs 11/33 with 39.3%. | Eleven of the **28 who stopped** did so because of severe toxicity or deterioration. That fraction is 39.3%. | This is a mixed study with three EMC labels. It cannot give an EMC-specific rate of serious adverse events. [The response counts and landmark results](landmark/README.md) need separate reconciliation. |
| [A postoperative case](postoperative/README.md) names both chemotherapy and radiation. | The case history describes radiation. Chemotherapy and the precise diagnosis remain unresolved. | A separate missing exponent in the indexed text is present in the publisher PDF. Track that as a conversion issue. |

## What happened to the two patients who had surgery?

The [2013 report](surgery/README.md) says that follow-up for the analysis stops at surgery if all disease is removed without progression. Earlier observation still counts. Two of the three marked operations occur in month five. Simply taking two people out at that point does not make a survival curve fall. Yet the submitted curve falls at month five. Using the displayed times and treating all other exits as events gives 63.6% at six months. Omitting those two patients altogether gives 55.6% and a different median. **Neither is a verified correction.** Public event dates, censoring indicators, time origins and analysis populations would settle the discrepancy. The [six-month duration boundary in a different trial](boundaries/README.md) does not resolve this one.

## How later papers can change the meaning

- [Direction of distant recurrence](additional/README.md). One article credits postoperative radiation with fewer distant recurrences. The cited report pools radiation before, during and after surgery and records 9 of 22 distant recurrences with surgery and radiation versus 10 of 51 with surgery alone. The published comparison goes in the other direction. More aggressive tumors may have prompted radiation. Neither benefit nor harm can be inferred.
- [Follow-up versus disease progression](registry/README.md). A later paper describes 8.5 months on sunitinib as a median time free of progression. The original gives 8.5 months of follow-up. Its progression-free median had not been reached.
- [Actual reuse](downstream/README.md). One accessible article repeats the questioned six-month percentage. A different paper's 50% measures disease control. Count the repeat as dissemination of one finding. [Earlier source comparisons](antecedents/README.md) identify the study that reviewed 23 people, 22 of whom had primary surgery.
- [Treatment guidance](synthesis/README.md). Check the diagnosis and disease setting before using a table that places EMC among major bone sarcoma subtypes. A recommendation concerning mesenchymal chondrosarcoma cannot simply be transferred to EMC.
- [An experimental study](laboratory/README.md) describes a count of tumor cells where Figure 7c measures the proportion of area stained. Retain the area measure and leave the disease identity of the model open. The [prognostic study](biomarkers/README.md) also needs a comparison group correction. Two purported comparison tumors in one analysis were skeletal muscle RNA pools. Removing them did not change the statistical conclusion.

## What we screened

The first checkpoint records **232 checks across 33 report keys**, including comparisons that agreed, unresolved claims, public notices, experimental work and metadata controls. These counts measure the work performed. The [first 16 verification questions](priorities.csv) identify which claims need a second look and why.

The [initial plan](plan.txt) and [working protocol and amendments](protocol.md) preserve the decisions and timing. Several examples were known in advance. The clinical checks expanded to include laboratory, molecular and computational work. The search targets publication by 15 December 2026 in any language. No outside registration, exhaustive coverage or final adjudication is claimed.

1. [Four fresh search routes](search/README.md) contribute 4,191 rows. The [multilingual title search](supplement/README.md) contributes 1,301. Earlier inventories and trial leads add 3,087 rows for reconciliation. The [forward search](downstream/roster.csv) contributes 46. These inputs overlap.
2. The [2,930 candidate records](inventory.csv) are provisional groups of 8,625 rows. They include different diseases, versions and index-only leads. [Identity review](identity/README.md) split a thyroid case from an EMC report that shared a mistaken archive identifier. One other case has two publication identifiers and a separate correction. Study families still need reconciliation.
3. Two [AI readings](screening/README.md) covered each of the 681 original PubMed title records, including 625 abstracts. All 39 disagreements are retained. Of 94 matched proposals to exclude, [17 had linked PMC texts](safeguard/README.md). Nine of these contain potentially relevant secondary claims. The other 77 need retrieval. No automatic exclusion stands.
4. A further 399 records without PubMed IDs have two title-only readings. The [1,850 additional PubMed links](metadata/README.md) yielded 1,849 records, 1,768 with abstracts. [One missing record and 24 signals](additional/README.md) received closer checks. Dual review of this arm remains pending.
5. [Location checks](bodies/README.md) identified 1,625 usable article bodies among 1,983 PMC IDs. In 309 the explicit disease term occurs in a table. Locating words cannot adjudicate a case. A further 17 files were incomplete and 341 lacked a usable full XML file through these routes.

## How to use this checkpoint

**Do not divide the number of flags by papers or checks.** The targeted cases include earlier discoveries, title-selected series and new leads. Tests can overlap. Some concern mixed populations, uncertain diagnoses, publication metadata or linked reports outside the frozen inventory. An error-free check is informative only for the particular claim tested. Each new candidate needs a report-level log of full-text sections, exclusion decisions, unresolved items, impact, source version and independent review.

- Use [the combined checks](evidence.csv) and follow each section to the original evidence. A root key links related observations within the analysis. Independent issue counts require adjudication. Four report keys prefixed with `linked:` were reached separately and must be considered at the next inventory update.
- Use [the inventory guide and replay instructions](reproduction.md) to verify arithmetic and input files. The [handoff](handoff.txt) lists the next tasks and stopping conditions.
- **Decision.** Keep developing one systematic review with a reader-facing correction table. Prioritize corrections whose consequences can be demonstrated and record when an apparent problem disappears. The evidence already supports a useful research project. A manuscript making literature-wide claims would be premature. Human verification of the highest-impact readings, complete screening and defensible coverage of primary studies remain essential.
