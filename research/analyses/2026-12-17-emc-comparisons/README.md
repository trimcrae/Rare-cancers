---
id: DOC-EMC-COMPARISONS-20261217
title: EMC survival, treatment and diagnostic comparisons
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Document proposed corrections and checks that support the original reporting.
scope: Public records, linked clinical and diagnostic evidence, and review corrections through the initial cutoff.
audience: [external reviewers, maintainers]
---

# EMC survival, treatment and diagnostic comparisons

[Progress](../../emc-review-progress/README.md) · [Evidence and proposed corrections](evidence.csv) · [Report links](reports.csv) · [Questions for human review](priorities.csv) · [Handoff](handoff.txt)

## What a reader can use

| Original claim and location | Best-supported interpretation | Clinical limits and next check |
|---|---|---|
| [Tazemetostat registers](survreg/README.md), cohort 3. Five deaths from all causes among 32. | The three published survival percentages together require 10, 14 and 16 cumulative deaths by weeks 24, 32 and 56 under ordinary Kaplan–Meier. The article reports 22 over follow-up. | Five cannot be used as total deaths for the survival analysis. A shorter safety window is plausible. Verify the table definitions. Both registers describe one trial. No individual EMC death or drug causation follows. |
| [Pazopanib reports](penile/README.md). Remission for a year. | Both accounts describe stable lung lesions and a metabolic change at the primary site. They may describe the same patient. | Neither shows measured lung shrinkage. Keep the two papers linked and avoid counting independent responders. Age and treatment chronology need reconciliation. |
| [Sphenoid sinus surgery](headneck/README.md), follow-up versus treatment, Table 1 and question 3. | One report gives both complete removal with negative margins and partial resection. | Leave extent unknown. A negative exam two months later cannot decide the surgical margin. Confirm the operation before comparing recurrence. |
| [Giner](subtype/README.md), margin groups and radiation. The radiotherapy row says 27 yet gives 20 and 11. | The percentages agree with 31. Figure 4B shows roughly 72% and 7% free of local recurrence at ten years. The 58% level occurs later. All three log-rank tests are compatible with plotted steps. | The margin comparison is supported as an association. At most one patient with an affected margin remains observed at ten years. Withhold individual forecasts and the radiotherapy fraction until the denominator is clear. |
| [Intracranial diagnosis](velz/README.md), Table 2 reference 82. | The later paper calls a tumor EMC where the original reported a mimic. The CNS table has nine known outcomes against eight in the discussion. | A shared rearrangement alone cannot settle the diagnosis. Keep the mimic and the mixed outcome series outside EMC survival estimates. |
| [Breast case](breastmix/README.md), excision measurement transferred to four tables. | The neoplasm was 3 cm in a 6.5 cm specimen. Two tables explicitly label 6.5 cm as tumor size. Other source checks separate loss to follow-up from freedom from disease. | A 5 cm size grouping would change. These are linked comparison sources, with no definite new EMC patient. Resolve possible overlap with a later series. |
| [Shi review](images/README.md), site statistic and our prior reading of reference 77. | The value 55.550 reproduces using rounded percentages as frequencies. We misread the sex and behavior cells in the earlier audit. The table links the female category and does not link behavior change to that reference. | Withdraw the erroneous attribution. The site question remains. Recover the authors' actual test inputs before deciding how the calculation was performed. |

The [prior packet](../2026-12-17-emc-checkpoint/README.md) remains the historical record with a dated [correction](../2026-12-17-emc-checkpoint/cranialaudit/README.md). See shiimages-04 for the revised reading. In the cumulative workbook this supersedes cranialaudit-15. The location calculation updates cranialaudit-13. All comparisons for the adult mortality discrepancy refer to one issue, including perifosine-04. Multiple comparisons and later uses do not establish multiple independent errors. The 2013 surgical censoring question remains separate. Censoring at surgery retains observation time up to surgery.

## Progress from the previous checkpoint

[Changes by record](transitions.csv) reconcile 5,747 to 5,890 candidates. [Discovery](additions/README.md) added 143 and [screening](screen/README.md) added 286 AI readings. Fully audited increased from 165 to 190, including 22 previously pending, two previously partial and one new report. Exclusions rose from 35 to 48. Of 297 partial records, 11 received a first partial assessment here, two received additional checks and remain partial. There are 5,353 pending and two inaccessible. The remaining open inventory is 5,652.

The resolved share rose from 200/5,747 (3.48%) to 238/5,890 (4.04%). It measures inventory decisions, including exclusions and linked comparisons. Eligibility across the inventory and the remaining workload are unknown. There are 300 new checks across 38 records, including 86 compatible, 104 conditional, 53 unresolved and 57 printed conflicts. This raises cumulative coverage to 5,409 checks across 500 keys. These are checks, with repeated issues, alternative interpretations and mixed diseases. No error frequency, formal public correction or independent human verification is established by this packet.

## Reproduction

Follow the [protocol](../2026-12-16-emc-systematic/protocol.md), [plan](plan.txt) and individual section plans. The integrated run used a separate checkout and seven AI analysis sections. Independent votes and second calculations share model limitations. Each section provides public links, version information, results and unresolved questions. Follow-up results extend earlier audits without rewriting frozen extractions. No private material is needed.

Run `python -B replay.py` here for offline checks. A second run with the external archive root verifies files under each section name and raw subdirectory. Only public source receipts, extractions and derived results are committed. Third-party files, failed downloads and large caches remain external. Source replay needs the original bytes and some public URLs can change. For data regeneration run `python -B catalogue.py --write`, rebuild and validate the tracker from the repository root, then run `python -B workbook.py /path/to/EMC-comparisons.xlsx` here. Python 3.12 with SciPy, NumPy, Pillow, lxml, openpyxl, XlsxWriter and Poppler supports these comparisons. See individual sections for requirements.
