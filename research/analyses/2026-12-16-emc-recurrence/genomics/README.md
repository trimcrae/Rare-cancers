---
id: DOC-EMC-RECURRENCE-GENOMICS-20261216
title: Can the reported disease control rate be reproduced?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Verify the treatment and disease control denominators and the interpretation of genomic findings.
scope: Nakata's hospital cohort of 136 sarcoma patients, its three EMC cases, supporting files and selected downstream uses.
audience: [maintainers, external reviewers]
---

# Can the reported disease control rate be reproduced?

**The treatment table supports disease control in 8 of 11 assessed patients (72.7%) using the usual definition. The paper reports 81.8%, which requires 9 of 11.** These figures combine several sarcomas. The three patients with extraskeletal myxoid chondrosarcoma (EMC) all took pazopanib. Their reported best responses still add up to one partial response and two cases of stable disease. No individual lung measurements or pretreatment growth data are given.

[Nakata et al., 2025, DOI 10.1002/cam4.71098](https://doi.org/10.1002/cam4.71098) retrospectively reviewed patients undergoing reimbursed comprehensive genomic profiling at their Japanese hospital between November 2019 and October 2024. The [earlier Okayama analysis](../../2026-12-15-emc-profiling/panels/README.md) addressed treatment totals, progression-free survival and overlap with a national study. This follow-up tests the response arithmetic, related analyses and downstream use. It is a targeted AI check after screening. The individual table rows were read against both [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12320126/) and the [journal PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC12320126.1/PMC12320126.1.pdf#page=8).

## What could explain the missing case?

Table 2 reports best overall response. Under the usual definition, complete responses, partial responses and stable disease count as disease control. A minimum duration requirement could reduce this count. There is no separate operational definition of disease control in the methods.

| Table 2 population | Complete | Partial | Stable | Progressed | Missing |
| --- | ---: | ---: | ---: | ---: | ---: |
| EMC | 0 | 1 | 2 | 0 | 0 |
| Other diagnoses | 0 | 3 | 2 | 3 | 1 |
| Total | 0 | 4 | 4 | 3 | 1 |

- The three progression results belong to leiomyosarcoma, osteosarcoma and undifferentiated sarcoma. The unassessed row is a different osteosarcoma patient taking pazopanib. The abbreviation OS here denotes osteosarcoma.
- Excluding that blank gives 8/11. Including it gives 8/12 if uncontrolled or at most 9/12 (75%) if controlled. Among denominators 1 through 13, only 9/11 rounds to 81.8%. Adding the blank as controlled while retaining eleven in the denominator would require dropping another patient or a counting mistake. The paper does not establish what happened.
- Response alone checks to within rounding precision. Four partial responses give 36.36%, consistent with truncation to 36.3%. A different endpoint, analysis cutoff or response listing might explain the control discrepancy. Keep 72.7% labeled as a **table-based reconstruction**. Do not overwrite the published estimate. Count its repetitions in the abstract, §3.4 and Discussion once.

The [prior audit](../../2026-12-15-emc-profiling/panels/README.md) supports 12 treated and 11 assessed despite 13 reported elsewhere. The three EMC patients are included among the 12. Time to progression is listed as 43.3 months for one and not reached for two. The response corresponding to 43.3 months is uncertain. Progression-free survival starts at genomic testing, whereas §2.10.1 measures best response from treatment initiation. Two non-EMC progression times (0.9 and 1.2 months) are shorter than six weeks, the specified scan threshold. Earlier clinical progression or a different clock could account for this. Dates are needed.

## Other checks that matter for interpretation

- **Genomic findings.** Tables S6 and S7 each support three EMC cases. Table S11 counts one detection among one EMC tested by the combined panel and two among two tested otherwise. Both orders of the EWSR1 and NR4A3 pair appear in Table 1 and S11. The treatment table groups all three together. There is no patient key to infer transcript direction or link a fusion to the response. Across all translocation-related sarcomas, S11 supports 5/6 versus 5/30 and two-sided Fisher P = 0.00347. This compares different patient groups. It cannot show superior detection within EMC.
- **Diagnosis.** Section 3.2 gives three revisions among 136 (2.2%), including one newly classified EMC. Discussion page 10 gives 2.8% twice. The original unspecified sarcoma is not a fourth EMC. [A subsequent case report, Discussion ref 19](https://pmc.ncbi.nlm.nih.gov/articles/PMC13259740/#B19) correctly repeats 2.2%.
- **Treatment selection.** [S14](https://pmc-oa-opendata.s3.amazonaws.com/PMC12320126.1/CAM4-14-e71098-s012.docx) gives 2 younger and 10 older recipients versus 1 and 11 in §3.4. Only the former matches the stated Fisher P = 1.00. Neither split describes 11 assessed people. [S13](https://pmc-oa-opendata.s3.amazonaws.com/PMC12320126.1/CAM4-14-e71098-s006.docx) gives 52 potentially druggable cases across five breakdowns, supporting Discussion's 38.2%, while §3.4 reports 53 (39.0%) after panel review. The initial C-CAT count is a separate stage. Ask whether review stage or versions explain this difference.
- **Overall survival.** Figure 3 and §3.5 report three-year survival of 83.3% versus 48.0% (P = 0.42) in 44 advanced patients. The identical intervals of 53–100% exclude the second estimate. The plot supports the two central values. At 36 time units the dashed lines read approximately 27–98% and 28–65%. These are graphical checks, not proposed exact replacements. On the 1567 × 1173 embedded image on page 9, x = 252–1449 spans 0–60, y = 889–167 spans 0–1. Read the plateau near x = 970, assuming months. The risk table starts with six and 38. S5 lists 43 with no prior chemotherapy in the entire cohort. Confirm the subgroup definition. The retrospective comparison from testing cannot establish a treatment effect and may favor patients who survived long enough to receive treatment.

The [check register](checks.csv) also covers discrepant age and sampling counts and two molecular subgroup percentages. For [30 supplemental comparisons](fisher.csv), 28 two-sided Fisher tests match printed precision or threshold. Table S9 gives P below 0.001 for RB1, versus 0.00147 from the counts. S13 prints 0.049 versus 0.049755. Truncation could explain the latter. These are AI checks of aggregate results. Do not infer a frequency of errors in the literature.

## Verification and handoff

The [source log](sources.json) records the archived XML, freshly retrieved journal PDF and all 16 supplemental files, matching the earlier hashes. Files numbered 006, 007, 008, 002, 009 and 012 correspond to S13, S5, S6, S7, S11 and S14. Crossref's updates search and PubMed's linked records showed no correction. Wiley HTML access failed. Of six OpenAlex citation links, three had verifiable citation passages. The [skin cancer letter](https://pmc.ncbi.nlm.nih.gov/articles/PMC12962143/) and [national analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC12775561/) cited background or panel details. None of those three repeated the disputed disease control figure. Two routes returned 403 and one was a repository page without a verified passage.

Run `python -B check.py` offline or `python -B check.py ../raw` with openpyxl and the local archive. The latter checks source hashes, response rows and supplement counts. The figure and citation readings require independent review. Next compare the 11 assessments and missing row against the exact disease-control definition, treatment dates and data cutoff. Until those are known, preserve the EMC outcomes separately and withhold the pooled control estimate from clinical comparisons.
