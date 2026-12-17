---
id: DOC-EMC-OUTCOMES-MARGINSCAN-20261217
title: Can we count the lung events in two MRI studies that list three EMC cases each?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Separate observed histology entries from analyzable lung outcomes and test whether model comparisons reproduce.
scope: Two mixed sarcoma studies from Liaoning, their public supplements, reported software and selected literature comparisons.
audience: [external reviewers, maintainers]
---

# Which patients went into the lung prediction model?

**The public reports do not establish an EMC lung metastasis rate.** Both list extraskeletal myxoid chondrosarcoma (EMC). Neither reports how well the model worked for people with EMC. Their MRI measurements describe the appearance of tumor edges or the region around the tumor. They provide no basis for choosing a surgical margin.

## A direct lung result with an unresolved denominator

[Hu and colleagues, 2024](https://doi.org/10.1186/s40644-024-00766-9) studied people with soft tissue sarcomas before surgery. Their [supplement, S2, last block, third line](https://pmc-oa-opendata.s3.amazonaws.com/PMC11376009.1/40644_2024_766_MOESM1_ESM.docx) explicitly lists **one EMC with lung metastasis and two without**. The Patients section assigns this histology table to all 122 participants.

| Source | With lung metastasis | Without | Total |
|---|---:|---:|---:|
| Table 1 training | 35 | 47 | 82 |
| Table 1 validation | 17 | 23 | 40 |
| Both groups | 52 | 70 | 122 |
| S2 headers and separate sum of all 13 diagnoses | 67 | 87 | 154 |
| Excess in S2 | 15 | 17 | 32 |

If the analyzed 122 formed a subset of these 154, all three EMC entries could fit inside or outside the analyzed set. The counts also permit any intermediate split. Even that nesting remains uncertain. Eligibility criterion (i) requires pathologically confirmed lung metastasis despite 70 participants classified without it. The abstract specifies confirmed sarcoma. Confirmation and timing of the lung outcome and surveillance of negative cases need clarification. Preserve the printed row, withhold a rate and avoid converting status into risk of later spread.

**One plausible explanation is testable.** An [earlier Hu study](https://pubmed.ncbi.nlm.nih.gov/36433749/) has the same seven author surnames and initials, a primary cohort of 122 and an external cohort of 32. The two reports agree to three places on the training and internal validation margin AUCs (0.609 and 0.666) and the internal validation imaging signature (0.841). The earlier external margin AUC of 0.643 is feasible if the extra 32 were those external cases. Of 16 × 18 possible counts for a binary margin assessment, only 14 of 15 positives and 6 of 17 negatives correctly classified give this rounded average of sensitivity and specificity. Those are hypothetical counts. The earlier paper uses five features from a single sequence, the later one four from two. Their combined model estimates differ. The earlier abstract gives no EMC distribution, and publisher full text was unavailable. These coincidences establish neither patient overlap nor a copied table. Chronology matters for the discussion’s claim of no prior margin study. The two-sequence report was received on 23 February 2022. The single-sequence study [appeared online](https://doi.org/10.1002/mp.16136) on 7 December 2022, before acceptance of the two-sequence report on 26 August 2024. The novelty claim could reflect the literature at submission.

## How well did the combined score work across sarcomas?

AUC measures how frequently a model ranks someone with lung metastasis above someone without, granting half credit for a tie. The Hu validation set has 17 × 23 or 391 such pairs.

- The abstract, Results and Table 3 give **0.894** for the model combining image measurements and margin. [Figure 4B](https://pmc-oa-opendata.s3.amazonaws.com/PMC11376009.1/40644_2024_766_Fig4_HTML.jpg) labels the red curve **0.867**. Sampling the height of each horizontal step between successive false-positive counts gives 339 pair credits or 0.867. The other estimate would fit 349.5 credits with ties. The plot supports its own legend. Only the underlying predictions can settle which analysis to report.
- The separate **imaging signature** has a second, conditional problem. [Figure 2B](https://pmc-oa-opendata.s3.amazonaws.com/PMC11376009.1/40644_2024_766_Fig2_HTML.jpg) shows bars colored by lung status. Their left-to-right order yields 338 winning pairs if strictly ranked. To challenge that assumption, count only pairs where the lung-positive bar ends more than four pixels above the negative one, allowing all closer pairs to count against the model. Across three horizontal offsets and five color thresholds, at least 331 wins remain. Table 3 and Figure 4B report 0.841, which requires 329 credits. This is a sensitivity check on printed bars. Verify which scores and labels went into the ROC curve before assigning a value.
- A [subsequent review, paragraph citing reference 41](https://pmc.ncbi.nlm.nih.gov/articles/PMC12650643/) carries forward 0.894 versus 0.666 for margin. Both possible combined scores exceed the margin estimate. The difference between the combined model and the imaging signature alone was statistically inconclusive in the original Table 3. The repeated value belongs to the same discrepancy.
- Table 1's poor margin classification gives 30 true positives and 17 true negatives in training, 16 and 9 in validation. They reproduce the two margin AUCs exactly at printed precision. Table 3's 0.638 and 0.609 match **false positive fractions**. The corresponding specificities are 0.362 and 0.391. The validation header prints sensitivity twice. At the Table 1 rule the validation accuracy would be 25/40 or 0.625, compared with 0.575 printed.
- Treating the first validation rate as specificity for the other two models gives 31 correct classifications in each. This removes the printed 0.025 accuracy gain **if** each model used a common threshold for its three metrics. Obtain threshold definitions before changing any value. [Figure 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC11376009.1/40644_2024_766_Fig5_HTML.jpg) also shows the blue line above red around thresholds 0.58 and 0.80 inside the range claimed for red. No patient benefit was measured by this comparison.

The [public code at the inspected revision](https://github.com/CodeYueHu/Souce_code/tree/3e49edbda36ca9f1a559d84c265398bc1a514f6f) provides useful contrary evidence. Training-based standardization could explain why the signature equation applied to the untransformed Table 2 validation means gives 4.08 and 4.75, above all validation bars in Figure 2. The five selected coefficients in Figure 1 could become four after the stepwise stage. The released extractor fails a static Python parse on line 29. This limits public replay. It says nothing about the file used in the study. The original data are available by request according to the paper.

## A separate progression outcome

[Zhang and colleagues, 2026](https://doi.org/10.1186/s40644-026-01123-8) report **two progressions among three EMC cases**. Progression includes local recurrence and distant spread. The [earlier 34 checks](../../2026-12-16-emc-survival/radiomics/README.md) are part of this assessment and were rerun against the public archive. Shared institution and overlapping dates justify checking for duplication. Restriction to negative-margin limb or trunk resections and differing MRI protocols argue against assuming identical cohorts. Neither adding the rows nor treating them as the same three people is justified.

The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC13798919.1/40644_2026_1123_MOESM1_ESM.docx) adds three checks on the 3 mm claim.

1. In Table S3 the 3 mm region has the highest reported validation concordance among three widths for each sequence. Across Table 2 and S3 the lead over the next width ranges from 0.010 to 0.057. All corresponding intervals overlap. A paired difference requires the same people and comparable events. In a fixed test set of at most 17 non-cellular cases, at most 136 pairs are available. With ordinary half credit for tied predictions, the three FS scores require 104 comparable pairs, while the CE scores permit 39, 78 or 117. Other estimators, averaging or different splits could explain this. The cellular and overall results pass the size check.
2. Figure S1C validation shows a downward step near time 78 missing from S1B and S1D. S3B validation shows one near 59 absent from the [main Figure 4D](https://pmc-oa-opendata.s3.amazonaws.com/PMC13798919.1/40644_2026_1123_Fig4_HTML.webp), both labeled for the combined CE 3 mm predictor. Regrouping alone should preserve event times somewhere across the curves when observation sets, endpoint and time scale agree. These are visual checks. No event is assigned to an individual.
3. Both Figure S2 legends name combined models at 5 mm for FS and 10 mm for CE. Table 2 lists only 3 mm for these combined models. Resolve the model labels and splits before using the curves.

## Verification and next step

[Checks and reader guidance](checks.csv), [coverage](coverage.csv), [source comparisons](passages.csv) and [download receipts](sources.json) record positive and negative checks. The source comparisons use bibliographic records and abstracts where available and selected full texts. They do not certify every cited source. Seven Hu citation leads included three accessible passages. Crossref update queries for the three reports returned no linked notice. OpenCitations and Semantic Scholar returned no Zhang forward records in the retrieved responses. Empty indexes leave room for missed corrections and citations.

Run `python -B check.py` here for offline arithmetic. Add a path to a local directory containing the exact downloaded items under their receipt keys for hash and source checks with python-docx, Pillow, NumPy and SciPy. The image check samples the red staircase within each of 23 intervals on the 734 × 325 image. Plot and legend readings warrant an independent human check. No downloaded code ran. The public-report audit is AI work. Independent human verification and original-data reproduction are pending.

**Next** seek an accessible earlier Hu histology or external validation table. Compare all 13 diagnoses and the external split before inferring any overlap. For both main papers, prioritize linked public releases of cohort assignments, validation predictions and outcome definitions. Keep mixed-cohort performance discrepancies separate from EMC-specific claims.
