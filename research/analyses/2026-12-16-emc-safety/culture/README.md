---
id: DOC-EMC-SAFETY-CULTURE-20261216
title: A protein comparison reverses within one paper
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test molecular labels, the directions in Figure 6 and four survival panels.
scope: Aloy and colleagues, links to a second supplier record, original study supplements and 12 later citations. Experimental evidence only.
audience: [external reviewers, maintainers]
---

# Which treatment group showed more red staining?

**The Results reverse the direction described in the abstract and Discussion.** In [Aloy et al., pp. 6667–68](https://pmc-oa-opendata.s3.amazonaws.com/PMC9793741.1/PMC9793741.1.pdf#page=13), read the last sentence describing PTX3 staining next to [Figure 6B](https://pmc.ncbi.nlm.nih.gov/articles/PMC9793741/#f0006). Results identify high protein expression after combined treatment and its absence after radiation alone. In the printed image, the radiation-only row has more prominent red staining than the combination row. The abstract reports a decrease and the Discussion says staining confirmed the decrease.

**Use the narrower observation.** The displayed radiation-only section shows more red than the displayed combination section. There is one example per group. Raw images, acquisition settings, unambiguous group labels and additional samples would be needed to infer a difference between groups. A coding mistake in the figure itself remains possible. The study did not measure a reduction in human metastases.

[The PDF check](check.py) compares the frequency of red pixels between rows in the stain and merged columns at three intensity thresholds and three crop margins. This checks the displayed image only. The separate RNA graph in panel A has PTX3 central marks around 809, 1,520 and 417. These support the reported 1.9 and 3.7 ratios after rounding. RNA and protein are different measurements. A second discrepancy affects why only one protein was examined. The authors describe the other three genes as below 150 counts in all groups, yet the combined group's MYO5C central mark is approximately 165. The caption calls the marks medians, while the Methods discuss means. Verify the original summary and scale.

## What is known about the model?

[ECACC](https://www.culturecollections.org.uk/products/celllines/generalcell/detail.jsp?refId=94042258&collection=ecacc_gc) reports a muscle source in a woman with lymph node and lung metastases. That is donor history. **The identity of H-EMC-SS as an EMC model remains disputed.** The study's mouse results carry the same uncertainty as its cell experiments.

[Cellosaurus](https://www.cellosaurus.org/CVCL_1238) points to [Gartrell et al., Figure 2A](https://pmc.ncbi.nlm.nih.gov/articles/PMC8571037/#F2). They report no detected EWSR1 translocation. Unlike the different-bank comparison in the [earlier audit](../../2026-12-16-emc-systematic/laboratory/README.md), both studies now under comparison name ECACC. The publisher's [S2A row 10](https://doi.org/10.1158/1535-7163.22522201.v1) supplies catalogue number 94042258. Matching suppliers cannot prove identical lots or rule out other NR4A3 partners. No specific alternative diagnosis follows.

The [S1B database table](https://doi.org/10.1158/1535-7163.22522204.v1) groups row 300 as bone and chondrosarcoma. This coding does not establish site of origin. Rows 334 and 540 with similar initial letters are lung adenocarcinoma models. The six publisher files were retrieved through the [Figshare record set](https://api.figshare.com/v2/articles?resource_doi=10.1158%2F1535-7163.MCT-21-0089) after the PMC file route failed. [Receipts](sources.json) include file checksums, bank data, registry searches and the original posted article.

## Do the survival figures support the text?

The study endpoint includes euthanasia at a specified tumor volume. [Figures 4 and 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC9793741.1/PMC9793741.1.pdf#page=11) mark the end of observation. The analysis assumes the published group sizes applied, events occurred on integer days, and other than end-of-study censoring there were no earlier losses. Survival paths with unknown censoring need not determine unique event histories. In particular, the end of a line is never counted as an event.

| Panel and PDF path | First time at or below half, days | Log-rank p | Gehan–Breslow p |
|---|---|---:|---:|
| 4C | 87 vs 56 | 0.03745 | 0.03251 |
| 4D black | 94 vs 108 | 0.61544 | 0.60934 |
| 4D dark gray | 101 vs 108 | 0.42396 | 0.43693 |
| 5D | 196 vs 130 | 0.02719 | 0.03310 |
| 5E | 179 vs 182 | 0.75672 | 0.90607 |

The first pair of published medians checks out. The Methods set one star at p below 0.0332, while the Figure 4 caption uses 0.05. Both reconstructed 4C tests meet the caption threshold. The weighted test alone meets the stricter one. No definite significance error follows. The Discussion's reference to mean survival cannot be checked without a time horizon or complete follow-up.

[Vector paths](curves.csv) identify nine traces by zero-based drawing number in the archived PDF using PyMuPDF. The two 4D contrasts share a reference. The code checks the paired edges of each drop against day coordinates and the printed group-size grid. In the dashed panel it checks ink inside each expected drop, including the two larger jumps. It uses pooled risk-set weights of one or the total at risk, with hypergeometric variance for ties. These remain conditional reconstructions. Compare individual event and censor times before assigning either test to a published symbol.

## What traveled?

[All eleven PubMed citing records and one additional Europe PMC record](passages.csv) were traced, including two numeric ranges. The additional [ACS article](https://doi.org/10.1021/acsabm.6c01528) is pending. OpenAlex reported a larger count but the listing request was rate limited. The Crossref update filter returned no linked notice. No claim of exhaustive coverage follows.

- [Reference 59](https://doi.org/10.3390/ph18020154) follows the lower-protein reading. It treats a change in spread as a possibility. The [reference 49 apoptosis comparison](https://doi.org/10.3390/ph18040519) fits another panel.
- [Table 5, reference 218](https://pmc.ncbi.nlm.nih.gov/articles/PMC12853762/#Tab5) places both lines and four enhancement ratios beside an in vivo label. The paper includes mice, but the ratios come from cell experiments. Only one line supplied the mouse tumors. The value 1.2 refers to the fractionated exposure. [Reference 27](https://doi.org/10.1038/s41598-023-41991-9) preserves the cell distinction but misspells the author's name.
- The exact trial acronym query returned zero studies. We found no verified match among eight AGuIX records and 95 broader musculoskeletal and related candidates. A PubMed search dropped the quoted phrase. The [numbered trial](https://clinicaltrials.gov/study/NCT02820454) concerns brain metastases. Other registries and later titles remain open. A repeated trial rationale cannot establish EMC enrollment.

[Plan](plan.txt) · [Checks](checks.csv). Run `python -B check.py` offline and add the raw source directory for figure and source verification. Next, have an independent reader transcribe the image labels and Results before reading the abstract and evaluate the original staining data if released. This is an AI check.
