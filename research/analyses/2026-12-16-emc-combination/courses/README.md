---
id: DOC-EMC-COMBINATION-COURSES-20261216
title: Which survival numbers agree with the graph?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Resolve the counting units, verify survival plots and trace actual downstream use.
scope: Drilon and colleagues, archived manuscript and 75 direct PubMed links.
audience: [external reviewers, maintainers]
---

# Which survival numbers agree with the graph?

**Flag the 15-year estimate for verification.** The [published abstract](https://pubmed.ncbi.nlm.nih.gov/18951519/) and [archived manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) report 58% overall survival at 15 years. The blue line in [Figure 2D, lower right](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ece3/2779719/d9a30dd2a67e/nihms139129f2.jpg) is near 52%. Reporting only the text would conceal the discrepancy. Using 52% as the correction would assume the figure is right. No patient-level survival data, final publisher artwork or risk table settled which version to use.

| Overall survival | Text | Figure read near the tick | Decision |
|---|---:|---:|---|
| 5 years | 82% | about 79% | Sharp drop. Text remains possible within the reading window. |
| 10 years | 65% | about 58% | Disagreement at the tick. A wider window includes the preceding step. |
| 15 years | 58% | about 52% | Roughly six percentage points apart. The wider window still misses the text. |

This updates [our earlier source comparison](../../2026-12-16-emc-systematic/postoperative/README.md). The lower ends of those ranges still match the **text**. The [December 13 chemotherapy exercise](../../2026-12-13-emc-audit/drilon/README.md) addressed a different curve, Figure 3.

### How to check

1. Enlarge the [original image](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ece3/2779719/d9a30dd2a67e/nihms139129f2.jpg). The caption distinguishes A–C, 73 treated with curative intent, from D, 86 people. The last labeled tick is 10 years for A–C and **20 years** for D. D runs between x ≈ 482 and 776 for years 0 to 20, with y ≈ 461.5 at 100% and 784.5 at zero. Read x ≈ 555, 629 and 702. The Methods set time zero at wide local excision. Follow-up is described from diagnosis. The paper does not supply all start dates.
2. [Reproduce the 13 readings](curves.csv) from the archived JPEG files. Pixel origin is upper left. Include all ink below grayscale 170 within three pixels horizontally of the selected x coordinate. At each extreme vary both y calibration points independently by two pixels. Compare the resulting interval to the text allowing half a percentage point for rounding. Ink includes steps and censor marks. These intervals measure reading sensitivity only. The windows were selected after looking at the figure. No individual event times are reconstructed.
3. As a challenge, expand to six pixels each side (roughly five months in D), four pixels for the y anchors and a lighter threshold of 210. The upper bound at year ten rises to 65.2%, reaching the prior step roughly four months earlier. **Downgrade the ten-year flag to conditional.** At 15 years the upper bound is still about 54%. A second AI reading also found approximately 58% and 52% at the two later ticks. It had prior exposure to the reported numbers. Human verification remains open.
4. All six corresponding recurrence-free estimates in A–C fit the narrower windows after rounding. The four landmark rates in [Figure 3](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ece3/2779719/265ab9bedd6a/nihms139129f3.jpg) also fit. These agreements cannot verify underlying censoring, repeated observations, cause of death or population selection.

### Which patients and which treatments?

The abstract says 87 examined in 1975–2008. Methods say 86 retrieved in 1975–2006. [Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ece3/2779719/6323c3201751/nihms139129f1.jpg), Table 1 and follow-up support 86 analyzed. The 76 initially localized cases give 88.4% of 86 or 87.4% of 87. Keep the recruitment discrepancy open. The different recurrence denominators are recoverable.

- Table 2 counts 27 local and 19 distant recurrences among 73 people treated with curative intent, 37% and 26%. Adding those counts would double-count ten people. There were 36 with any recurrence. Compare the [later report, reference 13](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890794/#R13) giving 63% and 13% in 87. Drilon separately describes lung-only spread at first metastasis and disease at presentation. How the substitution arose is unknown.
- Of 39 courses in 21 people, 32 had response data. **Eight of these 32 courses** had stability lasting at least six months. The [three patient labels](../regress/checks.csv) in the source share one counting problem. Among those 21 people, one to eight could account for all eight long stable courses. Ten to 21 could account for any duration of stability. Those are mathematical extremes from the margins alone. A separate 32 courses were metastatic, so only 25 to 32 must be both metastatic and evaluable. Twenty-nine courses had progression times. The 40% six-month time estimate differs from the 25% crude course fraction. Neither establishes treatment benefit.

### Who repeated it?

[PubMed cited-in](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=pubmed&id=18951519&linkname=pubmed_pubmed_citedin&retmode=json) returned 75 identifiers. The [passage map](passages.csv) records 61 XML and seven HTML articles with a matching reference. Seven had no linked PMC text in this return. Direct reference links were present in 65 of the 68. Three others have possible ranges. Range hits can also be ages or other numbers. The script flags terms and percentages beyond linked sentences. Blocks count document-order paragraphs and rows as specified in [the script](check.py). They include abstracts or other matter only where selected by its XPath. This is targeted tracing, with no comprehensive negative decisions.

| What traveled | Direct comparison |
|---|---|
| Patient wording | [Introduction ref 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3177793/#B2) and [Discussion ref 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC6065618/#REF8) explicitly repeat 25% of patients. The latter also changes at least six months to more than six. |
| Faithful reporting | [Ref 7 and treatment table](https://pmc.ncbi.nlm.nih.gov/articles/PMC3029822/) preserve 32 courses and 21 people. [Grouped discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/#CR21) matches the two percentages without specifying the counting unit. |
| Accurate copying of uncertain values | [Ref 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC5351361/#ref9) and [ref 12](https://pmc.ncbi.nlm.nih.gov/articles/PMC6449903/) reproduce all three overall survival figures. They match the text. Reuse of the same numbers supplies no independent validation. |
| Different issue | [Ref 20](https://pmc.ncbi.nlm.nih.gov/articles/PMC5708947/#R20) attributes an intracranial origin hypothesis to Drilon. No supporting statement was located in this study. |

[Checks](checks.csv) group related rows under shared roots. No linked correction surfaced in the checked PubMed and Crossref returns. Wiley full text and art were unavailable through the attempted routes. An editorial change between versions could matter. Next obtain the final figure, time origin and original overall survival output before considering any replacement estimate. Check the other seven citing articles through journal or author copies. This report remains **partial**.

Run `python -B check.py` for arithmetic and `python -B check.py DIRECTORY` for replay with the [listed files](sources.json), Pillow and lxml.
