---
id: DOC-EMC-ANTIGENS-PHASEONE-20261218
title: Stable disease in three early trials
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Separate the reported duration of disease control from time on therapy and test trial denominators.
scope: Two phase I reports and one phase II report with individual extraskeletal myxoid chondrosarcoma observations.
audience: [external reviewers, maintainers]
---

# Stable disease in three early trials

**Only the idasanutlin paper gives an explicit duration of stable disease for extraskeletal myxoid chondrosarcoma (EMC).** The other two figures give treatment duration. All three reports support individual observations. None establishes a treatment effect, supplies a case-specific fusion result or permits assignment of an individual adverse event to EMC. Distinct trials could have overlapping participants.

## Idasanutlin

[Italiano et al., Clinical activity, paragraphs 21–22](https://pmc.ncbi.nlm.nih.gov/articles/PMC8541972/#Par21) report 696 days of stable disease in TP53 wild type EMC. The 620-day course belongs to leiomyosarcoma. The [online figures](https://pmc-oa-opendata.s3.amazonaws.com/PMC8541972.1/10637_2021_1141_MOESM1_ESM.docx) show the matching wild type sarcoma at the top of S1, with 26 cycles and about 725 days to last dose. S2 measures a proliferation marker in other dosing groups.

- Figure 1C separates 800 mg once daily for five days from 400 mg twice daily. The former label matches S1. Unchanged dosing over 26 full cycles would exceed the maximum cumulative dose in [Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC8541972.1/10637_2021_1141_MOESM2_ESM.docx) by 17,000 mg. Dose changes are possible. The five-day maximum tolerated dose was 500 mg daily.
- [NCT01462175](https://clinicaltrials.gov/study/NCT01462175) confirms 99 enrolled. The 85 in escalation and 85 evaluated for response cannot safely be equated despite S4 note a. Response denominators by schedule sum to 72. Another 13 could come from the food and imaging cohorts, though Methods mentions only safety data for additional cohorts. Keep 26 stable and zero objective responses among 85 evaluable overall.
- [Publisher Table 1](https://link.springer.com/content/pdf/10.1007/s10637-021-01141-2.pdf) retains **2 (20.0%)** with fatal adverse events. Two among 99 gives 2.0%. Of seven deaths during treatment or within 28 days, five were from progression. One fatal embolism was possibly related. Investigators considered the other fatal course unrelated. The table also prints 73.5% for 11 of 15 with grade ≥3 events, which gives 73.3%.

## Spartalizumab

[Naing et al., Figure 2B, PDF p. 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC7073791.1/PMC7073791.1.pdf#page=7) places EMC between head and neck cancer and metastatic renal cell carcinoma. The blue bar indicates 5 mg/kg every four weeks for roughly 3.7 months. The yellow square indicates best stable disease and the black cross indicates progression at last assessment. Therapy could continue beyond RECIST progression under immune criteria. A separate chondrosarcoma label appears farther right.

[Table S4, pp. 5–7](https://pmc-oa-opendata.s3.amazonaws.com/PMC7073791.1/jitc-2020-000530supp002.pdf) supports Table 4 after combining 19 stable and three non-complete, non-progressive assessments. It offers no unique EMC biomarker match. [Protocol amendment 04, pp. 22–24](https://pmc-oa-opendata.s3.amazonaws.com/PMC7073791.1/jitc-2020-000530supp001.pdf#page=22) explains why the later performance status limit of one need not invalidate the earlier participant at two. [Registry results](https://clinicaltrials.gov/study/NCT02404441?tab=results) confirm the phase I response and disease control rates. The eight deaths recorded through 30 days after treatment, four discontinuations due to death and absence of reported fatal adverse events use different definitions. Individual safety coding remains uncertain.

## Anlotinib

[Li et al., Table 1 note a and Figure 3, p. 4314](https://pmc-oa-opendata.s3.amazonaws.com/PMC11443219.1/PMC11443219.1.pdf#page=5) identify one treated EMC. The fifth bar down in panel A shows stable disease for a patient treated about 12–13 months. Panel B has one matching dark maroon bar with roughly 3% reduction. The partial response is synovial sarcoma. Panel C lacks histology labels. No progression or death marker is apparent on the EMC row. Follow-up and censoring for that person remain unknown.

The [supplementary eligibility criteria](https://pmc-oa-opendata.s3.amazonaws.com/PMC11443219.1/ccr-23-3983_supplementary_data_1_suppds1.pdf), article and [NCT03792542](https://clinicaltrials.gov/study/NCT03792542) exclude chondrosarcoma generically. Whether the exclusion covered this distinct soft tissue diagnosis is unclear. Enrollment is explicit. The registry estimates 44, and 40 entered. The historical comparison cannot establish noninferiority. Table 2 implies 23 progression-free survival events against 33 planned. Figure 1 and disposition identify three adverse event discontinuations while Safety and S2 give six. Primary reason and contributing cause might differ.

## Verification

[Checks](checks.csv) distinguish direct observations from mixed population findings. [Coverage](coverage.csv) records scope and remaining uncertainties. Human review Pending. Public metadata checks found no indexed correction in the snapshots. The anlotinib commentary link is a comment. Bibliographic context including an earlier abstract in supplementary reference 4 was screened for overlap. No independent outcomes were taken from those citations. The amended spartalizumab protocol was searched throughout and reviewed for applicable clinical sections. Unrelated protocol procedures and external comparator trials were outside this audit.

From this directory run `python -B check.py` for arithmetic and CSV checks. For file verification use `python -B check.py PATH_TO_CACHE/courses18/raw` with Pillow and pdftotext. Cached files are listed in [trial receipts](../courses18/sources.json) and [publisher receipts](../additions/sources.json). The script checks selected pixels, tables and extracted text. Reviewers should read the color legends, times and endpoint symbols in the originals and resolve the population and event coding questions before reuse.
