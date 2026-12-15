---
id: DOC-EMC-MICHIGAN-LUNG-HISTORY
title: Six treatment histories in the Michigan genomic study
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Link treatment dates and lung observations within the study and check two disputed durations.
scope: Davis et al. 2017, Table 1 and all six histories in Supplementary File 1.
audience: [external reviewers, maintainers]
---

# What happened in the lungs before and during treatment?

**One history describes lung growth before a drug combination and again at the scan that led to stopping rapamycin.** A second describes several lung nodules enlarging by roughly 40% on follow-up with no new nodules. Neither gives a growth rate or a measured reduction in the same lung lesions after treatment. In a third history the time between starting and stopping pazopanib differs substantially from the main paper.

Read [Davis et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/#T1) alongside the [Word supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC5400622.1/oncotarget-08-21770-s002.docx). Search for the printed keys with an underscore in the attachment, e.g. MO_1381. The [publisher's file list](https://www.oncotarget.com/index.php?journal=oncotarget&page=rt&op=suppFiles&path%5B%5D=15568&path%5B%5D=) calls the second download “Supplementary File 1”. The first download is a one-page pointer.

## Lung disease and the treatment timeline

- **MO-1381.** Bilateral lung nodules appeared on CT in March 2008. A lung biopsy in May supported metastatic extraskeletal myxoid chondrosarcoma (EMC). September 2009 chest CT described nodule growth and a growing thigh mass. Cyclophosphamide and rapamycin started in November 2009 in a clinical study. During radiation to the thigh from November 2011 through January 2012, cyclophosphamide was held and rapamycin continued. In June 2014, growth in lung nodules led to stopping rapamycin. The calendar difference of 55 months agrees with the table for rapamycin. The table gives 24 months of cyclophosphamide. We cannot establish whether it resumed after radiation. The case history does not show 55 months without disease progression, serial lung sizes, or the contribution of either drug.
- **MO-1088.** Shoulder surgery was followed by surveillance. Chest CT on 24 October 2012 reported several existing pulmonary nodules had grown by approximately 40%, without new nodules. The reference scan date, dimensions and method of combining lesions are missing. A lung biopsy followed on 20 November. The Discussion reports 13 months of stability in an unnamed person taking pioglitazone for diabetes. Do not infer identity or a drug effect from a shared condition.
- **MO-1023.** CT described bilateral nodules around 5 mm. There was small but definite lung growth in October 2009. Laser treatment and resection in November 2010 and further right-lung procedures in October 2011 left documented residual disease on the left. The history does not supply paired dimensions.
- **MO-1180.** Lung nodules and disease elsewhere were documented in February 2012. Following progression, palliative radiation included the left hilum in March–April 2013 and other sites. June imaging showed extensive progression. The effect on the treated chest site is unresolved.
- **MO-1222.** Subcentimeter lung nodules were observed in August 2001. Numerous nodules were seen in August 2008. The first described drug regimen included a doxorubicin-containing cycle alternating with ifosfamide and etoposide. Imaging 58 days after the August start showed progression after two total cycles. Progression was again reported after four cycles of dacarbazine. A subsequent R1507 trial ran from 5 March to 25 November 2009 for this participant, who came off study because one nodule enlarged. The surrounding sentences discuss lung surveillance but the enlarged nodule's site and size are unspecified. The start is within the [published R1507 enrollment window](https://pmc.ncbi.nlm.nih.gov/articles/PMC7009782/). Do not add another participant to the [11 in the registry](../../2026-12-13-emc-audit/r1507/README.md) or infer a formal best response from time on study.
- **MO-1582.** June 2014 chest imaging described bilateral lung nodules up to 1.7 cm. The history records starting pazopanib for progression, stopping for progression and then giving two doxorubicin cycles in January–February 2016. On 3 March 2016 the history notes progression on doxorubicin. Progression sites are unspecified. The research biopsy is described as pleural nodal, while Table 1 calls it lung. Keep that specimen distinction unresolved.

## Two numbers to check before reuse

| Published entry | Check against the attachment | Decision |
|---|---|---|
| MO-1582, pazopanib for 2 months | October 2014 start and December 2015 discontinuation are 14 calendar months apart. No interruptions are described. | Keep both values. Ask whether a date, duration or the definition of exposure differs. Calendar span cannot establish uninterrupted dosing or benefit. |
| MO-1088, survival since diagnosis 20+ years | The attachment dates the first noted shoulder mass to May 2011, with diagnosis described afterward. The article appeared in February 2017. If this was the initial presentation, even six years had not elapsed by publication. | Check time origin, dates and row alignment. An earlier unreported diagnosis or a date shift is possible. Do not replace 20 with an inferred duration. |

The six printed survival entries are 7+, 20+, 4+, 13+, 23+ and 2+ years. Their displayed numbers have a median of ten, matching the reported median follow-up. The discrepancy could therefore matter for the cohort summary. The printed numbers alone do not establish how follow-up was calculated. This is a **human verification candidate**, with no proposed numerical correction.

## Source and retrieval implications

The [previous lung screen](../../2026-12-13-emc-lung-outcomes/search/decisions.csv) classified the article as tissue evidence. Retain its exclusion from paired quantitative lung measurements and add the dated histories to qualitative evidence. This is a reanalysis of a [previously retrieved attachment](../../2026-12-12-emc-lung/methods.md), with shared specimens across reports. The article reports fusion support for all six cases. One sequencing sample had poor RNA quality and the authors relied on archived tissue. A fusion name in the Word report cannot verify the biopsy assayed. Tumor board suggestions do not establish drug exposure. No additional treatment trial with a verifiable best overall response follows.

AI checks matched the [publisher PDF](https://www.oncotarget.com/article/15568/pdf/) and both supplements byte for byte to the PMC copies, inspected the rendered table and extracted the Word histories by published key. Clinical details are summarized without reproducing raw records. The targeted PubMed search returned seven reports, the separate R1507 search three and Europe PMC listed 21 citations. These are discovery records. No linked correction appeared in the Crossref update search. Other studies and associated trial documents remain incompletely checked. The article and supplement are two representations from one team, with no independent adjudication.

[Plan](plan.txt) · [Treatment and timing inputs](histories.csv) · [Source URLs, queries and hashes](sources.json). Run `python -B check.py` for offline checks or supply a source directory to recheck the original tables, attachment and metadata. Month differences use year and month labels without assuming exact start or end days. Next check dated updates and study-level reports for the combination and R1507. Require an explicit study link before merging observations. A human reader should compare the two disputed rows with the supplement before any correspondence.
