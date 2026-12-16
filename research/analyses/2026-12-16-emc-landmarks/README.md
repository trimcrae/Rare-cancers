---
id: DOC-EMC-LANDMARKS-20261216
title: What the radiation study tells us about 41 patients with EMC
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Reconcile clinical, secondary and research claims and prepare source comparisons for independent review.
scope: Eighth systematic checkpoint with targeted full audits and 240 additional paired screens.
audience: [external reviewers, maintainers]
---

# What the radiation study tells us about 41 patients with EMC

**Twenty-one of the 41 patients with extraskeletal myxoid chondrosarcoma (EMC) received radiation after surgery.** The [original French study](https://doi.org/10.1016/j.ijrobp.2020.03.041) counted 17 relapses or deaths in this group. The report does not split those events by treatment in the available figures or tables. Its graph favors radiation within EMC, but the test for a larger effect than in other diagnoses gives P = .443. The data do not establish an overall survival advantage.

[Live tracker](../../emc-review-progress/README.md) · [Claim table](evidence.csv) · [Report crosswalk](reports.csv) · [Independent questions](priorities.csv) · [Next checks](handoff.txt)

## What could change a reader’s understanding?

| Claim and location | What the evidence supports | What remains open |
|---|---|---|
| [Radiation analysis](french/README.md), pp 729 and 734 give 130 and 141 remaining after EMC exclusion. | 182 minus 41 gives 141. Fig 2 agrees. Removing all 52 myxoid tumors would leave 130. | Extra omissions could also produce 130. Recover the flowchart and endpoint-specific model samples. A separate grade 3 chemotherapy count is likely 8 of 25 given 32% and the arm totals. |
| [Observation of lung disease](growth/README.md), Azizi Discussion cites a myxoid case for genetic and observation claims about **mesenchymal** disease. | The cited report documents a different diagnosis. Its observation strategy cannot justify a management recommendation for the ovarian case. | Compare the two formats as well. The PDF and HTML differ on prognosis and follow-up. No change to patient outcomes established. |
| [Surgical complications](wounds/README.md), Results and Table 2 report 21 of 74 (24.3%). | Site counts give 14 + 1 + 3. Timing counts give 14 + 4. Both support **18 of 74**. 21 of 74 would be 28.4%. | Verify patient versus overlapping complication counts. The three named EMC cases lack individual outcomes. This is a mixed cohort. |
| [Pulmonary case and symptom table](anemia/README.md), later Table 2 attributes two symptoms explicitly denied at presentation. | Changing only that row reduces the mixed counts from 21 to 20 for cough and 11 to 10 for coughing blood. A separate French report's categorical chemotherapy resistance claim conflicts with responses in its own citation. | One symptom row is missing. Verify presentation versus later symptoms and tumor definitions. Responses during systemic treatment do not establish benefit after surgery. |
| [Clinical molecular reports](kit/README.md), lung images, staining and scale. | The lung example points to a pretreatment panel. The adjacent follow-up panel supports qualitative improvement. A ratio at log base two of −4 should read **0.0625**, tenfold below the printed label. A separate report documents staining in the index case. | Neither the graph label nor small lung nodules establish a response percentage or the effect of a specific treatment. Whole-series staining coverage uncertain. |
| [Data availability](arrays/README.md), a 2026 comparison describes earlier data as unavailable. | [GSE4303](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE4303) provides expression measurements for ten target profiles. | Verify whether the required clinical outcomes and features exist to independently test the prognostic model. Preserve the original 2005 paper as partial. |
| [Sunitinib](sunitinib/README.md), abstract describes 53 treated. | 53 enrolled, 52 exposed, 51 eligible, 48 assessable. One assessable person with EMC. The stopping design checks out. | Individual best response and lung findings remain unknown. Resolve inconsistent week 24 and adverse event counts. |
| [GEIS](geisflow/README.md), one participant with EMC enrolled. | The paper excludes this case from all analyses. The complete report check found no other attributable observation, sample or clinical assertion. Exclude from the substantive streams. | Keep the enrollment link and the meeting versions. Treatment exposure remains unknown. |
| [Previously flagged survival graph](survivalplot/README.md), 58% at 15 years. | Across approximately years 12–20 the archived line remains near 52%. Reading a different position on the late plateau does not resolve the discrepancy. | Neither value is adjudicated. Obtain final artwork and analysis output. No additional check row for the same graph. |

These are proposed interpretations from public materials. None is a formal new correction or a recommendation for an individual patient. Follow the root identifiers and linked passage tables before counting findings. For example, both uses of the myxoid observation case reflect one disease transfer. Two downstream articles generalize the radiation results without demonstrably copying the disputed exclusion total.

## Change from the previous checkpoint

Under the [dated protocol and amendments](../2026-12-16-emc-systematic/protocol.md), keep the 15 December cutoff and all languages. [Plan](plan.txt) and [earlier packet](../2026-12-16-emc-combination/README.md) separate targeted audits from screening. The [240 paired screens](screen/README.md) add 162 originals and 78 additional records. Original coverage rose from 2,241 to 2,403 of 2,930 (82.0%). [133 new keys](additions/README.md) include contextual controls. There are 527 originals plus 133 additions still to pair. These denominators cannot estimate the number of eligible papers.

The new 247 checks on 23 reports include 86 compatible, 95 conditional, 36 conflicting as printed and 30 unresolved comparisons. Seventeen records received their first checks. Cumulative checks now total 2,033 on 280 records. Of 3,247 records, 2,967 await initial substantive decisions, 265 have partial audits, 14 full AI audits and one a documented exclusion. None is classified as wholly inaccessible. Individual missing sources remain logged. No independent human verification is recorded. A whole-paper audit can still leave explicitly identified questions unresolved. These counts cannot estimate error prevalence or treatment effect.

**Decision.** Continue the systematic review. Prioritize diagnostic substitutions with treatment implications, the unresolved radiation model, and primary reports behind secondary claims. No synthesis or submission decision yet.

## Reproduction

Run from this directory in the repository or the extracted review archive with Python 3.12, NumPy, SciPy, XlsxWriter 3.2.9 and openpyxl. The optional archive replay also uses lxml, PyMuPDF, Pillow and pdftotext.

```sh
python -B replay.py
python -B workbook.py /path/to/EMC-landmarks.xlsx
python -B ../../emc-review-progress/track.py
python -B ../../emc-review-progress/verify.py
python -B replay.py /path/to/external-archive
```

Only the last command requires the original public inputs under each section name followed by `raw/` and the receipt key. Source manifests contain URLs and hashes. Article files are excluded from the public packet. The workbook contains a blank independent verification log, selected readings, cumulative comparisons, paired screens and current documented decisions. The [catalogue](catalogue.py) checks the dated source groups, report identifiers, selection order and check counts across eight packets. Replays test data, selected passages, arithmetic and images. Interpretation still requires independent readers.
