---
id: DOC-EMC-OUTCOMES-20261217
title: EMC treatment, diagnosis and lung outcomes in context
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Audit full reports, reconcile disease identity and preserve endpoint distinctions.
scope: Seventeenth systematic packet through 17 December 2026. Independent human verification pending.
audience: [external reviewers, maintainers]
---

# EMC treatment, diagnosis and lung outcomes in context

**A change in the unit, diagnosis or endpoint can change what a clinician takes away.** The following comparisons are based on public sources. They are proposed readings for verification. Only an explicit public correction is counted as such.

| Source and claim | Best supported interpretation | Why it matters and what remains open |
|---|---|---|
| [2025 review](rtcases/README.md) twice gives cisplatin in mg/m² | [Honda](jicourse/README.md) records total amounts per person. The review also moves the reduction earlier. | One duplicated account. No body surface area to convert units. Do not use a case report as a dosing guide. |
| [O’Neill](sitegroup/README.md) lists nine earlier vulvar patients | Three exactly match Jeh’s mesenchymal cases. Six rows remain after removing them. Other diagnoses still need scrutiny. | Four earlier surgery-only cases listed without recurrence at 24 months or longer become one, described originally as about two years. This changes a table count, not a treatment effect. |
| [UK guideline](kinase/README.md) names EWSR1-NR3A3 | Its cited evidence supports EWSR1-NR4A3. Other partners occur. | Check searches and molecular terminology. Only the entry is audited so far. |
| [Apatinib](apafen/README.md) severe toxicity reported later as 33% | Severe appetite loss alone affected 12 of 33 (36.4%). The overall severe-event proportion is unknown. | The series includes three EMC patients among several diseases. No EMC risk estimate. Death, last scan and follow-up conventions also need resolution. |
| [Hu](marginscan/README.md) includes three EMC labels in a supplemental diagnosis table | Diagnoses total 154 versus 122 analyzed. A prior external cohort has the same size as the difference, 32. | The link is unproved. Neither a lung metastasis risk nor performance for EMC follows. |
| [Surgical nodule study](lungscore/README.md) prints two CT performance estimates | Plot text gives 0.75 and caption 0.81. The trace gives about 0.783. Three other curves agree within tracing precision. | Verify apparent versus validated estimates. Preserve the original numbers with a flag. |
| [Ji](jicourse/README.md) credits radiation with lowering surgical complications | The cited abstract does not establish this. Similar percentages elsewhere concern distant relapse. | No causal estimate or proven transfer route. |
| [Combination study and later use](kinase/README.md) | One partial response among four enrolled EMC patients. Five later passages repeat the same mixed-study uncertainty interval. | No direct lung response, independent replication or predictive marker established. |

## What was completed

[Tracker](../../emc-review-progress/README.md) and [decisions](../../emc-review-progress/audits.csv) move from 85 to **103 full AI audits**. Of 18 newly completed public reports, nine were partial, eight were pending and one is newly registered. Three are veterinary reports kept separate from human evidence. Several mixed studies qualify only through an EMC comparison or discussion. Full coverage records open questions explicitly. Thirteen of the [31 reports with checks](reports.csv) in this packet remain partial.

[Registration](additions/README.md) adds 323 keys to 4,651. [Paired routing](screen/README.md) adds 646 AI readings. The 2,930 original entries remain frozen. All 4,974 current keys have paired screening. **135/4,974 (2.71%)** measures full AI audits plus 32 exclusions across the changing inventory. The denominator includes comparison papers and undetermined candidates. Total eligible papers and final audit percentage remain unknown. Pending 4,543, partial 294 and inaccessible 2. No independent human verification recorded.

[329 new checks](evidence.csv) include 74 compatible, 144 conditional, 57 unresolved, 53 conflicts as printed and one public format update in a veterinary paper. Cumulatively 4,437 checks across 410 keys. Several concern the same underlying issue, including repeated passages, follow-on comparisons and earlier checks. Neither conflict counts nor screening hits estimate an error rate. Use [17 new verification questions](priorities.csv) and the section coverage files to test the comparisons before drawing manuscript conclusions.

## Reproduce and continue

Read the [protocol and amendments](../2026-12-16-emc-systematic/), [plan](plan.txt) and [handoff](handoff.txt). From this directory run `python -B replay.py` or `python -B replay.py /archive` for the external receipts in `/archive/section/raw`. Source URLs, locators and hashes are in the section directories. Source articles and individual data are excluded. Verification tests transcriptions, formulas and source links within the documented scope. It cannot independently adjudicate image interpretation or patient identity.

Rebuild using `python -B catalogue.py --write`, follow the tracker refresh and verification instructions and run `python -B workbook.py /path/to/EMC-outcomes.xlsx`. Use Python 3.12 with lxml, XlsxWriter, openpyxl, python-docx, SciPy, NumPy, Pillow and Poppler. Section scripts document further requirements. Maintain the 15 December 2026 cutoff and refresh at synthesis.
