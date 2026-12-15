---
id: DOC-EMC-LEE-LINDSAY-UNITS
title: How lung outcomes change when counted by patient or by tumor
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check two radiation series against two reviews and a later surgical cohort.
scope: Lee, Lindsay, Armington and selected local control and survival entries.
audience: [external reviewers, maintainers]
---

# Counting people separately from lung tumors

**Neither lung radiation report identifies extraskeletal myxoid chondrosarcoma (EMC) explicitly.** A newer study incorporating the earlier Florida cohort lists one EMC patient under surgery alone. None of these reports links an EMC diagnosis to measured lung shrinkage or growth before radiation.

## Lee 2023

[Lee et al., Methods and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC10105948/) cover Seoul National University Hospital and Korea Cancer Center Hospital, 2011–2021. Table 1 lists two patients with chondrosarcoma without specifying the subtype. The authors count local failure when a treated tumor regrows or a new lesion arises inside the treatment volume. They count a patient as having local failure if any treated tumor fails. Time starts at that tumor's treatment or the person's first treatment, respectively.

| Local control | One year | Two years | Three years |
|---|---:|---:|---:|
| Per tumor, eight events, Figure 1 and Table 5 | 100% | 88.3% | **73.6%** |
| Per patient, six events, Figure 2A | 100% | 84.6% | **78.1%** |
| [Kretzschmar supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/mmc5.docx), Lee row, LC SBRT column | 100% | 84.6% | **78.1%** |

Three of the eight events occurred in one patient with leiomyosarcoma. The [review Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC12804006/) cite Lee as reference 32 and give a three-year range of 78.1–98.5% described as per metastasis. That range excludes Lee's per-tumor value. [Singh Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/#T1) reproduces the per-tumor values. Clarify the unit of analysis and recalculate the range on consistent endpoints. This discrepancy alone cannot establish any change in treatment effectiveness.

[PDF p. 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC10105948.1/PMC10105948.1.pdf) and Table 1 in XML give 20, 8, 6, 4 and 1 patients treated for one through five lesions respectively. These sum to 39 people but imply **75 treated lesions**. The abstract, Table 2 and the 19 rows of the [only supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC10105948.1/13014_2023_2255_MOESM1_ESM.docx) support 71 tumors analyzed. The study excludes tumors without follow-up scans and describes shared treatment plans for close nodules. Neither detail quantifies the difference. The data statement directs requests to the corresponding author.

Table 2 counts 42 complete responses, nine partial responses, 13 stable lesions and seven progressive lesions at last follow-up. The seven progressive lesions and eight time-to-event failures need not coincide because the definitions differ. Three-year freedom from progression anywhere in the lung was 22.7%, distinct from either measure of local control.

## Lindsay 2018

[Lindsay et al., abstract, Results and Tables 1, 3 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5901828/) cover a Florida series from 2005–2014. One patient is listed as having chondrosarcoma, another as clear cell and another as dedifferentiated chondrosarcoma. Table 3 includes one chondrosarcoma in the second-round group. No EMC subtype can be assigned.

- **New lung metastases.** The abstract reports 20 patients (27%). The Results and Table 3 give 12 of 44 patients (27%), treated for 20 new nodules. Twenty of 44 would be 45%. All 12 had initially controlled targets. Five underwent a third round for six more nodules.
- **Local growth.** The Results give six failures in four patients and print a denominator of 177. The abstract and Tables 1 and 5 give 117. Six failures among 117 leave 94.9% controlled, compared with 96.6% using 177. Failure meant any subsequent growth on CT. The four people with failures had other reported histologies. Control does not require shrinkage.
- **Timing.** Lee Table 5 labels Lindsay's 95% a crude rate. The Kretzschmar supplement gives 95% at one year. Singh Table 1 gives 87% at both one and two years. [Lindsay Figure 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC5901828.1/SARCOMA2018-9132359.004.jpg) lacks exact numerical estimates and counts at risk. Ask which values were extracted from the curve and which were calculated from totals.
- **Overall survival.** [Lindsay PDF p. 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC5901828.1/PMC5901828.1.pdf) gives **82% at two years** and a median of **63.3 months**. Figure 1 says from diagnosis without specifying which diagnosis. [Singh Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/#T1) prints 63.3% for two years. [Singh Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC12136686/#F5) uses 0.82, agreeing with Lindsay. No change to the pooled estimate follows from that table discrepancy alone.

## How much overlap with Armington 2025?

[Armington Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC12701755/) explicitly combine 75 people with the 44 previously reported by Lindsay, then exclude 20. Assuming 119 distinct starting records, **24 to 44** of the earlier group remain among 99. The exclusions are not assigned to a source group. Do not add these studies as independent series.

All histology rows in [Table 1, PDF p. 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12701755.1/PMC12701755.1.pdf) sum to 37 receiving both modalities, 34 surgery alone and 28 radiation alone. The single EMC row is surgery alone, distinct from a separate extraskeletal mesenchymal diagnosis. If radiation histories are carried forward consistently, that EMC case cannot be from Lindsay's irradiated cohort. This extends the [prior surgical check](../../2026-12-13-emc-response/benchmark/README.md) without adding a new patient.

## Scope and checks

Three PubMed searches returned six distinct records. A separate [Seoul comparison](https://pubmed.ncbi.nlm.nih.gov/39680241/) names Asan Medical Center in its affiliations and does not establish shared cases. Europe PMC citations to Lindsay independently led to Armington. Searches covered linked records selectively. Europe PMC timed out for Lee and Armington. Crossref update queries returned zero for each of the three primary reports. A meeting version acknowledged by Lindsay and unpublished patient-level data remain unresolved. No attached supplementary material was listed for Lindsay or Armington in the retrieved XML.

[Plan](plan.txt) · [Search and file receipts](sources.json) · [Table extracts](tables.json). Run `python -B check.py` offline. Supply the source directory as an argument for hash, XML, PDF, HTML and Word checks using lxml and Poppler. Figures were read visually by AI. Human checking remains pending. Prioritize verifying Lee's units and Lindsay's counts against primary reports before requesting a correction.
