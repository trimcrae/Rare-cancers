---
id: DOC-EMC-SPALEK-SYSTEMIC
title: Can drug records resolve the two radiation groups?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test the disputed group labels using counts by diagnosis and timing of systemic therapy.
scope: Supplemental Tables S1, S3 and S5 and Figure S8 of the Warsaw radiation study.
audience: [external reviewers, maintainers]
---

# Can the treatment records identify the group?

**The 84-procedure group fits recent drug treatment more closely than the 127-procedure group. Neither label can be settled from these counts.** [Spałek et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8848098/) define oligoprogression as limited growth during active systemic therapy after at least one scan showing stable disease or better. [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8848098/#table2-17588359211070646) reports 127 radiation procedures for this reason. [Supplementary Table S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC8848098.1/sj-xlsx-13-tam-10.1177_17588359211070646.xlsx) reports 84. Which version is right matters for interpreting the lung counts in the [companion analysis](../realrt/README.md).

## A conditional check

[Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8848098.1/sj-xlsx-9-tam-10.1177_17588359211070646.xlsx) counts systemic regimens by diagnosis before, during and after radiation. Assume each entry represents a distinct radiation procedure, diagnosis groups are identical in S1 and S5, and the three timing categories are mutually exclusive. We tested the two columns separately. Each range is the possible number of procedures that could have a matching entry, based on those totals alone.

| Regimen window in S1 | Entries | Column D, 84 procedures | Column E, 127 procedures |
|---|---:|---:|---:|
| All three windows, including up to three months before or after | 133 | 26–83 | 32–96 |
| Before or during | 118 | 23–82 | 23–90 |
| During only | 113 | 21–82 | 20–87 |

For example, S5 lists 15 synovial sarcoma procedures in column E. S1 has only four matching entries across all three sheets. At least 11 procedures therefore lack a match. The other shortfalls are two for Ewing sarcoma, six for osteosarcoma, seven for sarcoma without further specification and five for undifferentiated pleomorphic sarcoma. **At least 31 of 127** would lack a match. In column D the minimum is **one of 84**, in the unspecified sarcoma category. No comparison identifies which procedures belonged to the two patients with EMC.

For each diagnosis, allocate its regimen entries across the three S5 columns within their reported capacities. The greatest possible overlap with a column is the smaller of its size and the regimen count. The smallest is the excess of that count over capacity elsewhere, bounded below by zero. Sum the bounds over diagnoses. The [code](check.py) also enumerates the allocations independently. The endpoints for different columns need not be attainable simultaneously.

## What could change the interpretation?

- If we ignore diagnosis labels and retain only the 133 entries, either column can be covered in full. Entries may represent regimens, repeated treatments or patients counted differently across sheets. The main table and S1 disagree by one on timing. The definition concerns when a tumor grew. That growth could have occurred more than three months before radiation. A drug started after radiation need not be the one taken at progression. An unmatched entry cannot establish absence of treatment.
- As a narrower sensitivity check, assume the yes/no chemotherapy fields in [S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC8848098.1/sj-xlsx-11-tam-10.1177_17588359211070646.xlsx) refer to the same broad window and drug classes. All five oligoprogression rows in this list of local failures are marked yes. Four of eight oligometastasis rows and one of six local rows are marked yes. Using only these indicators as additional constraints allows 29–83 matches in D and 34–94 in E with the printed S5 headings. Reversing those headings gives 28–79 and 38–96. The latter test ignores the separate disagreement that a swap introduces for best response. Neither calculation validates an assignment.
- [Figure S8](https://pmc-oa-opendata.s3.amazonaws.com/PMC8848098.1/sj-png-8-tam-10.1177_17588359211070646.png) compares survival with and without systemic treatment among oligometastatic patients. Its curves supply no group denominators. A patient may have several radiation procedures.

[Plan](plan.txt) · [Nine diagnosis groups](diagnoses.csv) · [Receipts](../realrt/sources.json). In the extract, OP means oligoprogression and OM means oligometastases. S3 diagnoses absent from the eight named S5 categories were assigned to Other. Recurrent, postoperative and unresectable primary cases were grouped as localized. Run `python -B check.py` offline or append the raw source directory from the companion analysis for workbook and hash checks with openpyxl. AI review only. The decisive next evidence would be a procedure table linking indication, diagnosis and systemic treatment dates, with an explicit definition of the counting unit.
