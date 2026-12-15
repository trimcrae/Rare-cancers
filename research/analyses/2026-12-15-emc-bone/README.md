---
id: DOC-EMC-LUNG-BONE
title: Finding EMC lung radiation studies and tracing lung and bone metastases
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Recover treated EMC cases, test how review citations affect retrieval and bound joint organ involvement.
scope: Lung radiation and surgery, a systematic review, bone disease, Japanese series and registry definitions.
audience: [external reviewers, maintainers]
---

# Two reports directly document lung radiation in EMC

**Five people with extraskeletal myxoid chondrosarcoma (EMC) in Bologna received focused radiation to lung metastases. Another study explicitly records one person with EMC receiving lung radiation. Neither discloses how those individuals' tumors responded.** Finding patients who received a treatment is a step toward recovering outcomes. The mixed-cancer response figures cannot answer the patient question.

- [Longhi et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11544818/#cancers-16-03593-t002) separate the five EMC cases from five bone chondrosarcomas. The histology table sits outside the body section in the article's XML. [Checking separate tables and captions](mixedbone/README.md) found 30 additional broad search matches among 361 texts. The paper also mixes patients and nodules in its response counts.
- [Novikov et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10073839/) distinguish the lung from the liver for one EMC case. [All four supplements and follow-up searches](sabr/README.md) concern immune measurements or other groups. This mixed study does not satisfy the clinical outcome rule of the review below. Keep the reports separate.
- A [Bologna lung surgery study](tetta/README.md) also includes five EMC patients. Its diagram shows one patient with only a benign nodule despite the statement that everyone had a malignant nodule. The subgroup remains unidentified. Do not add the surgical and radiation cohorts as if no one could have received both.

## A correction worth checking

The [2026 systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12804006/) compares surgery with focused radiation for lung metastases from sarcoma. The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/mmc5.docx) omits the explicit EMC name from the Longhi histology list. Two other rows have an unusual disease name and reference numbers leading to different papers.

**Across the entire supplement, 49 of 53 study numbers lead to a different first author in the published bibliography.** A reader matching by number would assign 33 studies a different risk-of-bias label. The article's actual two critical-risk references match its named figure. The available evidence supports repairing the references. It does not show that the wrong studies entered the published calculation or that a treatment conclusion changes.

[Study-by-study lookup](rad/lookup.csv) · [How we verified all 53 entries](rad/README.md) · [A different surgical review counts 1,004 people as operated where the eight reports support 940 surgical entries](vienna/README.md)

## Can we tell how often bone and lung disease occurred together?

The [starting question](plan.txt) concerned an article from Japan's Tokai group. Its public abstract does not establish EMC inclusion. [Treatment comparisons](bonearticle/README.md) combine people with one and multiple metastases. [Institutional and meeting checks](tokaijp/README.md) and [related cohorts](tokaigroup/README.md) cannot link the cases. We therefore tested the question in other public data.

| Evidence | Defensible result |
|---|---|
| [Liu et al., registry tables](mixedbone/README.md) | Of 164 records in the subgroup, 25 had distant disease, 23 lung and six bone. If these are the same people and the same endpoint, **four to six** had both at diagnosis. Only two of the 25 could have bone disease without lung disease. This is a count inferred from published totals, with no individual linkage. |
| [Registry definitions](codes/README.md) | Histology 9231 plus excluded primary sites does not establish molecularly confirmed EMC. The standard lung and bone fields start in 2010. The older classification memo's skeletal-only validation list dates to 2022. The system for diagnoses from 2024 accepts soft-tissue site codes for this histology. Date the old claim before any reuse. |
| [Ehara, two tables and four figures](spinecases/README.md) | The order of detection goes both ways. Lung spread came first twice and distant bone disease first once. The tables disagree about the spinal levels. Adjacent bone recurrence is a separate event. A [likely duplicate Japanese account](link/README.md) concerns Takeda's earlier report. |
| [Italian chemotherapy reports](boneclin/README.md) | A confirmed EMC case with lung, bone and other disease stopped chemotherapy after one cycle because of toxicity. Response was unevaluable. A separate mixed cohort permits zero to three EMC cases with both sites. |
| [Japanese national registry](tokaigroup/README.md) | Between 14 and 16 of 27 patients with lung spread at diagnosis received chemotherapy for advanced disease. Which patients received it and their lung responses are unresolved. |

## Decision and next step

Keep the [five verified trial groups](../2026-12-13-emc-validation/README.md) and [clinical letter](../2026-12-13-emc-response/note/letter.md) unchanged. The new evidence supports the value of full-table screening for the evidence-retrieval paper. Keep this exploratory search outside the fixed search yield. Prioritize a human check of the numbered supplement against Tetta, Schur, Soyfer and Matsumoto for a **separate, narrow correction**. A claim that survival results are invalid would exceed the evidence.

**Next public-data task.** Recheck the earlier lung search inventory for tables outside the article body, attachment-only histologies and the unusual wording found in the review. Begin with the 18 rows mentioning chondrosarcoma, the [Frakulli meeting report](rad/meeting.json) and Bologna overlap. Seek a table linking histology to treated lung nodules, size before treatment, response and new disease. Preserve records of studies without public subgroups. Do not pool patients or infer benefit from treatment counts.

## Reproduction

Run `python -B replay.py` here with Python 3.12. Twelve sections test the extracts offline. Add a cache root containing each section's raw folder for source checks with lxml, PyMuPDF, Pillow, NumPy, SciPy, xlrd, openpyxl and Poppler. [Linked PubMed records](pubmed.json) and section receipts preserve dates, links, checksums and access failures. Raw articles are excluded. Counts across searches overlap.

Work began 15 December 2026 at 02:03 UTC on d6916da3d3. The coordinator and six workers used seven slots for the Tokai article, institutional routes, cohort overlap, axial lesions, mixed-sarcoma studies and drug cohorts. Follow-up assignments checked histology coding, Vienna, prospective radiation, the Bologna diagram and review links. The review comparison arose during citation checking. Two AI readings independently reproduced the main reference mismatch. No human verification or manuscript promotion has occurred. Model and effort were inherited and usage was unavailable. Analysis and integration took about 18 minutes before the repository gate. These are targeted checks with incomplete coverage.
