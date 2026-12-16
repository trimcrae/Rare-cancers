---
id: DOC-EMC-DIAGNOSIS-FIGURES-20261216
title: What the survival curves reveal about tumor size
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check the survival analysis and its alternatives directly against six plotted panels.
scope: Oliveira et al., Tables 2–4 and Figure 6. Same 23-case report as the eleven section.
audience: [external reviewers, maintainers]
---

# One late observation tests the tumor-size comparison

[Oliveira et al.](https://doi.org/10.1038/modpathol.3880161), p. 901 Table 2 and p. 904 Figure 6A. The curve for tumors at least 10 cm drops by about half at 22 years. It ends with a censor mark around 23.5 years. Yet the table’s last observation in that group is the death at 22 years. The only longer follow-up belongs to a 9 cm tumor. If these are the same records measured on the same clock, the large-group curve would have to reach zero. Rounding 22 versus 23.5 years cannot explain the size label. The printed abstract, methods, Table 4 and graph all use an inclusive threshold.

**The recorded sizes and the analysis need reconciliation.** In a hypothetical reconstruction, move just that long survivor into the larger group and leave out the case whose primary knee tumor was discovered 4.3 years after metastatic presentation. This gives all five plotted large-group levels, approximately 90%, 80%, 69%, 55% and 27%. Both reported log-rank results are recovered. Omitting a different person already metastatic at presentation with seven years of follow-up also reproduces both p-values.

A second check distinguishes the two examples. There is a mark at approximately 6.85 years on the upper line. It fits the seven-year censor in Table 2. Removing that person would instead leave two 13-year observations whose marks could overlap. With the delayed primary omitted, the 12 visible marks match the expected distinct times within 0.24 year. The first mark can belong to the larger group before either curve descends. This comparison favors one explanation only under the printed timing and plotting assumptions. Marker placement and rounding are imprecise. There is no basis for editing anyone’s size, diagnosis or inclusion flag. See the [clinical analysis](../eleven/README.md) for the effect of moving the threshold and the separate test of excluding baseline metastases.

## Other proposed checks

The [comparison table](checks.csv) tests at least one level in every panel. The cellularity, mitotic and atypia curves agree at the selected stages despite the size problem. The Ki-67 hot-spot result needs a separate qualification. The paper describes digital analysis in 13 cases and identifies two with high values. Individual values are incomplete. Under the assumption that the 13 ploidy observations are the hot-spot sample and the high curve has three deaths at its three steps, the compatible grouping reproduces the very small p-value in panel F and the separate metastasis-free result. The last death in the low curve occurs when one person remains under observation.

Holding those 13 event and censor histories fixed, assign the three high labels in all 286 ways and compare the absolute standardized log-rank statistic. Only one allocation reaches the observed extremity. This yields 1/286, about 0.0035, against 0.000087 by the large-sample approximation. Unequal censoring by group could defeat exchangeability. Neither procedure adjusts for the other tested factors or the size distribution. The reported value is reproducible under a common method. It does not establish a validated personal risk score.

## Reproduce

Use [check.py](check.py) and the [23 rows](../eleven/mayo.csv). With the original PDF stored as olipdf in an external directory, pass that directory as the only argument. The script locates the 4328 by 5149 monochrome image on PDF page 5. Coordinates start at the top left. It checks horizontal strokes near predicted heights in A–F, with axes individually calibrated to the 1 and 0 ticks. In A, columns 214.5 and 2027.5 span 0–25 years. Detect the vertical strokes of censor crosses immediately above the upper curve, compare distinct positions and account for overprinting. [Source receipt](sources.json). An [independent software implementation](../refit/README.md) checks three size scenarios. Seek a human read of the original image and analysis flags.
