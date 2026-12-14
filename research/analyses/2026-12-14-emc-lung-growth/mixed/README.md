---
id: DOC-EMC-IMMUNOSARC-PFS-GRAPH
title: What the four bars in IMMUNOSARC I show
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Check progression-free follow-up separately from tumor size and site.
scope: Mixed-diagnosis studies with particular attention to the phase II soft-tissue cohort.
audience: [external reviewers, maintainers]
---

# What the four bars in IMMUNOSARC I show

**All four EMC bars extend beyond 11 months.** [Martin-Broto and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/), [published PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/PMC7674086.1.pdf), Table 1 on page 4, central response results on pages 4–6 and Figure 3 on page 6. The trial combined sunitinib with nivolumab. The four people with extraskeletal myxoid chondrosarcoma (EMC) entered phase II. All four appear in its progression-free survival (PFS) plot. At the six-month study landmark each appears to have remained under observation without a PFS event. This is a descriptive inference from the plotted lengths in a small, selected group.

| Dark blue bar, top to bottom | End column | Approximate months | Mark at end |
|---|---:|---:|---|
| y = 65 | 779 | 19.3 | Arrow |
| y = 112 | 662 | 16.3 | Arrow |
| y = 124 | 630 | 15.5 | Star |
| y = 183 | 481 | 11.6 | Arrow |

The caption calls arrows nonprogression at the last central assessment. The plot cannot supply the eventual progression times for those three. The star identifies an objective response. The text gives one partial response in EMC. The corresponding bar measures PFS. It cannot date the start or duration of that response. No pulmonary targets or pretreatment diameters are identified. A recent progression requirement does not show how fast the same lung tumors grew.

Phase II had 52 treated, 49 in the per-protocol PFS population and 46 evaluable by RECIST for response. The data do not establish the EMC-specific denominator in the last group. Figure 2 includes both phases and lacks a histology key. Do not equate four plotted PFS durations with four response assessments. The separate later EMC cohort shares a registration number. No pooling here.

## Checking the chart

Run `python figure.py PATH_TO_PDF` with NumPy and PyMuPDF. The script checks the source hash and uses the 1033 × 649 image embedded on page 6. The x positions for 0 and 25 months are approximately 36 and 997, measured from the upper left. Use the end of the colored bar before any arrow. Rounding the values above reflects the chosen pixels only. Shifting each end and both axis positions by up to two pixels still puts every EMC bar beyond 11 months.

All four sampling columns (40, 42, 44 and 46) and three maximum per-channel color differences (9, 15 and 21) give the same counts. Read the tick positions, key and symbols visually too. The red bars are brighter than the red legend key. An early single-pixel method could confuse the blue star with a bar. The script now checks seven adjacent rows using their median color distance and allows gaps at the dashed median line.

- The 49 bars include nine synovial, six undifferentiated pleomorphic, seven clear cell, seven solitary fibrous, seven epithelioid, five angiosarcoma, four EMC and four alveolar soft part sarcoma. Against Table 1 there are two fewer undifferentiated pleomorphic and one fewer epithelioid hemangioendothelioma. The latter has no separate color key. This checks totals without verifying individual identities.
- Twelve arrows agree with 49 minus the 37 reported progressions. All six stars agree with the reported numbers by diagnosis, including the one in EMC.
- Taking the arrows as censorings, a pooled Kaplan–Meier check across all diagnoses yields about 48.3% at month six, compatible with the reported 48%. Shifting every bar three pixels earlier gives 46.1% because one non-EMC bar is near six months. Exact times are unavailable.

## Why the growth index does not resolve the lung question

