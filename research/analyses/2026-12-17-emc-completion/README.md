---
id: DOC-EMC-COMPLETION-20261217
title: Can the cited study show that chemotherapy controls removable lung metastases?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Finish six older article audits, review meeting reports and test clinical claims against the source data.
scope: Dated AI comparisons under the December 15 cutoff and both December 16 amendments. Independent human review pending.
audience: [external reviewers, maintainers]
---

# Can the cited study show that chemotherapy controls removable lung metastases?

**The cited study cannot tell us whether chemotherapy helps patients whose lung metastases can be removed.** [Bonilla et al. on page 85, reference 17](https://zenodo.org/records/17205217/files/GSCARR-2025-0194.pdf#page=6) describe lasting disease control and long survival with chemotherapy, especially for people with removable lung metastases or limited spread. Their own patient underwent lung surgery and declined chemotherapy.

[Ulucaköy et al., Tables 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387953/) report lung spread in all five people who received postoperative chemotherapy and in one of the eight others. We lack the timing of spread relative to treatment. The treated group had shorter observed survival, but differences in disease extent could explain that. The series supplies neither a removable-lung subgroup nor a measure of how long chemotherapy controlled lung disease. A different intended citation remains possible.

[Evidence table](evidence.csv) · [Human review questions](priorities.csv) · [Report links and counts](reports.csv) · [Progress tracker](../../emc-review-progress/README.md) · [Next checks](handoff.txt)

## What to retain in an evidence summary

| Source and comparison | Best-supported interpretation | What could change it |
|---|---|---|
| [Ankara series and later claim](operative/README.md) | Avoid attributing benefit or harm to chemotherapy from this comparison. Also, a median survival of 56 months and survival above 50% at 60 months cannot both describe the same ordinary survival curve for men. | Verify the time origin, subgroup labels, earlier steps of the curve and the intended citation. |
| [2013 chemotherapy series](anthra/README.md) | Four of ten evaluable patients had a partial response. One of eleven stopped early for toxicity. The paper gives no separate lung response. The figure text and caption name different drugs. | The underlying assessments and treatment records could resolve the discrepancies. Check reference volumes against the PDF before relying on the XML. |
| [Six-month survival without progression](riskset/README.md) | With 11 starting together, five still observed and two surgical withdrawals before six months, at most four others could have progressed or died. Even placing both withdrawals first gives a minimum of 5/9 or 55.6% under ordinary Kaplan–Meier estimation. The plot is near 52% and the text gives 50%. | Time before surgery still counts. This is a bound, not a replacement survival estimate. Verify the clock, risk row, qualifying operations and estimator. Keep the earlier and current tests under one issue. |
| [Pulmonary case and review](lungcase/README.md) | Table 5 lists 21 chemotherapy recipients before and 21 after surgery for Drilon. The source gives 21 people across 39 courses, including two preoperative and three postoperative courses by intent. The radiation totals for Oliveira do reconcile once overlap is allowed. | Check whether the columns describe a different chronology around any operation. Leave the chemotherapy patient counts by intent unknown. |
| [Trabectedin](trab2/README.md) | Both EMC patients had stable disease. Only one has a documented lung trajectory. The partial response was in a different cancer. The reported 26.4-month median survival for the five treated patients checks out after accounting for censoring. | Verify the laboratory term and grade. Avoid estimating benefit for EMC from this mixed group. |
| [PET timing](images/README.md) and [CT appearances](scans/README.md) | All three PET measurements followed progression. They cannot validate prediction at diagnosis. In the separate CT series only two of seven CT descriptions mention calcium. | Missing descriptions do not establish absence. Seek dates and identifiers for two possible overlapping reports before combining counts. |
| [2015 meeting reports](posters/README.md) | The five myxoid cases in poster 036 are pooled with eight others. The 36-month median belongs to the mesenchymal group. The text gives 14 metastatic patients and the table gives 16. Two other EMC abstracts received full audits, including a specimen and version comparison. | Compare stage dates and the exclusions for the six-month percentage. An alternative denominator can explain 8%. Separate the meeting versions from later publications and avoid pooling. |
| [Mixed studies](scope/README.md) | The small drop in a chondrosarcoma measurement in the earlier rank 279 figure has no specific EMC or lung attribution. Both confirmed responses were in Ewing sarcoma. | Seek a diagnostic breakdown or a lesion-specific report. A trial registration alone cannot supply an enrolled EMC patient. |

## Progress since the previous checkpoint

The [plan](plan.txt) records the selection of older reports and the later conference discovery. The six journal articles above all belonged to the first 236 records with checks. Together with two published meeting abstracts, they bring full AI audits from 17 to 25. Three further exclusions bring the total to six. Ten records entered partial review and six left it, moving the partial count from 286 to 290. Of these, 27 are considered eligible and 263 still await eligibility decisions. Some have just one contextual check.

The [paired readings](screen/README.md) cover 136 earlier additions, the next 164 originals and five new conference reports. Split votes on 32 have follow-up instructions. The original paired screen moves from 2,570 to 2,734 of 2,930. Across all sources 3,192 records now have paired readings. [Discovery reconciliation](additions/discovery.csv) adds 42 distinct candidates, seven aliases and five links to existing records. The [register](additions/records.csv) preserves the frozen search. Discovery date and publication date differ. All three newly added records dated 2026 have metadata before the cutoff, as detailed in the handoff.

**31 of 3,425 registered records have an AI disposition (0.91%)**, up from 20 of 3,383 (0.59%). The remaining 3,394 include 3,104 pending and 290 partial. The count of eligible papers is still unknown. The 214 new checks across 23 records comprise 59 compatible, 69 conditional, 51 unresolved and 35 conflicting as printed. This brings the total to 2,444 checks across 320 records. Checks may address the same underlying issue or a different disease. They provide no estimate of the frequency of errors. No independent human verification or public correction is inferred. Hold synthesis for adjudication.

## Reproduce and challenge

Use Python 3.11 with NumPy, SciPy, lxml, Pillow, PyMuPDF, Poppler, XlsxWriter and openpyxl. From this folder run `python -B replay.py` for the eleven offline checks and reconciliation with the preceding packets. Run `python -B replay.py /path/to/archive` for additional receipt checks. Source files remain outside Git under the section name, then `raw/` and the key in each source log. See the section links above for original public URLs, page locations, retrieval limitations and tests. Independently inspect figure labels and raster tables. The same family of AI systems read the reports and challenged the bounds.

Use `python -B workbook.py /path/to/EMC-completion.xlsx` to assemble ten packets and the human review log. Use the [tracker instructions](../../emc-review-progress/README.md) for the separate cumulative progress workbook.
