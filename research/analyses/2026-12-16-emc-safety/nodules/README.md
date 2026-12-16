---
id: DOC-EMC-SAFETY-NODULES-20261216
title: Can we tell whether all five EMC patients had malignant lung nodules?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Verify the EMC denominator, the plotted nodule distribution and diagnostic claims.
scope: Screen rank 80, PMID 32340113, the Rizzoli mixed soft-tissue sarcoma surgical series.
audience: [external reviewers, maintainers]
---

# Five people with EMC entered the analysis

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7230600/#jcm-09-01209-t001) identifies 5 of 71 patients as having extraskeletal myxoid chondrosarcoma. Figure 1 starts with 170 people undergoing lung surgery. The authors excluded 99 for imaging or histology reasons. No EMC count among excluded people is available. This is a retrospective study of nodules selected for surgery. It cannot estimate a patient's risk of developing lung metastases during surveillance.

[Figure 2 on PDF page 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC7230600.1/PMC7230600.1.pdf#page=7) challenges one sentence that matters to EMC. The Results say every patient had a malignant lung nodule. The sixth lung diagram in the fourth row shows a single blue dot, indicating a benign lesion. The [color counts](icons.csv) reproduce all 139 malignant and 21 benign lesions, and all 12 diagrams with at least one benign nodule. Only **70 of 71** diagrams have a red dot.

If the schematic locates every nodule correctly and represents one person per diagram, either four or five of the five EMC patients had at least one malignant lung nodule. Under the prose account all five did. The article gives no link between individual diagrams and diagnoses. One misplaced dot could change the answer while preserving totals. Retain five enrolled and flag the malignant count for verification. No diagnosis-specific lesion measurements, treatment response, survival or benefit from surgery can be calculated.

## What to use from the wider cohort

The [comparison table](checks.csv) separates checks bearing directly on EMC from those about other diagnoses or the entire series.

* The 139 malignant lesions give 1.96 per patient across 71, compared with the stated mean of 3.2. A different denominator or weighting would need explanation. Nine malignant nodules shrank and 36 stayed the same size. Of 111 visible before surgery on the earlier scan, 45 did not enlarge. A further 28 were new. The scans were generally planned 3–6 months before surgery and within seven days of surgery. Table 2 leaves 14 lesions unaccounted for in the chemotherapy rows. These changes cannot be interpreted as untreated growth or therapeutic responses.
* The Discussion assigns ill-defined margins to 52.4% of malignant nodules. That percentage belongs to 11 of 21 benign nodules. The malignant fraction with this appearance was 34 of 139, or 24.5%. For round malignant nodules the other cells, printed percentage and shape test all support 96 in place of 98.
* Figure 3A and Results give 0.75 for the ability of the CT model alone to distinguish malignant and benign lesions, against 0.81 in the caption. Both rank the combined model highest at 0.92. Patient-level predictions, bootstrap sampling units and external performance in EMC cannot be established here.
* Table 3 and Discussion support higher adjusted odds in grade III than II relative to the model reference. The Results reverse the order. Figure 4A names synovial sarcoma while its caption says leiomyosarcoma. Keep the recommendation involving leiomyosarcoma under review. The largest displayed odds ratio concerns new lesions combined with residual macroscopic tumor. Applying it as a 28-fold increase in a person's probability or to all features together would overstate the result.

## Reproduce and challenge the reading

Run `python check.py` with SciPy for arithmetic and conventional contingency tests. Run `python check.py /path/to/raw` with NumPy, PyMuPDF, Pillow and lxml for receipt hashes, publisher and archive anchors and image remeasurement. [Sources](sources.json) include [publisher HTML](https://www.mdpi.com/2077-0383/9/4/1209), the archived JATS XML, PDF, figures, [version history](https://www.mdpi.com/2077-0383/9/4/1209/notes) and retrieval failures. The publisher XML endpoint returned HTML. The PMC object listing and JATS identify no separate supplement. Appendix A contains reader agreement data. Publisher HTML updates alone establish no formal correction. The Crossref update lookup was empty.

Read the first embedded image on PDF page 7 at native resolution, 1347 by 936 pixels. For each color, count four-connected pixel groups where red exceeds blue or blue exceeds red by more than 170 levels. Thresholds of 185, 195 and 205 give the same distribution. Assign mark centers by the seven diagram rows, ten across except eleven in the last row. Read left to right, top to bottom. These are schematic positions only. The table tests use Pearson chi-square or two-sided Fisher as indicated in Table 2. For shape they omit the empty category and use the reconstructed count. They ignore within-person correlation and cannot validate the authors' weighted regression.

AI-assisted audit only. A second human reader should first locate the blue-only diagram independently, verify the caption colors and compare the Results sentence. Request a diagnosis-by-pathology cross-tabulation if publicly released. Verify Figure 4A against the original model coding before drawing any histology-specific conclusion.

## Testing other explanations

We tried reading the Discussion's “them” as only the malignant nodules with no increase. Table 2 gives 36 unchanged and nine smaller. No integer out of 45 rounds to 52.4%. Nor does any out of 139. The benign column gives 11/21 exactly to that precision. The cross-tabulation of margins by change is unavailable.

A [separate calculation](alternatives.py) repeats each person's counts once per malignant nodule, once per benign nodule or once per nodule of either type. The resulting malignant means are 3.60, 2.00 and 3.39. These lesion-weighted alternatives do not reproduce 3.2. The direct average of 139/71 is independent of whether a symbol in Figure 2 was misplaced.

If the 95 malignant lesions classified as having no chemotherapy between scans are among the same 139, at least one must be among the 45 unchanged or smaller, since 95 + 45 exceeds 139. The overlap could be as high as 45. The 33 coded yes and 11 unaccounted for could cover at most 44 of the 45. This bound is conditional on error-free counts and consistent units. It identifies no patient, diagnosis or duration without other therapy. It cannot estimate untreated EMC growth.
