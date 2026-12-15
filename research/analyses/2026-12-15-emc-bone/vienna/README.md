---
id: DOC-EMC-VIENNA-OPERATIONS
title: Who actually underwent lung surgery?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check a Vienna histology lead and separate surgery counts from overall cohort sizes.
scope: The Vienna abstract, related reports, two reviews and eight surgical study abstracts.
audience: [external reviewers, maintainers]
---

# The eight studies support 940 surgical patients in aggregate

The Vienna search exposed a separate issue in [Stamenovic et al., 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8107546/). The abstract reports 1,004 participants. The Results describe **1,004 patients having undergone pulmonary metastasectomy**. The latter claim conflicts with the review's own [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC8107546/#t4) and all eight primary abstracts taken together.

| Original study | Review Table 2 sample size | Operated according to Table 4 and primary report |
|---|---:|---:|
| [Predina](https://pubmed.ncbi.nlm.nih.gov/21750417/) | 56 | 48 |
| [Nevala](https://pubmed.ncbi.nlm.nih.gov/31134646/) | 130 | 74 |
| [Toussi](https://pubmed.ncbi.nlm.nih.gov/24570526/) | 34 | 34 |
| [Schur](https://pubmed.ncbi.nlm.nih.gov/24997493/) | 46 | 46 |
| [Lee](https://pmc.ncbi.nlm.nih.gov/articles/PMC5147470/) | 29 | 29 |
| [Chudgar](https://pmc.ncbi.nlm.nih.gov/articles/PMC5521256/) | 539 | 539 |
| [Ohnstad](https://pubmed.ncbi.nlm.nih.gov/24697744/) | 93 | 93 |
| [Sardenberg](https://pmc.ncbi.nlm.nih.gov/articles/PMC2954738/) | 77 | 77 |
| **Sum** | **1,004** | **940** |

The 64-person difference comprises eight in Predina and 56 in Nevala. The review explicitly describes 36 receiving palliative chemotherapy and 20 receiving supportive care in Nevala's non-operated group. Predina's abstract analyzes 48 surgical patients. It does not establish the status of the other eight. The [review PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC8107546.1/PMC8107546.1.pdf) also labels Table 1's 1,004 as undergoing surgery. The underlying histology totals cannot be reassigned to 940 from these data. This is a sum across reports, without proof of distinct people, eligibility for a common analysis or an effect on a particular survival estimate.

## The Vienna lead remains unconfirmed

The [2026 review supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/mmc5.docx) lists Schur with “Extraskeletal Myxoid Sarcoma Chondrosarcoma”, repeating myxofibrosarcoma elsewhere in that row. It points to reference 62. The [published bibliography](https://pmc.ncbi.nlm.nih.gov/articles/PMC12804006/) places Schur at 57 and Matsumoto's osteosarcoma study at 62. The row's 46 patients, 322 nodules and 32% five-year survival fit Schur's abstract. No EMC count, skeletal metastasis link or subgroup survival can be assigned. The later supplement correctly distinguishes Nevala's 74 treated from 130 overall and gives 48 in Predina.

- Schur has 72 operations in 46 people. The earlier review's Table 4 lists 70 complete resections and 16 patients with repeated surgery. Dividing 70 by 72 reproduces the primary abstract's 97.2% to one decimal. The percentage by itself would also fit 313 of 322 nodules. The earlier numerator supports operations. The abstract's five-year survival was 62% from primary diagnosis and 32% from first lung surgery. Keep the time origins separate.
- Sardenberg's abstract and Results give 273 nodules removed at 122 thoracotomies in 77 people. The stated mean of 3.5 nodules per thoracotomy matches 273/77. Per thoracotomy it is 2.2. The later review gives 268 treated lung metastases. Removed nodules and confirmed metastases could differ. Do not substitute either number without checking pathology.

## Access and next step

The [Austrian trabectedin series](https://pmc.ncbi.nlm.nih.gov/articles/PMC11824407/) lists three chondrosarcomas without establishing myxoid diagnosis or linkage to Vienna surgery. Neither the [17-case pathology abstract](https://pubmed.ncbi.nlm.nih.gov/36563884/) nor the earlier surgery review's general discussion of EMC supplies the missing link. The Schur journal routes failed with HTTP 403. OpenAlex and Semantic Scholar marked it closed. The Vienna repository presented a browser check. No linked update surfaced in the targeted Crossref check of the 2021 review. Human verification of the original Vienna diagnostic table, Predina patient flow and current review text is the next step. Keep the count discrepancy as a separate review question. No change to EMC response evidence.

[Plan](plan.txt) · [Study counts](surgery.csv) · [Search receipts](sources.json) · [Screen](screen.csv). Three investigator and regional PubMed searches, citation lists and related metadata led to 48 screened titles with 22 linked PMC texts. Flags scan available abstracts or article text for chondrosarcoma, extraskeletal, EMC and NR4A3, including nonclinical and reference matches. This was targeted retrieval with gaps in conference and full-text coverage. The eight primary abstracts were checked separately. Run `python -B check.py` offline or supply a response directory keyed by receipt name with lxml installed. AI-assisted review only.
