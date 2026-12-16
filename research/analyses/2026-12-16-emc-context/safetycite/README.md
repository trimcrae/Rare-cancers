---
id: DOC-EMC-CABO-SAFETY-CITATIONS
title: A later report used the hypertension percentage from the Results section
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test whether the discrepant percentages were reused outside the original cabozantinib paper.
scope: Literature citing the single-agent phase II soft tissue sarcoma trial.
audience: [external reviewers, maintainers]
---

# A later paper used the 11.1% hypertension figure

**A separate 2023 report repeats the percentages in the Results section of the original trial.** In [Salazar-Mejía et al., pp. 111–112](https://www.medicinauniversitaria.org/files/es/rmu_23_25_3_109-114.pdf#page=3), the discussion describes six partial responses among 54 participants, six-month progression-free survival of 49.3% and grade 3–4 hypertension and neutropenia of 11.1% and 7.4%, respectively. The paragraph names extraskeletal myxoid chondrosarcoma among the responding diagnoses. Reference 14 on p. 114 identifies [the trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/).

These percentages match the original Results. The [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/34716194/) gives 7.4% and 16.7%. Using 54 treated participants, Table 3's counts of nine and four give 16.7% and 7.4%. The later authors describe a separate case of leiomyosarcoma. Their discussion shows reuse of the questionable hypertension percentage. It provides no new toxicity observations in EMC. The source used by those authors and any consequences for clinical care are unknown.

## Scope and checks

On 16 December 2026, we combined 31 OpenAlex records, 23 OpenCitations links, 23 Semantic Scholar citations and 22 PubMed links. These overlapping lists yielded [34 candidate DOIs](screen.csv). Preprints and journal versions can describe the same study. We screened 24 retrieved article texts, three previews and no full text for seven other records. The ten incomplete records remain unresolved. The [study plan](plan.txt) and [retrieval record](sources.json) include failed routes. The indexed abstract itself is a copy of the trial's data.

- We flagged hypertension or neutropenia terms within 120 characters of 7.4, 11.1 or 16.7. Two citing texts matched. In a [pediatric review](https://dspace.library.uu.nl/bitstreams/c3a6ddf5-812a-4e22-b5ac-0ddbbb361299/download), 11.1% denotes **tumor response**. That review mentions hypertension without assigning that percentage to it.
- A broader PMC search using the drug, sarcoma, both events and both abstract percentages plus a separate trial identifier and hypertension search yielded 44 distinct records. We screened 42 beyond the original. One further record was unavailable. The seven additional candidates with cabozantinib and nearby terms concerned different treatments or quantities. Europe PMC requests timed out. Numerical screening can miss split tables, figures, translated terms and different rounding. This search does not measure how often the figures were repeated or how readers used them.
- Crossref update queries for the trial and the 2023 case report and the trial's PubMed links showed no indexed erratum. Unlinked changes remain possible. Confirm the trial counts and grading with independent human review before pursuing clarification. No standalone paper is supported by this citation check.

Run `python -B check.py` for the inventory. Supply a raw folder as the argument for hash verification, text screening, DOI reconciliation, and direct page checks with PyMuPDF and lxml. The primary source checks reuse archived XML and public citation queries from this research series. The screen and interpretation are AI-assisted.
