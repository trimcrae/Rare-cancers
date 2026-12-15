---
id: DOC-EMC-SEER-YEARS
title: What counts as EMC in the Liu registry study?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check the diagnosis, timing and comparability of registry records for a lung and bone metastasis analysis.
scope: Liu and two SEER comparators, historical variables, ICD-O morphology and Cancer PathCHART site validation.
audience: [external reviewers, maintainers]
---

# What counts as EMC in the Liu registry study?

**Use “records labeled extraskeletal myxoid chondrosarcoma by Liu et al.”** The authors excluded primary bone sites, which matters for this diagnosis. Nothing in their tables confirms the pathology or gene rearrangement for each person. Their site counts describe recorded spread at diagnosis if the standard SEER fields were used. They cannot identify subsequent spread or response to a drug.

## How the label was assembled

[Liu et al., Study Population](https://pmc.ncbi.nlm.nih.gov/articles/PMC9303001/) took 2000–2018 records from SEER 18. [Supplementary Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9303001.1/Table_1.docx) labels histology 9231 as extraskeletal myxoid chondrosarcoma (EMC). The [WHO/IARC ICD-O-3.2 workbook via NAACCR](https://www.naaccr.org/wp-content/uploads/2020/10/Copy-of-ICD-O-3.2_MFin_17042019_web.xls), row 1986, calls 9231/3 simply **myxoid chondrosarcoma**. The /3 denotes malignant behavior. The extra word in Liu is an interpretation using site as well as histology. The supplement prints only the four digits. The newer workbook checks terminology. We do not know which dictionary edition the authors queried.

The Methods exclude primary sites C40.0 through C42.1. [SEER site recoding](https://seer.cancer.gov/siterecode/icdo3_dwhoheme/index.html) defines bones and joints as C400–C419. Taken literally, the paper's interval also reaches C420 and C421 in a separate blood and marrow group. Exact implementation and any affected counts are unknown. Excluding this interval allows more sites than just the C49 connective and soft tissue group. It removes patients by **where their cancer started**. A patient whose soft tissue tumor had spread to bone remains eligible.

## Which years can inform a lung and bone comparison?

The [July 2021 SEER data description](https://seer.cancer.gov/data-software/documentation/seerstat/nov2020/TextData.FileDescription.pdf) documents a release covering this study period. The publication does not identify a complete SEER extraction session. The following constraints depend on field choice.

| Field | Implication |
|---|---|
| Histology, pp. 17–18 | The 2000 diagnoses fall in the period converted from ICD-O-2 to ICD-O-3. This fact alone cannot show miscoding or quantify reclassification. |
| Combined metastases at diagnosis, pp. 93–94 | Both lung and bone start in 2010. Their source items change from 2854 and 2851 in 2010–2015 to 1116 and 1112 from 2016. The maximum compatible study span for these fields is 2010–2018. |
| Derived AJCC N, seventh edition, p. 83 | This field spans 2010–2015. Liu describes AJCC seventh edition for nodes. Do not assume the nodal and organ tables start with identical years or people. |
| Age, p. 10 and Liu Statistical Analysis | The study considers children and adults. The ≤50 versus >50 split is an analysis choice. It does not define an adult-only cohort or identify ages in the organ rows. |

The organ fields distinguish no disease, yes, not applicable, unknown and blank. Before 2010, a missing field cannot count as a negative scan. The paper also restricts the analysis by excluding other malignancies, Kaposi sarcoma and zero-month survival, then removing unknown status. These restrictions can change the case mix. An identical denominator alone cannot prove identical membership across endpoints. The calendar windows cannot identify how many particular records overlap.

## A change since the older SEER validation list

The [earlier registry manuscript, section 3](../../../manuscripts/care-delivery/emc-icdo-9231-classification.md) describes the [April 2022 validation list](https://seer.cancer.gov/icd-o-3/sitetype.icdo3.20220429.pdf). Its three appearances of 9231/3 are under bone sites on pages 174, 179 and 184. [SEER](https://seer.cancer.gov/icd-o-3/) describes implementation for 2023 and warns against using that list for case finding. Unlisted combinations required review. These checks did not prevent a registry from holding soft tissue cases.

**That description must be dated if the manuscript is revived.** [Cancer PathCHART](https://seer.cancer.gov/cancerpathchart/products.html) supersedes this system starting with 2024 diagnoses. In the [current workbook](https://seer.cancer.gov/cancerpathchart/files/2027/CPC_SMVL_2024C_2025C_2026B_2027.xlsx) the 2024C, 2025C, 2026B and prospective 2027 columns all designate the nine C49 sites as valid for 9231/3. C480 and C488 become valid in the 2025 column. C40 and C41 combinations are absent. Per the [release notes](https://seer.cancer.gov/cancerpathchart/files/2027/CPC_SMVL_2024C_2025C_2026B_2027_Release_Notes.docx), absence means **unlikely**, subject to review. The changes are nonretroactive. A validity rule cannot diagnose a tumor or rewrite the 2000–2018 data.

## Why other SEER cohorts cannot fill the gap

[Wan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6903832/) studied 1988–2015, required microscopic confirmation and a first primary chondrosarcoma, and explicitly excluded 404 EMC cases. They acknowledged possible residual misclassification. [Wagner et al., abstract](https://pubmed.ncbi.nlm.nih.gov/32856598/) describe querying 9231/3 over 1973–2016. The abstract by itself does not resolve their site filter. These overlapping data sources and differing eligibility rules cannot supply independent replications of Liu's site counts. Nor can the 404 exclusions be subtracted from Liu's cohort to isolate later cases.

**Next step.** Look for a saved SEER*Stat selection and variable listing or a published linked cross-table. Verify the exact morphology/behavior and site code list, diagnosis-year and age filters, treatment of unknowns and whether each row was required to have all four site fields known. Do not back-apply post-2023 validation criteria. Keep registry findings separate from molecularly reviewed case series.

[Plan](plan.txt) · [Source checks, URLs and unsuccessful retrievals](sources.json) · [Extracted site flags](pathchart.csv). Run `python -B check.py` to verify the extracted site flags. Add a response directory matching the source keys to check the tables, hashes and manuals using lxml, xlrd and Poppler's pdftotext. Separate XML and openpyxl readings agreed on all 15 PathCHART rows for this code. Only published sources were reviewed. No registry microdata were accessed. AI checks await independent human review.
