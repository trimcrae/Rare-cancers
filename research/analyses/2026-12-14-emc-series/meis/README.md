---
id: DOC-EMC-SWEDISH-LUNG
title: Four molecularly supported lung histories and an unresolved survival clock
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Separate direct reports of pulmonary spread from overall survival summaries and count people across repeated specimens.
scope: The 117-case study, its coauthor's thesis and related reports by the team.
audience: [external reviewers, maintainers]
---

# Four lung histories in a molecular study

**One person had lung metastases at primary diagnosis and was alive with disease at five years.** A different person had both recurrence and lung metastases recorded at eight years, then a tumor-related death at ten years. These observations emerged while checking the authors of a historical survival series. They illustrate why it matters when follow-up starts.

[Sjögren et al., 2003, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC1868116/table/t1/) gives clinical histories for nine people with extraskeletal myxoid chondrosarcoma (EMC). [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC1868116/table/t3/) links the study numbers to tumor fusion transcripts. Four explicitly mention lung spread. All are adults.

| Case | Reported lung involvement | Last status in table | Nominal interval if times share an origin | Tumor fusion |
|---|---|---|---:|---|
| 2 | At primary diagnosis | Alive with disease at 5 years | 5 years | EWSR1::NR4A3 |
| 6 | Pulmonary and two retroperitoneal metastases at 1 year | Alive with disease at 4 years | 3 years | TAF15::NR4A3 |
| 7 | Local recurrence and lung spread at 8 years | Tumor-related death at 10 years | 2 years | EWSR1::NR4A3 |
| 9 | Lung spread at 6 months, local recurrence at 3 years | Alive with disease at 6 years | 5.5 years | TAF15::NR4A3 |

The authors supply rounded follow-up labels without an explicit rule defining time zero for each. Only case 2 explicitly puts lung disease at primary diagnosis. The fourth column subtracts the printed times under the stated assumption. Do not use these differences as exact event times. Three people were still alive at last observation. Their subsequent histories and sites of residual disease are unknown. The fourth death cannot be attributed specifically to lung disease. Cases 1, 3, 4, 5 and 8 lack an explicit lung outcome in the table, including case 8 with bone metastasis. Missing lung information cannot establish absence of spread. No paired lung measurements, drug exposures linked to those intervals or lung-specific response were identified. The tested tissue need not come from the lung.

## Count specimens and people separately

[Materials and Methods, Table 3 footnotes and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC1868116/) reconcile **12 assay rows, 10 tumors and nine people**. Three regions of one tumor belong to case 4. Two metastatic deposits belong to case 6. Both cases have TAF2N-TEC. The abstract counts four such tumors, while the Discussion counts three people. Both counts fit the tables. The other six people have five EWS-TEC and one TCF12-TEC. The Introduction identifies TEC here as NR4A3. Current names follow the [TAF15](https://rest.genenames.org/fetch/symbol/TAF15) and [EWSR1](https://rest.genenames.org/fetch/symbol/EWSR1) records. The tiny selected sample cannot support comparisons by fusion partner.

The authors describe cases 1–5 as new and cases 6–9 as previously reported for molecular findings. In that paragraph they also mention case 5 in a parenthesis about earlier cytogenetics. Avoid further assignment from that wording. The [1995](https://pubmed.ncbi.nlm.nih.gov/7635565/), [1999](https://pubmed.ncbi.nlm.nih.gov/10537274/) and [2000](https://pubmed.ncbi.nlm.nih.gov/11156374/) abstracts cited as references 7, 12 and 15 are consistent with overlapping material. Do not add those studies as new observations. The two TAF2N-TEC tumors in the 1999 abstract have a variant translocation and an apparently normal karyotype, compatible with cases 9 and 6. Individual links remain uncertain. [Hisaoka et al., Methods pp. 454–455 and Table 2](https://www.nature.com/articles/3880790.pdf) describe 25 cases, some previously published, citing the 117-case study and both later Sjögren fusion reports. They provide no patient-specific lung histories. We cannot establish the precise overlap between the nine people and the 117.

## What does the 117-case survival figure describe?

- [Meis-Kindblom et al., 1999](https://pubmed.ncbi.nlm.nih.gov/10366145/) report 117 cases, 99 followed, local recurrence assessed in 83 and metastasis in 76, including 35 with spread. The 99 comprise 48 disease-free, 41 with evidence of disease including 18 who died of disease, and ten alive with unknown status. This does not identify which people entered the survival analysis, whether all deaths counted, or the starting date.
- [Peter Bergh's 2000 doctoral abstract](https://hdl.handle.net/2077/14127) discusses the 117 EMC cases and the same prognostic factors and 5-, 10- and 15-year survivals of 90%, 70% and 60%. Bergh coauthored the original study. This is very likely the same evidence. The [archive attachment](https://gupea.ub.gu.se/server/api/core/bitstreams/855c224f-bce9-4a4b-9baf-f442f4531318/content) is a short Swedish overview without the statistical methods. [The library catalogue](https://libris.kb.se/bib/8363817) identifies the dissertation by ISBN 9162840037.
- [Rao et al., 2014, Discussion and reference 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC4274445/) repeat these figures, distinguishing median survival of 18 years from median intervals of 12 years to metastasis and eight years to local recurrence. Their own spinal case supplies no pulmonary trajectory. Subtracting these medians would not yield median survival after metastasis.

The companion summaries favor reading these as series-level estimates. **Do not label them as survival from lung metastasis.** The full origin, endpoint and risk set remain unverified. Seek the methods and curve legend of the original paper or the dissertation before making a stronger claim. The 2003 histories are useful for a retrieval example, without a new prognostic estimate.

## Coverage and checks

The [source log](sources.json) records author and disease terms, repository routes, access failures and input hashes. Two PubMed queries returned 16 and 30 records, 45 distinct. We checked [titles and available abstracts](author_screen.csv) for EMC and evidence about the 117. Searches by author name can miss alternate initials and include namesakes. Most other records concern other diagnoses, molecular work or pooled sarcomas with no usable linkage to the series in the abstract. Gothenburg's exact disease search found four records including Bergh and a separate molecular thesis without an attached original in the checked archive. Publisher access to the 117-case report was restricted. OpenAlex and Semantic Scholar did not supply an open PDF. Earlier molecular full texts, mixed cohorts, translations and individual overlaps remain incomplete.

Run `python -B check.py` on the [clinical rows](followup.csv) and [specimen mapping](fusion.csv). Add a folder of archived responses named by receipt key to verify hashes, the full article HTML against both separate table pages, gene nomenclature, PubMed records, thesis and later summary with lxml. Web pages may change. All readings are AI-assisted and await independent human review.
