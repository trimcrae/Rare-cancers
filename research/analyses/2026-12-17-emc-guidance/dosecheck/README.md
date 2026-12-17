---
id: DOC-EMC-GUIDANCE-DOSECHECK-20261217
title: Lung spread, relapse after surgery and historical case labels in three EMC case reports
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check individual clinical histories and trace their use in later EMC reviews.
scope: Three case reports with secondary claims and a focused extension of the 2025 review audit.
audience: [external reviewers, maintainers]
---

# What changes when we return to the cases?

[Findings and reader guidance](checks.csv) cover three clinical reports cited by the [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/). Each combines observations on one patient with statements about other patients. The distinction matters most for lung metastases, recurrence and tissue diagnosis.

| Published claim | What can be supported | What to preserve or check |
| --- | --- | --- |
| [Lubana, Discussion ¶2, ref 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC4492482/) says all ten patients in Saleh developed lung metastases. | [Saleh's abstract](https://pubmed.ncbi.nlm.nih.gov/1451062/) says “all patients but one” and separately mentions the only patient without known metastases. That gives **9 of 10**, a reduction from 100% to 90% for this particular series. | A small historical series cannot set an individual patient's risk. Verify against the full original before synthesis. The 2025 review cites another source for its pulmonary range. |
| Lubana's title and abstract treat the breast masses as metastases from the foot tumor. | The last Case Report paragraph and [Figure 12](https://pmc.ncbi.nlm.nih.gov/articles/PMC4492482/#f12-amjcaserep-16-406) also call the biopsies “poorly differentiated mammary carcinoma”. Morphological similarity is reported. The EWSR1 result concerns the foot workup. | Keep the authors' interpretation flagged. Neither site-specific molecular confirmation nor resolution of the conflicting labels is available. [A later breast report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9248243/) and the 2025 review carry the breast attribution. They supply no new confirmation for this patient. |
| [Romañach, Table 1 row 26](https://pmc.ncbi.nlm.nih.gov/articles/PMC5474342/) records no recurrence at 13 months. | [Betz, ref 28](https://pubmed.ncbi.nlm.nih.gov/16528507/) describes early local recurrence in the second patient, removal of that recurrence and subsequent remission. The first patient had myxoma. [Fidele, Table 1 ref 38](https://pmc.ncbi.nlm.nih.gov/articles/PMC6933961/) lists recurrence and survival. | Distinguish recurrence at any time from disease status at last contact. The abstract does not establish exact months or a contemporary EMC diagnosis. |
| [Li, Case report and Fig 1B](https://pmc.ncbi.nlm.nih.gov/articles/PMC10498572/) describe a periosteal finding on opposite sides. | Surgery and the gingival mass are right-sided. The imaging paragraph says left and the caption says right for the reaction. | Verify orientation with source imaging. The discrepancy alone cannot change the recorded operation. |
| Li describes NR4A3 rearrangement as exclusive to EMC. | [Another tumor series](https://pubmed.ncbi.nlm.nih.gov/36469101/) reports this finding in 38 of 52 salivary acinic cell carcinomas. [The underlying alteration can differ](https://pubmed.ncbi.nlm.nih.gov/30664630/). | Interpret the test in the clinical and microscopic context. A rearranged locus alone leaves the fusion partner open. The case diagnosis used several findings together. |

Lubana's Figures 6 and 7 deserve particular care. The measured increase from 0.8 to 1.6 × 1.1 cm concerns a **subcutaneous** nodule behind the shoulder blade. The new lung nodule measured 4 mm. Figure 7 compares vertebral images, with the later study shown first. There is no serial lung measurement there. Chemotherapy was discussed and declined. This case contributes no treated lung response.

## Why the counts cannot be pooled

The [34-row comparison](rows.csv) checks Romañach's table against available source descriptions. Row numbers refer to the table and reference 0 denotes the index case. Among the 34 rows, six say yes to recurrence, 16 say no and 12 omit the answer. Changing only the Betz row to reflect any previous recurrence gives seven yes and 15 no. This sensitivity calculation describes the table. Follow-up differs, some rows lack an exact site, the first is a [metastasis from a foot primary](https://pubmed.ncbi.nlm.nih.gov/273676/) and several older diagnoses need confirmation. The child in the last row had an involved margin, local spread despite radiation and death after about a year.

Li's Figure 5 includes 48 ages, 47 known sexes and 47 sites. The printed percentages reproduce with one sex unavailable. The nearest tenth for the male-to-female ratio is 1.6 from 29/18. Its source tables overlap, so the 2025 review's joint citation of Li and Fidele does not provide independent estimates. For example, the same child appears again in Fidele's Table 1. The same age reversal also occurs in both older tables, 94 versus [49 in Deik](https://pubmed.ncbi.nlm.nih.gov/19711588/). The ledger retains the earlier interval-30 root. Li's underlying rows remain unavailable, preventing a defensible change to those bars.

## Review extension and replay

A separate AI reading of [both printed columns on page 12](https://doi.org/10.1007/s00432-025-06316-5) reproduced the [previous unit and timing checks](../../2026-12-17-emc-outcomes/rtcases/README.md). Each gives 120 then 100 mg/m² of cisplatin and reduction after two cycles. [Honda, Treatment ¶2 on page 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890794/) reports 120 mg/body/course then 100 mg/body, thrombocytopenia after two courses and reduction after three. Figure 5 shows five cisplatin administrations without amounts. No third-course amount or conversion can be verified. Keep rtcases-01 and rtcases-02 as existing findings. These values are historical transcriptions only.

Table 4 received five further registry comparisons. [NCT05836571](https://clinicaltrials.gov/study/NCT05836571) lists progression-free survival as primary and response as secondary. [NCT02180867](https://clinicaltrials.gov/study/NCT02180867?tab=results) lists 10, 11, 10, 49, 48, 6 and 6 participants starting in seven groups. This reconciles with 140 total across diagnoses. No EMC response denominator follows. Historical status checks returned HTTP 403. For [Qiu](https://doi.org/10.1017/s1460396914000284), OpenAIRE identified a closed record, Europe PMC returned zero DOI hits, and CORE was rate limited. No full schedule recovered. Keep the 2025 review partial, including open marker source comparisons.

[Coverage](coverage.csv) records all observed sections, tables and figures of the three case reports, including uncertain and compatible results. No supplement was listed in the three PMC version 1 manifests. Crossref update queries and PubMed linked notices did not reveal a correction of these three reports. [Citing passages](passages.csv) separate inspected uses from index links returned by PubMed, Semantic Scholar and OpenCitations. Searches may miss other records. Selected images allow comparison with captions, without independent clinical interpretation. Independent human verification is pending.

Run `python -B check.py` here for the local count and consistency tests. Supply the [source cache](sources.json) directory as an argument for SHA-256 checks, primary text anchors, registry results and PDF layout comparisons with Poppler's `pdftotext`. Manual reads of the table images and Figure 5 bars require separate visual verification. Next check the original Saleh and Betz reports against the two event counts, and compare [Kim's Case Report and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC2626806/) for the different chromosome numbers shown for an unperformed test before accepting a pediatric EMC classification.
