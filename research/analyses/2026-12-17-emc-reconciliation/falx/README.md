---
id: DOC-EMC-RECONCILIATION-FALX-20261217
title: Which patients had the reported recurrence and which cases share a diagnosis?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check historical falcine case identity, downstream treatment comparisons and mixed cranial reports.
scope: Two Rashed records, Salcman, Gavrilov, Cai, Quiroa Rodriguez and Lu.
audience: [external reviewers, maintainers]
---

# Which patients had the reported recurrence?

A reader of the [Russian falcine case review](https://www.mediasphera.ru/issues/zhurnal-voprosy-nejrokhirurgii-imeni-n-n-burdenko/2021/1/1004288172021011087) could think the recurrence rate after radiation alone was 44%. In the matching mixed cranial chondrosarcoma review the published rate for that group was **19%**. The 44% belonged to surgery alone. None of those rates can be assigned to extraskeletal myxoid chondrosarcoma (EMC).

## Exact comparisons for a second reader

- In Gavrilov et al., find the paragraph beginning “Пятилетняя безрецидивная выживаемость”. The comparison immediately before reference 31 identifies the first group as “только лучевое лечение” (radiation alone) and gives 44% versus 9%. [Their reference 31, treatment results and Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3795514/) compares **mortality**, 25% after surgery alone versus 9% after both. [Their reference 13, treatment results and Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037109/) reports **recurrence**. Its first comparison is surgery alone versus combined. Its last is radiation alone versus combined. Direct copying between papers cannot be established.

| Modality in reference 13 | Patients reported | Recurrence reported |
|---|---:|---:|
| Surgery alone | 161 | 44% |
| Radiation alone | 46 | 19% |
| Surgery with radiation | 325 | 9% |

The label changes the apparent difference from 35 to 10 percentage points. These are published estimates from selected reports. The treatment groups cover 532 of 560 people. Avoid reconstructing event counts from the printed percentages. For example, 33% in Figure 4's grade III comparison cannot be a simply rounded count out of eight. Check evaluability, time horizon and censoring. The grades do match the discussion percentages. References 13 and 31 may overlap substantially.

- Two paragraphs earlier, “при типичном подтипе ХС” assigns three progression and three survival percentages to conventional tumors. Compare every number with [reference 20, Results](https://pubmed.ncbi.nlm.nih.gov/29783007/). The actual cohort was **16 mesenchymal cases**, with progression-free survival as the first endpoint. The terms for relapse and progression may also differ. The cited [radiosurgery abstract](https://pubmed.ncbi.nlm.nih.gov/29033377/) supports the 88.9% progression-free estimate. Verify the remaining figures from its tables.
- The Russian table lists 26 case rows from 21 previous reports and the index case. The only expressly myxoid row cites [Salcman](https://pubmed.ncbi.nlm.nih.gov/1513440/) and gives no outcome. The new patient's grade I diagnosis and seven months without recurrence belong to a different row. The 1992 event remains unresolved. Do not vote between eight and ten months using secondary tables.

## Two records for a likely shared case

The [AJRMS PDF](https://www.ajrms.com/articles/Primary%20Intracranial%20Myxoid%20Chondrosarcoma%20%20A%20case%20report) carries a 2018 issue date but a 2017 publication line. Compare [the other DOI](https://doi.org/10.5455/jihp.20170726091652), [its issue archive](https://www.ejmjih.com/archive/ejmjih-volume-5-issue-4-year-2017.html) and [Selvaraj Table 1, reference 22](https://pmc.ncbi.nlm.nih.gov/articles/PMC8426030/). The 2017 citation is to JIHP. Its attributed clinical sequence matches AJRMS. See falx-03–05 for the fingerprint. Preserve both records and avoid an extra patient pending the missing original. No conclusion about publication conduct.

AJRMS p 46 says chordomas lack vimentin. Published findings in [ten chordomas](https://pubmed.ncbi.nlm.nih.gov/1703453/) and [three classical chordomas](https://pubmed.ncbi.nlm.nih.gov/1712838/) directly contradict a categorical negative. [Reference 8](https://pubmed.ncbi.nlm.nih.gov/2436434/) addresses other markers. This limits one discriminator without overturning the reported diagnosis. Figures 1–3 show selected images and stains. There is no reported NR4A3 result.

## What the mixed studies can establish

[Cai et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10288519/) report only one EMC, case 7. The Discussion assigns two molecular findings to case 3. Compare Table 2, Results, Figure 3E and the later sentence on copy number in that paragraph. These point to **case 10**, a spindle cell sarcoma, for PBRM1 and SMARCB1. Confirm with the specimen map. [Four public runs](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA978484) cannot resolve patient assignment. See falx-26–39, falx-65 and [actual citing passages classified by reference](passages.csv). A later BAP1 statement preserves the case 3 result. A retinoblastoma citation uses this sarcoma paper outside its population. No inspected passage establishes repetition of the PBRM1 switch.

The apparent surgical survival advantage changes with time. Assume Table 5 times start at surgery and surviving patients are censored at last contact. Omit three cases without outcomes. Gross total removal has one death at month three among seven. Subtotal removal has four observations, a censor at seven, deaths at 13 and 15, then a censor at 24. At month 12 the illustrative Kaplan–Meier estimates are 86% and 100%, respectively. At month 15 they are 86% and 33%, with just two and one patients still under observation. These conditional calculations test the unqualified comparison. The paper presents no such curve. All three followed grade 3 cases died. Group selection, missing follow-up and tumor type prevent attribution to surgery.

[Quiroa Rodriguez et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13489216/) discuss explicit EMC cases in references 7–9. Their own tumor has conventional and myxoid descriptions without molecular confirmation. Figures 7–8 show a temporal abnormality and a smaller sellar focus. Position, timing, enhancement and postoperative changes limit any treatment comparison. In the postoperative antibiotic sentence the stated weight-based amount and the fixed amount disagree. This flags a reporting question only. The administered amount and any clinical effect remain unknown.

[Lu et al.](https://doi.org/10.11648/j.rs.20230801.13) remain pending for subtype. [Archived pp 11–15](https://web.archive.org/web/20231019202034id_/https://article.sciencepublishinggroup.com/pdf/10.11648.j.rs.20230801.13.pdf) and a later capture agree byte for byte. Compare four versus six weeks and mixed changes in Table 2 with the [EORTC scoring manual](https://www.eortc.org/app/uploads/sites/2/2018/02/SCmanual.pdf). A physical function gain and symptom relief can coexist with unchanged reported emotional and cognitive scores. No inference of tumor response.

## Audit and handoff

[Checks and reading guidance](checks.csv) | [Coverage](coverage.csv) | [Dated approach](plan.txt) | [Source receipts](sources.json)

Read with [historical-19](../../2026-12-16-emc-survival/historical/checks.csv), [headneck-47 and 51](../../2026-12-17-emc-comparisons/headneck/checks.csv) and [cranial-01–13 and 27](../../2026-12-16-emc-diagnosis/cranial/checks.csv). Reuse the same Salcman course, Cai site, cohort, assay and case roots. The Qin combination-treatment check addresses attribution, leaving the previous follow-up discrepancy open. No additional independent patients or error counts follow from overlapping checks.

AI source examination only. Human review pending, including Russian terminology. Full report coverage proposed for AJRMS, Cai with its linked earlier case audit, and the secondary contributions of Gavrilov and Quiroa Rodriguez. Lu eligibility, the missing JIHP report and Salcman full text remain open. No image-based rediagnosis. The Crossref update filters for seven records including both Salcman DOI routes returned no updates. This cannot exclude unlinked notices. OpenCitations returned zero edges for both Rashed records, Lu, Gavrilov and Quiroa Rodriguez despite the explicit Selvaraj reference. Separate PMC passage searches matter. See the exact URLs, cached public sources and failed retrievals in the receipts. Recheck at synthesis.

Run `python -B check.py` here for the ledger and arithmetic. With lxml, Poppler and the retained public files, run `python -B check.py /path/to/raw` for hashes, JATS, publisher HTML, PDF and index checks. Use receipt keys as filenames. Changing online results need a dated refresh. Next obtain the original 1992 dated case narrative and the 2017 JIHP text. Have a Russian reader verify the two wording changes and a pathology reviewer independently map the case 3 and 10 results before synthesis.
