---
id: DOC-EMC-MIMIC27-20261218
title: Which methylation controls recur in the sarcoma classifier?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Link nine controls across reports and distinguish two fusion controls from a revised diagnosis.
scope: Three diagnostic studies and selected citations.
audience: [maintainers, external reviewers]
---

# Which methylation controls recur in the sarcoma classifier?

**All nine primary extraskeletal myxoid chondrosarcoma (EMC) controls recur in the classifier reference set.** The [skin tumor study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6375211/) lists nine EMCS rows in [Additional file 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6375211.1/13569_2019_113_MOESM1_ESM.xlsx). Internal identifiers match [the other 2019 series, S1 rows 82–90](https://static-content.springer.com/esm/art%3A10.1007%2Fs00432-019-02895-2/MediaObjects/432_2019_2895_MOESM1_ESM.xlsx). Every comparison agrees on sex, age band, site including two unknowns, primary status and 450k platform. This supports specimen reuse with high confidence. Only the second workbook supplies precise ages and chip positions.

| Skin study ID | Other 2019 S1 row | [2021 reference sample](https://pmc-oa-opendata.s3.amazonaws.com/PMC7819999.1/41467_2020_20603_MOESM4_ESM.xlsx) |
|---|---|---|
| 92336 | 82 | 422 |
| 92322 | 90 | 935 |
| 78734 | 83 | 651 |
| 78344 | 84 | 665 |
| 78342 | 85 | 666 |
| 78340 | 86 | 667 |
| 78338 | 87 | 668 |
| 78336 | 88 | 669 |
| 78332 | 89 | 670 |

The additional pelvic EPIC specimen in the ten-case series is absent here. Count ten profiles across these three reports. No matched array position appears in validation. The [earlier classifier review](../../2026-12-16-emc-diagnosis/methyl/) covers the distinct initial EMC diagnosis revised to sclerosing epithelioid fibrosarcoma. No per-case fusion or follow-up can be assigned to the nine. Fig 1 shows separation in this set. It cannot establish diagnostic sensitivity.

Recommend full AI audit for PMID 30809375 under [amendment 3](../../2026-12-16-emc-systematic/protocol.md), with Tier 1 review for original clinical presentation data. This resolves the overlap question in [specimens18](../../2026-12-18-emc-antigens/specimens18/). Skin comparison discrepancies concern specimen status, 9p loss and an unmatched amplification plot, alongside the earlier platform issue. Confirm the sample roster and raw calls before correcting published numbers. These issues do not change the EMC count.

## Two reports remain partial

- [Wang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3235801/) include two molecularly supported EWS-CHN tissue controls. The fitted positive examples and the HEY1-NCOA2 mesenchymal discovery are separate. Recover S1, S2 and the original array records to check individual identifiers and any scores.
- [Huang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5006943/) describe a suspected EMC revised to proximal-type epithelioid sarcoma. Retain the caution about regional deletion and keep this case out of EMC outcomes. [Earlier checks](../../2026-12-18-emc-antigens/lineages/) document NR4A5 in the table versus NR4A3 in the narrative and uncertainty over the cited mutation and transcript descriptions. Obtain the probe list and [Kohashi full text](https://doi.org/10.1097/PAS.0b013e318161781a). No direct molecular exclusivity inference follows from the staining series.

[Checks](checks.csv) extend prior work. [Coverage](coverage.csv) records selected citing passages and missing evidence. No linked corrective notice emerged. AI review only, human adjudication pending. Run `python check.py` offline or add the source directory argument with openpyxl installed for digest and row checks. [Receipts](sources.json) retain original cache timestamps. HTTP 200 on PMC supplement links includes HTML responses. Candidate Wiley routes returning 403 do not establish the filenames.
