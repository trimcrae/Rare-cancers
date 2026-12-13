---
id: DOC-EMC-XIE-FIGURE-CHECK
title: What the apatinib graph can resolve
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Compare plotted changes with competing counts and recheck two questions for the authors.
scope: One retrospective apatinib study and a separate phase I combination study.
audience: [external reviewers, maintainers]
---

# What the apatinib graph can resolve

**The plotted changes in target lesions support the main text's counts across all five diagnoses.** The [published PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC7237692.1/PMC7237692.1.pdf#page=5) has three brown bars for the myxoid group. They indicate approximately 2%, 28% and 54% shrinkage. Only one reaches 30%. These are changes in selected lesions. A valid assessment of the whole patient also needs information on other lesions and confirmation where applicable.

## The disagreement involves two diagnoses

| Group | Results, p. 3515, partial responses | Figure 1, at least 30% shrinkage | Appendix transcription, partial responses |
| --- | ---: | ---: | ---: |
| Conventional | 3 | 3 | 4 |
| Mesenchymal | 1 | 1 | 1 |
| Dedifferentiated | 1 | 1 | 1 |
| Clear cell | 0 | 0 | 0 |
| Extraskeletal myxoid | 1 | 1 | 2 |
| Total | 6 | 6 | 8 |

The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/) contains a second discrepancy even without the appendix. Table 2, p. 3516 gives **four** responses among 20 conventional cases. Substituting four for three while retaining all other subtype counts gives seven, inconsistent with the six confirmed responses on the same page. The count of four matches the [archived transcription of Appendix Table 1](../../../literature/emc-census-2026-09-12/apatinib-2020-extraction.json). It is unclear whether the subtype and overall counts used identical assessment rules.

The next two bars closest to the 30% threshold on the less-shrinkage side are myxoid (about 28%) and conventional (about 27.5%). Counting the eight largest reductions would reproduce the appendix breakdown. This was a retrospective comparison using the known discrepancy. It does not establish which individuals contributed to the appendix categories or suggest a change to response criteria. If both assessments used the same measurements, simply dropping the need for confirmation would still leave only six plotted changes at or above 30%. Different readings, dates or data versions could matter.

The question for the authors is which counts represent confirmed responses and what started the clock on the reported median of 21.2 months for the myxoid cases on p. 3518. The [earlier timing check](../../2026-12-13-emc-trials/apatinib/README.md) shows a possible interpretation. No outcome estimate is revised here.

## Source and correspondence checks

The PDF links to the same [appendix URL](https://www.dovepress.com/get_supplementary_file.php?f=253201.docx) as the [September receipt](../../../literature/emc-census-2026-09-12/apatinib-appendix-retrieval.json). The publisher returned HTTP 403. The PMC archive listed no Word document, and the Europe PMC supplement bundle contained only images. The study [registration](https://clinicaltrials.gov/study/NCT04260113) had no posted results. We verified arithmetic against the transcription without independently recovering the original Word file. The corresponding author on PDF p. 3513 is Wei Guo.

Separately, [von Mehren and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/) list 13 durations, including one 15-month EMC observation. The [publisher's Table 4](https://link.springer.com/article/10.1007/s00280-015-2705-z/tables/4) shows 11 patients with at least six months of stable disease. The [journal](https://link.springer.com/article/10.1007/s00280-015-2705-z) confirms the same corresponding author as the manuscript. The [earlier analysis](../../2026-12-13-emc-trials/mixed/README.md) still applies. A limited Europe PMC correction search, PubMed links and Crossref records did not identify a correction to either report. The contact details were verified only against the publications in this check.

## Reproduction

Run `python3 check.py` for the [stored measurements](measurements.csv). For source verification, add `--pdf FILE --transcription ../../../literature/emc-census-2026-09-12/apatinib-2020-extraction.json` from this directory with the original PDF, Pillow and PyMuPDF. [Source receipts](sources.json) identify the files and search dates.

Figure 1 is PDF object 245, 4500 by 3776 pixels. The script examines 33 equally spaced slots, using the axis marks at zero and −100% to convert pixels. One slot near zero has no visible bar, so no diagnosis is inferred there. The other 32 colors match the five legend swatches. The endpoint is estimated at the center of a roughly seven-pixel stroke. Repeating the reading at three horizontal offsets and three color thresholds preserves the counts. The nearest qualifying bar is about 30.3%, so rounding of the underlying data still matters. Decimal places in the measurement file support reproduction only.
