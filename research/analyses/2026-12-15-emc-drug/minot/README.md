---
id: DOC-EMC-MINOT-THIS-20261215
title: Which pazopanib patients contributed to the three-month analysis?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check the strength of the EMC exposure evidence and the denominator of the published association.
scope: Minot-This et al., Pharmaceutics 2022, 14, 1224 and linked records.
audience: [maintainers, external reviewers]
---

# Which pazopanib patients contributed to the three-month analysis?

**The cohort appears to include EMC. Its results cannot tell us how those patients did.** A second finding emerged during the count check. The main crude exposure result fits 92 patients under a conventional analysis, despite the table heading of 95. The same three-person gap is visible in the survival graph. These are reasons to verify denominators before reusing the paper. Neither gap identifies an EMC patient.

## Who was treated

In [Minot-This et al.](https://doi.org/10.3390/pharmaceutics14061224) §§2.1–2.4 and 3.1, patients at Cochin-Port Royal in Paris received pazopanib for metastatic or unresectable sarcoma, December 2013 to October 2020. The study required at least one steady-state plasma measurement after at least 15 days. [Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9231369/#pharmaceutics-14-01224-f001) shows 124 eligible minus three lost to follow-up, two without samples and one desmoid tumor. Of 118 included, 23 bone sarcomas were excluded from the 95 soft-tissue sarcoma patients analyzed. Initial dose counts sum to 95.

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9231369/#pharmaceutics-14-01224-t001) names extraskeletal myxoid chondrosarcoma only in the baseline “Other” footnote. This is evidence of reported representation among treated patients, stronger than eligibility alone. No separate number, case-level diagnostic verification, pretreatment growth, lung disease, concentration, lesion measurement, overall response or outcome is linked to EMC. The seven subtype rows sum to 88 (28 + 14 + 12 + 8 + 7 + 6 + 13). The footnote repeats four named rows totaling 33. The seven-count shortfall and ambiguous grouping preclude assigning the 13 to a specific diagnosis or confidently restoring the missing categories.

The primary endpoint was progression-free survival at three months, counting progression or death from treatment start. The authors used RECIST 1.1 for measurable disease or a clinical assessment with retrospective confirmation. Imaging was recommended every three months. Prior progression was not stated as an entry criterion. Median progression-free survival of 3.3 months and the adjusted odds ratio of 4.21 (95% CI 1.47–12.12) for low estimated day-15 trough concentration apply to mixed sarcomas. Neither measures lung shrinkage or establishes a treatment target for EMC.

## An unreported denominator is plausible

[Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9231369/#pharmaceutics-14-01224-t002) and [Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9231369/#pharmaceutics-14-01224-f003) both say 95. The overall survival graph starts with 40 below and 52 above 27 mg/L. Its legend uses **>** where Table 2 uses **≥**. We cannot tell whether values at the cutoff, missing measurements, different analysis populations, or reporting choices explain the difference.

The following is an exploratory aggregate reconstruction. It assumes ordinary unweighted logistic regression with positive integer cells and two-sided log-Wald intervals. Section 2.5 specifies logistic regression but leaves the interval algorithm unspecified. For cells a, b, c, d in row order, enumerate all totals through 95, testing ad/bc and its interval using the square root of the sum of the four reciprocals as the standard error on the log scale. Match printed precision, allowing rounding ties. Then check the two-sided Wald p-values.

* The published crude result of 3.09 (1.31–7.28) permits four tables. All total 92, with 40, 41, 51 or 52 events. Requiring a common total and event count with the bone and node rows leaves 41 or 51.
* Using the graph's 40 and 52 as group sizes leaves **24/40 versus 17/52**, or 41 events. The same split of events and non-events emerges without using the graph. With one three-level histology variable, a shared reference and group ceilings of 28, 14 and 53 from the full cohort, only 14/28 leiomyosarcoma, 4/13 synovial and 23/51 remaining match both crude odds ratios and all four interval endpoints. The 51 is a modeled comparator spanning multiple histologies, distinct from the printed 13.
* At 41/92 the following additional candidate counts reproduce their respective crude odds, limits and p-values. The counts are inferred and serve only as consistency checks. The published BMI and albumin labels differ between Tables 1 and 2.

| Table 2 contrast, in printed order within each pair | First group | Reference |
|---|---:|---:|
| Initial dose | 22/41 | 19/51 |
| Bone metastasis | 18/29 | 23/63 |
| Lymph node metastasis | 20/33 | 21/59 |
| Performance status | 15/23 | 26/69 |
| Body mass index | 25/44 | 16/48 |
| Albumin | 34/78 | 7/14 |
| Neutrophil/lymphocyte ratio, first group capped at 40 per Table 1 | 12/38 | 29/54 |

Previous lines of therapy **cannot** be fit at 41/92. A possible subset gives 15/35 versus 25/56, totaling 40/91. Grade applies to only 65 at baseline and admits 21/34 versus 10/28. The continuous dose-per-weight term has no two-group reconstruction. The reduced denominators need confirmation, as do rounding, grouping, model choice and any missingness. These checks neither recover the adjusted model sample nor prove the same patients contributed across analyses.

## Source coverage and decision

On 15 December 2026, checked the report for myxoid, chondrosarcoma, NR4A3, EWSR1, lung, pulmonary, baseline growth and progression, including tables and figures. The [original plan](plan.txt) concerns diagnosis and outcome linkage. The arithmetic audit arose from discrepant counts and is exploratory. [Source receipts](sources.json) record exact requests, dates, status and file hashes.

- **Evaluated** the [publisher article](https://www.mdpi.com/1999-4923/14/6/1224), [PMC XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC9231369.1/PMC9231369.1.xml) and [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC9231369.1/PMC9231369.1.pdf), including figure artwork on pages 2, 5, 7 and 9. Data availability points to the article. The [PMC inventory](https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC9231369.1/) has article files and four figures. No separate supplement surfaced.
- **Evaluated** DOI links via Crossref, OpenAlex, DataCite and Figshare. Crossref's [preprint metadata](https://api.crossref.org/works/10.22541/au.164916726.61084520/v1) confirms the same study and 95 plus 23 split. [HAL](https://hal.science/hal-05409860) metadata lists one journal PDF. No linked dataset or Crossref update was found in the queries checked. These records supply no independent cohort. The earlier [34-patient exploratory study](https://doi.org/10.1158/1078-0432.CCR-17-1873) cited in the introduction is a possible overlap. Do not add its patients.
- **Unavailable evidence** includes the full [Authorea preprint](https://doi.org/10.22541/au.164916726.61084520/v1) and HAL mirror via tested routes (403). Europe PMC database-link and supplement calls timed out. These failures cannot establish absence of further material.

Run `python -B check.py` here for offline enumeration from [the transcription](table2.csv). With saved inputs named by receipt key, `python -B check.py /path/to/raw` also verifies hashes, source rows, metadata and attachment inventory. Graph numbers require visual review. This was AI-assisted checking without independent human review.

**Disposition.** Retain a mixed-cohort clarification lead. No EMC response estimate, treatment advice, added patient or stand-alone paper follows from it. The decisive next evidence is a published analysis flow giving day-15 availability, exact equality handling, per-model denominators and subtype totals. Separate EMC-linked baseline and serial scans would be required to change the lung assessment.
