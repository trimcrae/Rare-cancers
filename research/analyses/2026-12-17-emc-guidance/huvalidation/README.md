---
id: DOC-EMC-GUIDANCE-HUVALIDATION-20261217
title: Where did the extra 32 lung classifications come from?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Test the provenance of a mixed sarcoma histology table and identify which prediction results reached readers.
scope: Two public Hu preprints, related clinical reports and selected downstream uses.
audience: [external reviewers, maintainers]
---

# Where did the extra 32 lung classifications come from?

**An earlier two-hospital series has exactly the counts that are hard to explain in the later study.** The earlier table lists one person with extraskeletal myxoid chondrosarcoma (EMC) and lung metastasis and two with EMC and no lung metastasis recorded. We cannot tell which hospital contributed them. The evidence does not establish a lung risk for people with EMC, the accuracy of MRI in this subtype or a treatment effect.

## Testing a specific explanation

The [previous audit](../../2026-12-17-emc-outcomes/marginscan/README.md) established a 32-person excess in [Hu 2024](https://doi.org/10.1186/s40644-024-00766-9) and hypothesized an external sample. We located two public reports with the same seven authors and matching data, posted on [13 April](https://www.researchsquare.com/article/rs-1515519/v1.pdf) and [14 April 2022](https://www.researchsquare.com/article/rs-1544374/v1.pdf). Read each as a separate document and link the apparent series once. Both Table 1s are on page 3. Table 2 spans pages 5–6.

| Population | With lung metastasis | Without | Total |
|---|---:|---:|---:|
| Training in both preprints and 2024 Table 1 | 35 | 47 | 82 |
| Internal validation in both and 2024 Table 1 | 17 | 23 | 40 |
| Primary subtotal | 52 | 70 | 122 |
| External validation in both preprints | 15 | 17 | 32 |
| Both preprint Table 1s and [2024 supplement S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11376009.1/40644_2024_766_MOESM1_ESM.docx) | 67 | 87 | 154 |

The match extends to **all 26 histology counts**, including the EMC row. All 100 common count-and-percentage entries for 25 baseline categories across four primary groups match, even the four unusual percentages in tenderness and hardness. The earlier external set has 14 of 15 lung positives with poorly defined tumor edges and 6 of 17 negatives with well-defined edges. This exactly matches the prior audit's prediction from the rounded external margin score. Margin here describes appearance on the scan. It says nothing about how widely to operate.

There are reasons to stop short of claiming identity. Recruitment starts in July 2017 but ends in December 2021 in the preprints and March 2021 in the later study. The [single-sequence journal abstract](https://pubmed.ncbi.nlm.nih.gov/36433749/) agrees with preprint Table 4 on all nine areas under the curve (AUC), both cohort sizes and five selected features. The 2024 study uses two sequences and four features. Its initial submission preceded the preprints. We cannot assign direction of table reuse, verify individual linkage or certify which tables made it into the single-sequence journal article. Exact overlap and the correct 122-person histology breakdown require direct confirmation.

## Which performance number should a reader trust?

AUC measures how often a person with the outcome receives a higher score than someone without it, with half credit for a tie. It differs from the fraction correctly classified at a chosen cutoff.

| Source | What is printed | Best-supported reading |
|---|---|---|
| Both preprints, Abstract vs Table 4 and Figure 4A | Training imaging score .864 vs .894 | The plotted steps, table and subsequent journal abstract support .894 for the imaging score. The .864 belongs to the internal combined model. |
| Both preprints, Discussion vs Table 4 | Combined scores .894 to .918 | Training .918, internal .864, external .843. Differences from the imaging-only score have P values .0715, .337 and .535. Improvement remains uncertain. |
| [De Angelis 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10914656/), Table 1, Hu row citing reference 14 | External combined .800 | The journal abstract gives .843 combined and .800 for imaging alone. This is a distinct attribution error. |
| Hu 2024, Table 3 and [Figure 4B](https://pmc-oa-opendata.s3.amazonaws.com/PMC11376009.1/40644_2024_766_Fig4_HTML.jpg) | Internal combined .894 with limits .759–.975 vs plotted .867 | The published limits also reproduce around .867 under the calculation below. The original predictions still matter. |
| [Shah 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12650643/), section 3, reference 41 | .894 vs .666 for the tumor edge alone | Repeats the 2024 table. Either estimate is higher than .666. Count this as transmission of the same uncertainty. |

**Independent quantitative check.** Under an empirical curve without ties, read the number of true positives along each horizontal step between successive false positives. For the two-sequence validation graph this gives 339 of 391 ordered pairs. Calculate each positive's fraction of negatives ranked below it and each negative's fraction of positives ranked above it. Divide the sample variance of each set of fractions by its group size and add. The square root gives the usual DeLong standard error, 0.055185. The area 0.867008 plus or minus 1.96 standard errors gives **0.758845 to 0.975170**. Both printed endpoints match on rounding. Applying the same calculation to the six imaging and combined curves in each preprint recovers all six areas and all twelve limits. These are useful checks on the method but share underlying reports. Asymmetric intervals, ties and a different prediction run remain possible. No formal correction was located.

**Other checks that affect interpretation.** Both preprint Figure 2 captions reverse the lung labels relative to the in-plot keys and the actual group sizes. Under the key the first two ordered bar tallies reproduce the imaging curves, while the external bars suggest 208 pair credits versus 204. This last comparison depends on the plotting order. In Table 4 the validation columns duplicate a sensitivity heading. If the first rate is specificity and both rates use the same cutoff, the external imaging and combined models each classify 27 of 32 correctly. Printed accuracies are .531 and .625. Seek thresholds before revising these numbers. The blue imaging curve also overtakes the combined model at some thresholds in Figure 5.

## Related records and limits

- The lung share of about 90 percent in both introductions also appears in [Deng](https://pmc.ncbi.nlm.nih.gov/articles/PMC7222598/), introduction, references 4–6. Those lead to two osteosarcoma reports and [a study selecting patients for lung surgery](https://pubmed.ncbi.nlm.nih.gov/26339728/). That chain does not establish a site distribution across all soft tissue sarcomas. The frequency itself remains open.
- [Yu 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11077743/), Supplementary Material 1 Table S2, lists an apparent misspelling of EMC, three training, three hospital validation and zero public archive cases. Confirm the label. [Crombé 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11161510/), Table 1, lists six in training and none in testing. Four with RNA data form a subset. Preserve the study links and distinct endpoints. These rows give no EMC-specific performance estimate.
- [Yue's public correction](https://doi.org/10.1007/s11307-022-01761-x) concerns equal contribution. The [parent](https://doi.org/10.1007/s11307-022-01751-z) now carries that note. OpenCitations groups the two PubMed IDs together. Three shared citations refer to the parent DOI. The [supplement](https://static-content.springer.com/esm/art%3A10.1007%2Fs11307-022-01751-z/MediaObjects/11307_2022_1751_MOESM1_ESM.docx) has distinct label questions in Tables S3 and S6. Full text is needed to judge EMC scope.

## Reproduction and next review

Both April reports were checked through the final figure on page 12. The 2024 Hu comparison extends the earlier audit. Other reports have targeted checks only. These are AI readings pending human verification. See [coverage](coverage.csv), [claim comparisons](checks.csv), [citation uses](passages.csv) and [source receipts](sources.json). The search used public title leads, Research Square version pages, Crossref metadata and update filters, PubMed cited-by, Semantic Scholar and OpenCitations. Failed requests and negative index searches cannot establish absence. No additional preprint supplement was identified.

Run `python -B check.py` for the aggregate calculations. With the local receipt files, `python -B check.py /path/to/raw` also verifies hashes, source tables, key passages, bar colors and the 2024 curve. This mode uses NumPy, SciPy, lxml, python-docx, Pillow and Poppler. Preprint Figure 4 step coordinates are manual readings in the script. Re-read them independently.

Next obtain the full single-sequence journal tables, then seek a public hospital-by-histology cross-tab and fitted predictions or methods clarification. Until then, keep the reports linked, the discrepant estimates visible and the three EMC entries unallocated across hospitals.