The ad hoc analysis on page 6 reports a growth modulation index of 0.7 (0.1–11.6) overall and 1.01 (0.04–26.82) in selected histologies. If the parentheses represented minima and maxima of the same variable and the latter sample were nested, both extremes would be outside the overall range even allowing rounding. The paper does not clearly specify what those intervals represent. A confidence interval could be wider in a subgroup. The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf), statistical analysis and page 9, reports 45 of 52 with prior systemic therapy. It does not settle which cases contributed to these ratios. Do not infer a growth rate or allege a numerical error on this basis. Separately, Table 1 labels age in months even though the reported maximum of 78 months is below the over-18-years entry rule in Methods, page 2. Verify the intended age unit before reuse.

## What the trial says about uncertainty

The paper specifies Kaplan–Meier estimation from enrollment in Statistical analysis, page 3. The abstract and phase II Results report 48% at six months by central assessment for the **mixed cohort**, labeled with a 95% confidence interval of 41% to 55%. The [PubMed record](https://pubmed.ncbi.nlm.nih.gov/33203665/) repeats that interval. Supplementary methods, page 7, name SPSS Statistics version 26 and describe categorical variables, univariate comparisons and two-sided tests. They do not specify a pointwise confidence interval calculation for survival. The ambiguity about how these limits were derived does not affect the four plotted lengths.

The [earlier 2019 abstract](https://doi.org/10.1093/annonc/mdz283.002), via Semantic Scholar, describes 50 eligible participants with four labeled ECM, a median age of 45 years (19–77) and local six-month PFS of 50%. This supports reading age in years. It gives no central interval for the later report. The [subsequent EMC cohort](../../2026-12-13-emc-response/endpoint/README.md) has a separate count and percentage problem already evaluated.

No correction surfaced in the checks on 14 December 2026. The PubMed record showed no linked notice and the Crossref updates query returned zero. A PubMed correction search was repeated with the publication type “published erratum” after an unrecognized term and returned zero. The Europe PMC correction and DOI search returned only the original. The related percentage search also retrieved the separate bone sarcoma trial. These checks do not preclude a correction elsewhere. [Receipts](sources.json) retain query strings, source hashes and the failed attempts before successful retrieval.

## Coverage and remaining gaps

[Screen](screen.csv) uses the [previous source table](../../2026-12-13-emc-trials/survey/frame.csv) for primary URLs, digests and disease flags. Run `python check.py RAW_DIRECTORY FRAME_CSV` from a scratch folder to regenerate the screen from the hash-matched files using lxml. Of 659 primary and 285 searchable supplemental papers, 39 and 24 respectively contain the specified growth terms. Five and 22 also have the prior disease flag. A chest term near a measurement term is only a search cue. The previous [34 outcomes](../../2026-12-13-emc-validation/outcomes.csv) and linked evaluations were reused for site context.

- [Selinexor](https://pmc.ncbi.nlm.nih.gov/articles/PMC5321073/) Figure 2 and Appendix Figure A2 do not link prior duration and the pulmonary site. [INBRX-109](https://pmc.ncbi.nlm.nih.gov/articles/PMC10425732/) uses prior treatment duration for its modified index. No EMC lung pair can be assigned.
- [Early trial review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9058915/), pan-tumor histology paragraph and Figure 1, pools other diagnoses. [Matched treatment review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10150251/), 75 without prior systemic therapy and Figure 2, identifies one EMC in that subset without a linked lung series.
- [Cardiotoxicity series](https://pmc.ncbi.nlm.nih.gov/articles/PMC9830299/), case 2 and Figure 1, describes multisite disease including lung, response on pazopanib, progression by 2020 and later trabectedin. No matched pulmonary change is specified. Breathlessness during trabectedin coincided with cardiac impairment and cannot stand in for lung tumor growth.

[Source receipts](sources.json) include four exploratory Europe PMC queries on 14 December 2026. The 62, 263, 55 and 67 results overlap. These were discovery screens. Other hits, supplements, the previously missing article and unlabelled figures remain incompletely assessed. No comprehensive absence claim follows. Keep the PFS observation for extraction. Shelve a standalone treatment-effect paper. Reopen with dated site-linked measurements or a correction to the plot or legend.
