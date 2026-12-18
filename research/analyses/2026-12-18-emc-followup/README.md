---
id: DOC-EMC-FOLLOWUP-20261218
title: Lung primary reports, site counts and the limits of trial data
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Correct clinical interpretations against original publications and document unresolved diagnoses and outcomes.
scope: Packet 32 under the tier amendment. Existing priority records through 15 December 2026. AI review pending human verification.
audience: [external reviewers, maintainers]
---

# Lung primary reports, site counts and the limits of trial data

A case report reverses which limb was most often affected in an 86-person cohort. An earlier Japanese report also changes the history of published lung cases. The evidence supports correcting the literature on both points. It does not identify the true site of origin in a particular patient or justify a treatment recommendation.

## Clinical comparisons for verification

| Published statement | Supported reading | What to verify and why |
|---|---|---|
| A [shoulder case](cases/README.md) assigns 62% to upper and 17% to lower limbs | [Drilon Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) gives 53/86 lower (61.6%), 15/86 upper (17.4%) and 18 elsewhere. The intermediate review preserves those labels. | Reverse the two labels for this cohort. These are primary sites, not frequencies of metastasis. |
| No lung primary previously reported in 2012 | The [1999 Japanese abstract](meeting/README.md) explicitly reports one. The diagnosis and origin lack modern confirmation. | Check the translation and staging evidence. Do not count a subsequent citation as a repetition of the priority claim. |
| An [imaging abstract](outcomes/README.md) reports invasion in 11 of 16, or 68.9% | 11/16 is 68.75%. [Table 2](https://link.springer.com/article/10.1007/s00256-024-04800-6/tables/2) sums to 10 across scored sites. | Withdraw advice in pairs-01 and imaging-37 to use 11 alone. Keep the arithmetic flag. The group total of 10 would give 62.5% only under the same denominator and definition. Obtain scoring methods. |
| Partial radiological response after six cycles in a [retroperitoneal case](cases/checks.csv) | The longest reported dimension fell from 16 to 14 cm (12.5%). A product of three dimensions is a different measure. | Check comparable targets, timing and new lesions. A formal RECIST response cannot be assigned. |
| Later papers use strict thresholds above 10 cm or 10% | The [original comparisons](limb/README.md) include equality. Four tumours were exactly 10 cm. | Keep the original endpoint and boundary. Do not recompute an entire survival effect from four cases. |
| A [molecular figure](molecular/README.md) identifies panel B twice | The caption calls it H&E and synaptophysin. D lacks a clear stain label. | Withhold the specific illustration as evidence of synaptophysin. Do not infer D's stain or reject the full phenotype. |

The [Japanese case review](japan/README.md) preserves one year without observed recurrence after excision, distinct from five years of enlargement before surgery. Its separate knee case has the same spelling issue in print and online. Count it once. [Trial comparisons](registry/README.md) distinguish eligibility from participant evidence and treatment duration from progression-free survival. The [combination registries](combo/README.md) expose differences in safety definitions, baseline sex labels, units and an apparent survival-axis problem in a linked author manuscript. These mixed-population findings cannot establish an individual EMC outcome.

## Evidence and reversals

- [195 comparisons](evidence.csv) cover [25 reports](reports.csv). There are 92 compatible, 49 conditional, 40 unresolved and 14 conflicting statements. Of the 14, six are direct primary or secondary comparisons, five concern mixed populations and three are downstream comparisons involving two existing roots. No applicable public correction was established in the notice checks. The four corrections linked to the 2022 congress supplement concern other abstracts.
- [Six records newly counted](transitions.csv) add [seven groups](baseline.csv). Five groups are new observations. Prior conditional group anemia-first now conflicts on the narrow reporting question only. The existing imaging-rounding group enters through newly established eligibility. The same report has a separate, new case-label conflict. Both labels and numbers require source verification. None of the newly counted records received a full audit this pass.
- [Independent AI comparisons](challenge.csv) cover all 195 locators and 33 decisions, including eight access gaps. Of these, 114 were routed, including ten compatible checks and one full completion. Clinical, language, linkage and interpretation risks prompted the others. Six parallel source assignments and lead comparisons used disjoint report sets. No new screen was needed. The prior paired readings remain with the underlying records. The new screening input list is empty. Lower-cost screening remains suspended.
- A first pass over the attached combination trial plan missed the difference between progression exceptions. The reader returned to the entire public document, checked the exposure and adverse event results and documented [coverage](combo/protocol.txt). A separate reader checked the exception and the lead verified it before rerouting. The difference in wording cannot establish missing events. Three reader answers in the initial trial file were misaligned. The reader corrected them and checked both files. We also discarded a wrong issue route for ESGO and checked the indexed issue and publisher links. No disposition relies on the wrong issue.
- The [24 questions](priorities.csv) include correct and uncertain statements for human review. Full credit covers the specified public version, including two meeting items, two registry entries and one clinical molecular report. Other publications of the same study need their own decisions. These comparisons are selected and do not estimate error prevalence. No independent human review documented.

## Queue, checks and next work

The [tracker](../../emc-review-progress/README.md) started this pass with 398 unfinished priority records. All five completions came from Pending. Twenty remain partially audited among the 33 reviewed here, including eight earlier partial records. Eight others are inaccessible. Two newly verified treatment histories moved from Tier 2 to Tier 1 within the priority total. An eligibility-only trial moved to targeted Tier 3. An explicit institutional identifier resolved a duplicate surgical catalogue entry. There were no additions or exclusions. This leaves **391 priority records**, 390 from the original queue plus the earlier FDA assessment. Current counts include inaccessible records.

The [run log](run.csv) covers review through adjudication, excluding release checks. Net full audits over the five checkpoints including this one were 5, 11, 6, 5 and 5, averaging 6.4 versus the pre-change 27.2. The record mix and discovery rules changed. Actual usage and cost per audit were unavailable. No efficiency gain is established.

Run `python -B replay.py` here to check the decisions, transitions, arithmetic and challenges. To verify source hashes and repeat source extraction, append the local cache directory with one raw folder per section. Public links and receipts are in each section. Failed requests are access evidence only. Generate a review copy with `python -B workbook.py /tmp/EMC-followup.xlsx`. Recheck the tracker and citation ranks following its README. The original vote history stays frozen. Tests cover an explicit mapping from an original record to an already registered DOI, with safeguards for unknown, conflicting and mismatched records.

Next, finish the existing spartalizumab registry comparison across all 27 outcomes and its attachments. Prioritize the five cohort reports if new full-text routes appear. Obtain the Boston invasion criteria and Toronto enhancement cells before deciding whether to correct either count or association. Check the original MRI and stain keys and both HSPA8 reports. Defer the [source leads in the case review](cases/README.md), the molecular guideline lead and index-only citations for the multilingual synthesis refresh. Keep post-cutoff results separate.
