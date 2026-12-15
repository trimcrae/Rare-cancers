---
id: DOC-EMC-CINCINNATI-VERSIONS-20261215
title: A patient-reported outcome in EMC and a table repaired between PDF versions
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test which treatments, symptoms and trial outcomes can be assigned to EMC.
scope: Cincinnati survey, three PDF versions, treatment count constraints and an incidental trial keyword.
audience: [external reviewers, maintainers]
---

# An outcome measured directly by the person with EMC

**Five of seven scores indicated difficulty.** [D’Alessandro et al., sections 3.1–3.2 and Table 2](https://www.mdpi.com/2072-6694/17/3/442) explicitly identify the fourth row as EWSR1::NR4A3 extraskeletal myxoid chondrosarcoma (EMC). This is one assessment after more than two years living with metastatic soft tissue sarcoma. The report documents targeted therapy, amputation and surgery to remove lung metastases. It cannot establish which experience contributed to the symptoms or how the patient felt before treatment.

The authors used PROMIS questionnaires, with a US adult reference mean of 50 and standard deviation of 10. Their adverse thresholds were above 60 for symptoms or below 40 for function and participation.

| Patient-reported measure | Score | Interpretation using the study thresholds |
|---|---:|---|
| Pain interference | 50.7 | Within range |
| Fatigue | 67.8 | More fatigue |
| Physical function | 35.5 | More difficulty |
| Social participation | 37.2 | More difficulty |
| Anxiety | 63.8 | More symptoms |
| Depression | 60.5 | More symptoms |
| Sleep disturbance | 56.8 | Within range |

Scores are neither psychiatric diagnoses nor rates in EMC. They show why future reports should record function and fatigue alongside serial lung scans. No individual quotation, demographic inference or cause of distress is assigned here.

## A difference a text comparison would miss

[The journal's version history](https://www.mdpi.com/2072-6694/17/3/442/notes) lists three PDF uploads. Table 2 is on PDF page 6. In the first two versions the heading positions differ from the positions of the numerical columns. A reader scanning vertically could associate the pain score of 50.7 with physical function and overlook the actual low physical function score of 35.5.

| 2025 upload | Heading directly over 50.7 | Center positions in PDF points from left, heading / value |
|---|---|---|
| [January 28](https://mdpi-res.com/d_attachment/cancers/cancers-17-00442/article_deploy/cancers-17-00442.pdf#page=6) | Physical Function | 198.9 / 199.1 |
| [January 30](https://mdpi-res.com/d_attachment/cancers/cancers-17-00442/article_deploy/cancers-17-00442-v2.pdf#page=6) | Physical Function | 198.9 / 199.1 |
| [February 5](https://mdpi-res.com/d_attachment/cancers/cancers-17-00442/article_deploy/cancers-17-00442-v3.pdf#page=6) | Pain | 117.5 / 117.6 |

The three files have different hashes, but all 45,166 characters of whitespace-normalized text agree. **The latest PDF already resolves the alignment.** The journal's [current download](https://www.mdpi.com/2072-6694/17/3/442/pdf) and [PMC PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC11816224.1/PMC11816224.1.pdf) have identical bytes to version 3. The two XML tables and publisher HTML give the same 35 values in the same order. All ten adverse scores across five people agree with the red markings. Separately, the depression score of 38.4 in row 1 lacks the expected green shading, and the Discussion names pain where Results names fatigue. Neither discrepancy affects the EMC row.

Use this as a test of table extraction outside the fixed paper sample. Preserve the PDF version and compare heading positions, structured columns and narrative. Two AI readers inspected the initial alignment with shared context. Human verification remains pending.

## Can the actual treatment be inferred?

[Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11816224.1/cancers-17-00442-g001.jpg) shows three pink markers and two operations in the EMC row. A marker can cover targeted drugs or immunotherapy, alone or in combination. No site-specific scan change is reported. The sole trial entry in Table 1 belongs to the person with epithelioid hemangioendothelioma in [FAST-01](https://clinicaltrials.gov/study/NCT04592887), as identified by the paper's [reference 26](https://pubmed.ncbi.nlm.nih.gov/36273324/). This tells us only about enrollment recorded in this survey.

The Results report four recipients of a group of kinase inhibitors, including four recipients of pazopanib, two of sunitinib, two of axitinib and one of a fourth drug printed as “cabozantanib”. Within that group everyone must have received pazopanib. The problem is identifying the group. The first row has only one pink marker and explicitly includes lorlatinib, itself called a tyrosine kinase inhibitor in [reference 25](https://api.crossref.org/works/10.1002/cncr.33854). It is unclear whether this agent was counted with the four drugs.

[All possible memberships](check.py) for those four named drugs under the printed totals give the following sensitivity check. It ignores order. Extra therapies may fill remaining markers.

| Assumption | EMC received neither pazopanib nor sunitinib | Pazopanib without sunitinib | Both |
|---|---:|---:|---:|
| Only the four listed drug counts constrain membership | 144 | 288 | 288 |
| Exclude row 1 from this group | 0 | 72 | 72 |
| Include row 1 and allow combinations | 144 | 216 | 216 |
| At most one agent per pink marker, reserving one in row 1 for lorlatinib | 0 | 9 | 14 |

The last assumption is particularly restrictive given the legend. The 720 possibilities in the first row come from five ways to choose the four recipients, six ways each to choose the two sunitinib and two axitinib recipients, and four ways to assign the last drug. These counts are not probabilities. **Neither drug is established in this EMC case.** A treatment key and a matched on-treatment scan would be required before claiming a lung response. Data are available by request according to the authors.

## A separate trial hit from the Cincinnati search

[NCT05355753](https://clinicaltrials.gov/study/NCT05355753) lists EMC as a keyword. This terminated CFT8634 study required synovial sarcoma or a SMARCB1-null tumor. The registry shows 49 enrolled with no results posted. A PubMed DOI search missed the [August 2026 article in press](https://www.nature.com/articles/s43856-026-01821-1), found through Crossref. The [interim poster](https://c4therapeutics.com/wp-content/uploads/CFT8634-CTOS-2023-Poster_Final_11.1.232.pdf) covered 32 people. The later paper accounts for all 49 treated.

[Results p. 12 and Table 1 pp. 23–24](https://www.nature.com/articles/s43856-026-01821-1.pdf#page=12) and [Supplementary Data 2](https://static-content.springer.com/esm/art%3A10.1038%2Fs43856-026-01821-1/MediaObjects/43856_2026_1821_MOESM5_ESM.xlsx) give 35 synovial sarcomas, ten epithelioid sarcomas, two chordomas, one yolk sac tumor and one renal medullary carcinoma. [Supplementary Data 3](https://static-content.springer.com/esm/art%3A10.1038%2Fs43856-026-01821-1/MediaObjects/43856_2026_1821_MOESM6_ESM.xlsx) matches all 49 broad diagnoses and exposure records. **Zero participants labeled EMC.** No change to the trial response count. The abstract reports seven with stable disease during escalation. Results p. 15 and the [peer review file p. 16](https://static-content.springer.com/esm/art%3A10.1038%2Fs43856-026-01821-1/MediaObjects/43856_2026_1821_MOESM1_ESM.pdf#page=16) give eleven with stable disease as best overall response. The reason for the difference is uncertain. Neither figure is an EMC outcome.

## Coverage and checks

The [plan](plan.txt) preceded the case check. The layout comparison and trial keyword check followed retrieval. On December 15, PubMed searches for Cincinnati, authors, disease, drugs, fusion partners and symptoms returned 6, 3 and 13 records with overlap. Four ClinicalTrials.gov queries yielded 10, 1, 2 and 2 records. DataCite title search returned zero. Crossref provided bibliographic leads. Selected citations were pursued. Some Europe PMC, OpenAlex and Wiley requests timed out or returned access errors. See [queries, dates, hashes and gaps](sources.json). The Cincinnati study cannot establish symptom frequency or causal effects. This was a targeted search without comprehensive cross-study symptom adjudication.

Run `python -B check.py` on the [extract](extract.json) or `python -B check.py ../raw` on snapshots saved by receipt key. The latter adds PyMuPDF 1.26.6, lxml and openpyxl. [Trial check](cft.py) includes a text screen of all six supplemental files and reconciliation by study codes without exporting codes. Embedded images can escape text searches. Pink marker counts were read visually and require separate review. For a future retrieval study, test whether blinded readers recover the same domain labels from the three PDFs and HTML.
