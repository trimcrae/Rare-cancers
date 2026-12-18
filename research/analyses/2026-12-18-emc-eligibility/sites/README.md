---
id: DOC-EMC-REG27-20261218
title: What can two SEER studies establish about EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check disease definitions, clinical denominators, survival and supporting citations.
scope: Two US registry analyses and two linked abstract checks.
audience: [maintainers, external reviewers]
---

# What can two SEER studies establish about EMC?

[Liu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9303001/) give **23 lung-positive registrations among 164 assessed for distant disease at diagnosis**. The denominator excludes many of the 459 registrations labeled extraskeletal myxoid chondrosarcoma (EMC). The 99 assessed for nodes are a separate branch. [Almoiliqy et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8110404/) give **356 locoregional myxoid chondrosarcomas with no verifiable EMC count**. Keep the original outcomes of the second study in mixed context. Its clinical references directly address EMC.

These are extensions of [sites-01–15](../../2026-12-16-emc-diagnosis/sites/checks.csv) and [perisurg-35–43 and 48–49](../../2026-12-18-emc-antigens/perisurg/checks.csv). Retain those checks, including the nodal subtraction and treatment discrepancies. Both originals and all identified applicable material were reviewed. Recommend full AI review credit for both, Tier 1. No independent human verification. Published selections remain uncertain even after checking the registry documentation. The study periods overlap one another and [Wagner](https://pubmed.ncbi.nlm.nih.gov/32856598/). No patient linkage or pooled estimate.

## Registry labels and survival

Liu's Figure 3B shows a broad adult age distribution. S1 separates 9231 from myxosarcoma 8840. The [SEER site validation list](https://seer.cancer.gov/icd-o-3/sitetype.icdo3.20220429.pdf) places 9231/3 in the bone sections and skips it on the connective tissue page 213. Page 1 calls for review of other combinations. This later reference cannot invalidate Liu’s nonbone records or confirm molecular diagnoses. [SEER 18](https://seer.cancer.gov/data-software/documentation/seerstat/nov2020/) supports 2000–2018, with distinct [variable windows](https://seer.cancer.gov/data-software/documentation/seerstat/nov2020/seerstat-variable-dictionary-nov2020.pdf) for nodal staging and organ metastases.

Figure 5E’s EMC trace appears to remain above half over its visible range. A threshold of ten cases for plotting would leave more subtypes if applied to all lung-positive records. Restriction to one recorded site is plausible. The graph cannot resolve who qualified. S2’s 54% at ten years belongs to the broader survival analysis. No risk table supports a precise late lung survival estimate.

The surgical study cites the [November 2018 release](https://seer.cancer.gov/data-software/documentation/seerstat/nov2018/). Its 18-registry case listing permits 1975–2016 with varying entry years. The introduction’s 2017 endpoint conflicts with that release and the Methods. The [record description](https://seer.cancer.gov/data-software/documentation/seerstat/nov2018/TextData.FileDescription.pdf) identifies **all three** quoted ranges as broad morphology recodes. A narrower filter may have been applied. Even a bone primary does not settle identity, as [Finos](https://pubmed.ncbi.nlm.nih.gov/28249774/) describes three molecularly supported cases. Seek saved histology, site, stage and survival filters, vital status, recode definitions and model output before clinical reuse.

For radiotherapy the published cells give Pearson P = .00951. Replacing 119 by the binary complement 199 yields .59769, near the printed .596. The conclusion about statistical significance depends on which cells were used. Chemotherapy fits .002 with 295 as complement. These are sensitivity tests. Neither repair is established. In [Geyer](https://pmc.ncbi.nlm.nih.gov/articles/PMC2949372/) the rarity threshold has independent textual support and cardiac involvement is described as exceedingly unusual. The precise passage in ref 22 remains unavailable. No study-specific estimate of EMC surgical benefit follows.

## Source trail

[Checks](checks.csv) and [coverage](coverage.csv) separate direct labels, mixed results and secondary statements. [Kilpatrick](https://pubmed.ncbi.nlm.nih.gov/9149016/) and [Amer](https://pubmed.ncbi.nlm.nih.gov/31498474/) receive abstract checks only. Reopen both as clinical leads for full-text review. Wiley PDF or full pages returned 403 for Kilpatrick, Amer and Hisaoka. Elsevier ScienceDirect and API routes for Halcrow PII S1877117316300813 were blocked at the proxy. Retrieve the chapter via DOI 10.1016/bs.pmbts.2016.10.001 to resolve attribution.

[Receipts](sources.json) reuse archived originals and supplements. Crossref updates queries returned zero and Europe PMC core records showed no linked correction for either study. Rechecked 19 open citing articles for Liu alongside [the earlier downstream audit](../../2026-12-16-emc-diagnosis/additions/checks.csv), including the lymphadenectomy and pulmonary endpoint transfers. Six records lacked a PMC identifier and PMC13184750 returned 404 at the version 1 XML route. Both surgical citing articles use leiomyosarcoma context. No direct transmission of the EMC estimates identified in reviewed passages. Repeat citation and correction searches before synthesis.

Run `python check.py` for the arithmetic or append the public raw directory to verify hashes, article counts, clinical margins, survival strata and supplementary rows.

## How many people could support the final lung survival step?

**The plotted line is too imprecise to recover the starting number.** The [original PDF, page 6, Figure 5E](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2022.890040/pdf) shows a dark green EMC line remaining just above half. A few people may determine that level. The upper yellow-green line belongs to a different disease.

Table 1 and the supplement support at most 23 lung-positive EMC registrations if the graph uses the same records. Prior check sites-13 gives 17–19 with lung alone if the four recorded sites cover all 25 with distant disease. Both 19 and 23 as starting sizes can produce the four horizontal levels we could follow. Extra patients can leave observation before the first visible drop. Earlier steps are obscured.

[The calculation](steps.py) uses the PDF at 486 dpi with crop origin (1190, 2130). Read the four stroke centers at rows 319.5, 358.5, 418 and 499 against survival 1 at row 214.5 and 0.5 at 521, approximately 0.83, 0.77, 0.67 and 0.54. Repeat with each reference shifted independently by −1, 0 or +1 pixel. These are nine discrete calibrations. Allow censoring between losses and ties, assume ordinary unweighted Kaplan–Meier estimation and no delayed entry. Every death among r under observation multiplies the current survival fraction by (r−1)/r. Consecutive factors can encode a tie. Search all decreasing integer sequences up to 23 that visit the four bands. Multiple event times between bands are allowed. Count a sequence once across calibrations. Counts of solutions have no probability interpretation.

| Reading tolerance | Compatible sequences | Implication for final visible drop |
|---|---:|---|
| ±3 pixels | 66 | All fit one death among five then at risk. The preceding drop fits one among eight. |
| ±4 pixels | 183 | Other paths enter, all requiring 23 initially. Interpreting at least two small marks between the first two clear drops as separate censors leaves 132 sequences, all with one among five at the last drop. |
| ±6 pixels and at least three such censors | 318 | 27 alternatives to the single death among five remain. |

The stroke is roughly seven pixels thick. These tolerances stress the reading and do not estimate confidence intervals. The small marks near crop x = 345, 375 and 436 could help if their meaning is confirmed. The graph has no subtype risk table, explicit time unit or key for those marks. **Five is a conditional reconstruction.** Request starting counts, site selection, censor times and a risk table before quoting any precise landmark. No new clinical error assigned.
