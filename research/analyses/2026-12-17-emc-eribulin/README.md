---
id: DOC-EMC-ERIBULIN-20261217
title: What can patients learn from the recurrence and treatment numbers?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Distinguish first and later relapses, test treatment reporting and track corrected readings.
scope: Public evidence audit of primary studies, diagnostic evidence and secondary use. AI review only.
audience: [external reviewers, maintainers]
---

# What can patients learn from the recurrence and treatment numbers?

**A claim of more than 80% distant spread after complete surgery is unsafe to apply to someone with newly localized EMC.** One plausible source describes a small, selected group who had already experienced metastases and then had them removed. A separate study credited with better local control after radiation shows no clear difference between its groups. Both examples affect the meaning of a result for a patient.

[Source comparisons](evidence.csv) · [Records and counts](reports.csv) · [Independent verification questions](priorities.csv) · [Next work](handoff.txt) · [Live tracker](../../emc-review-progress/README.md)

## Reader corrections and findings that held up

| Printed claim or question | Best-supported reading | Remaining uncertainty |
|---|---|---|
| [More than 80% develop new distant metastasis](gluteal/README.md) | Keep first surgery and surgery after spread separate. In the relapse diagram six of seven in the lung branch and three of four in the lymph node branch relapsed after a second complete surgical remission. | Only if the two groups are disjoint does that add to 9/11. Possible overlap can change whether the proportion exceeds 80%. The diagram does not identify later sites. No general risk estimate follows. |
| [Radiation improved control in a series described as 87 patients](radiation/README.md) | Compare the 73 treated with curative intent. Local recurrence occurred in 9/22 with radiation and surgery and 18/51 with surgery alone. The two-sided test gives P = 0.79. A separate 41-person series found better ten-year control with combined treatment. | The two explicit attributions share one underlying comparison. Two further reports grouped several citations. Neither the crude comparison nor the time estimates prove benefit or harm. |
| [Stable disease with eribulin](late/README.md) | The single EMC entry has stable disease and 8.0 months to treatment failure. Keep the [earlier article](early/README.md) linked. A [later review](reuse/README.md) puts four pooled or other-subtype treatment-failure medians under progression-free survival. | The reason treatment ended and what happened to particular lung lesions remain unknown. One aggregate time record remains unreconciled. The four later values are one labeling issue outside EMC-specific estimates. |
| [A radiation case described as healthy for four years](foot/README.md) | The disease is described as mucinous. The cited example concerns a mesenchymal cancer. Planning images show how beams were compared. The article’s formula does not reproduce its two homogeneity numbers. | Keep diagnosis and objective lung response open. An alternative formula fits under plausible precision assumptions. The ordering of the plans survives. |
| [Diagnostic marker positivity of 80%](marker/README.md) | The cited paper reports 28 of 31 positive, about 90%. Other papers use different thresholds. A marker alone cannot establish the diagnosis. | A different cohort can give a value near 80%. Check the actual subgroup and criteria in the cited source before substitution. |
| [The authors’ six chondrosarcomas](review/README.md) | **Correction to this project.** INSMREV-01 supersedes the source attribution in edges-02. Table 3 reports the hospital’s own cases. Three stained positive. | Their subtype remains unclear. Keep all six outside confirmed EMC counts. Three other accession links in a supplementary table resolve to unrelated material. Actual use in analysis remains unknown. |

The [intracranial case review and separate public correction](cranium/README.md) also distinguish drug classes, radiation indications, competing diagnoses and a real accession update. The corrected archive contains 23 runs. That number cannot establish 23 independent people. The mixed [C-CAT paper](early/README.md) lists four EMC diagnoses, but does not assign their individual drug outcomes. Forty published pathway tests reproduced to reported precision even where a displayed percentage or label needs clarification. All proposed corrections remain AI findings except where an actual public notice is documented.

## How far has this review progressed?

From [the previous checkpoint](../2026-12-17-emc-registry/README.md), six partial articles completed AI review. They are both Japanese surveillance articles, the original diagnostic series and its later comparison, the intracranial article and the buttock case. A separate correction notice completed review too. Three reports were excluded with reasons. One Korean article is eligible but the accessible abstract leaves an illustrated article unavailable. See [current decisions](../../emc-review-progress/audits.csv). Report completion means the applicable content was examined. It allows unresolved questions such as unreported dates and unavailable underlying patient records.

| Unit | Previous | Current |
|---|---:|---:|
| Known records with paired AI metadata readings | 3,491 | 3,552 |
| Pending | 3,156 | 3,201 |
| Partial | 295 | 300 |
| Inaccessible | 0 | 1 |
| Full AI audit | 31 | 38 |
| Excluded | 9 | 12 |
| Reports with checks | 333 | 347 |
| Comparisons | 2,675 | 2,926 |
| Human verification documented | 0 | 0 |

Full audits plus exclusions now account for 50 of 3,552 tracked records (1.41%). That percentage measures decisions on the known queue. Eligibility is open for most of the queue. The 251 additional comparisons on 21 records comprise 72 compatible, 98 conditional, 51 unresolved and 30 conflicting as printed. Multiple checks can concern the same issue, other diseases or prior analyses. None of these counts estimates error frequency.

## Scope, reproducibility and scientific decision

The [plan](plan.txt) follows the [protocol and both amendments](../2026-12-16-emc-systematic/protocol.md) with the original cutoff of 15 December 2026. [Discovery and alias reconciliation](additions/README.md) and [paired screening](screen/README.md) add 61 candidates, including older spellings. New questions were chosen from earlier partials, forward citations and contradictory sources. This is ongoing systematic work. It cannot establish search completeness or be treated as a representative sample.

A clinically useful paper remains plausible. The strongest examples change which patients or outcomes a number refers to. Preserve the distinctions between direct errors, ambiguities and claims that survive testing. Keep working through the inventory before synthesis. Independent readers should verify the source passages, denominators, alternate interpretations and corrections. No manuscript is being promoted.

Use Python 3.12 with XlsxWriter 3.2.9, openpyxl, lxml, PyMuPDF, xlrd 2.0.1 and Poppler. Run `python -B replay.py` from this directory, then `python -B replay.py /archive` if the original public files are available under section name, then raw, then receipt key. Files and image readings are external to Git. Section receipts give the URLs, successes, failures and hashes. The source run checks hashes and selected contents. Neither run replaces visual inspection. For the targeted radiation text search use `python -B radiation/scan.py /original/bodies/raw`. Run `python -B workbook.py /path/to/EMC-eribulin.xlsx` to combine twelve dated evidence packets. Refresh the progress workbook as described in the [tracker](../../emc-review-progress/README.md).
