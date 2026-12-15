---
id: DOC-EMC-SPALEK-LUNG-SRT
title: Two EMC patients received focused radiation in Warsaw. Which sites were treated?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Separate lung treatment, best local response and eventual local progression in the Warsaw radiation series.
scope: Spałek et al. 2022, all 13 attached files, one linked trial and checks across published tables.
audience: [external reviewers, maintainers]
---

# Two people with EMC received radiation. Their treatment sites remain unknown.

[Spałek et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8848098/#table1-17588359211070646) list two people with extraskeletal myxoid chondrosarcoma (EMC) among 117 with soft tissue sarcomas. Five chondrosarcomas appear separately among 24 bone sarcomas. All 141 received stereotactic radiotherapy (SRT) in a retrospective series from 2010–21. The paper gives no individual molecular confirmation for the two EMC cases. Its lung illustration shows **myxoid liposarcoma**, a different diagnosis.

The [spreadsheet of local progressions, S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC8848098.1/sj-xlsx-11-tam-10.1177_17588359211070646.xlsx) has just two rows for lungs. Both show progressive disease as the best local response. One lists undifferentiated pleomorphic sarcoma. The other, **“Chondrosarcoma”**, uses the label from the bone section of Table 1. There is no basis for reclassifying it as EMC. Absence of a named EMC failure cannot establish success. The two patients' treatment sites, earlier growth, measurements after treatment and distant outcomes are unresolved.

## What can be recovered for all sarcomas?

- [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8848098/#table2-17588359211070646) gives 133 lung procedures and 100 elsewhere. One plan may cover multiple targets. Several procedures within three months count as one cycle. The 53 patients with repeated procedures and 30 with repeated cycles therefore need not be the same count.
- The 133 lung procedures require **at least 47 and at most 133 people** by the procedure counts per person. Adding each person's maximum capacity from largest down reaches 133 at the 47th. One person has five non-lung progression entries in S3. If these represent five distinct procedures, reserving those slots in every possible capacity group raises the minimum to 49. These bounds use selected totals only.
- S3 accounts for all **19 local progressions in 15 people** in the Results. Two followed 133 lung procedures and 17 followed 100 procedures elsewhere. Five of the latter belong to one person. These counts ignore differing follow-up, repeated treatments and deaths. They cannot measure a survival benefit. Seven of the 19 rows show stable disease as the best response before eventual progression. The paper used RECIST 1.1 for local response and defined local progression within the planned target volume. It reports 163 distant progressions separately.

### How many treated lung sites responded?

[Supplementary Table S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC8848098.1/sj-xlsx-13-tam-10.1177_17588359211070646.xlsx) reports the treated site and best local response separately by indication. Use the numerical columns unchanged while the labels are in question.

| S5 column | Procedures | Lung | Complete or partial response, all sites | Possible lung responses using S5 |
|---|---:|---:|---:|---:|
| D | 84 | 37 | 28 | 0–28 |
| E | 127 | 96 | 49 | 18–49 |
| F | 22 | 0 | 5 | 0 |

Only 31 of the 127 procedures in E were outside the lungs. At least 18 of its 49 responses must therefore be in the lungs. Together these totals allow **18–77 lung procedures** with a response. If S3 and S5 share procedure and indication coding as printed, six non-lung procedures in E had stable or progressive disease at best. That leaves only 25 places outside the lungs for the 49 responses, narrowing the range to **24–77**. These are arithmetic limits for mixed sarcomas under the selected constraints. They do not count tumors, distinct patients or EMC responses.

## Which numbers require clarification?

The [journal PDF, pp. 6–7](https://pmc-oa-opendata.s3.amazonaws.com/PMC8848098.1/PMC8848098.1.pdf) and XML agree. The supplementary tables differ.

| Item | Table 2 | Supplement |
|---|---:|---:|
| Oligometastases, limited metastatic disease | 84 | 127 in S5 |
| Oligoprogression, limited growth during systemic treatment | 127 | 84 in S5 |
| Stable disease | 139 | 137 in S5, plus two with no data |
| Systemic treatment during SRT | 112 | 113 entries in S1 |
| Systemic treatment after SRT within three months | 16 | 15 entries in S1 |

The reasons given for avoiding surgery in Table 2 add to 13 + 60 + 11 = 84, consistent with its oligometastasis label. Yet S3 has five procedures with progressive disease as best response in oligoprogression and four in oligometastases, matching S5. Swapping only the S5 headings would leave room for four of those five. The three localized progressive cases were local recurrences. [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC8848098.1/10.1177_17588359211070646-fig2.jpg) gives patient counts for the survival model, a different unit. Preserve both versions pending clarification.

Both response tables yield 82 objective responses in 233 procedures (35.2%). Excluding the two S5 missing entries gives 82/231 (35.5%). They cannot simply be called stable. [S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8848098.1/sj-xlsx-9-tam-10.1177_17588359211070646.xlsx) lists regimens, with 133 entries across three sheets. Whether entries and procedures correspond one to one needs checking.

A separate labeling issue affects interpretation of the survival models. [Table S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC8848098.1/sj-docx-12-tam-10.1177_17588359211070646.docx) calls the analysis multivariate. Its pulmonary hazard ratio of 0.12 for time to local progression matches Table 3's univariate analysis. The text says site correlated with dose and was left out of the multivariate analysis. Do not present this as an adjusted effect of treating lung disease.

## Verification and next step

We checked the three main tables, figures, all five supplemental tables including every sheet, and all eight supplemental figures. S2 covers toxicity. Figures S1–S8 cover timing, survival, dose or systemic treatment without a named EMC outcome. The separate [OligoRARE record](https://clinicaltrials.gov/study/NCT04498767) lists estimated enrollment of 200 and no results in the retrieved version. It cannot supply participants or outcomes for this series. Crossref's update query returned zero. A Europe PMC request timed out. The Figshare query returned an empty list. These checks do not rule out other data or notices.

[Plan](plan.txt) · [Extracted totals](indications.csv) · [Original links, dates and digests](sources.json). Run `python -B check.py` for the arithmetic or append a raw directory named by receipt keys for PDF, XML, table and registry checks with Poppler and openpyxl. Figure transcription is an AI visual check. Independent human verification remains pending.

Prioritize confirmation of which indication had 96 lung procedures, whether two missing responses were coded as stable, and how many of the two EMC patients actually had lung irradiation. Seek a public site-by-histology table with dates and response categories. Keep the mixed results out of EMC treatment estimates.
