---
id: DOC-EMC-ANKARA-HISTOLOGY
title: How securely can the Ankara results be assigned to EMC?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Check the diagnostic wording, possible cohort overlap and a downstream treatment citation.
scope: Ankara orthopedic series, selected diagnostic literature and a citation in a Chinese case report.
audience: [external reviewers, maintainers]
---

# How securely can the Ankara results be assigned to EMC?

**Retain all 13 as author-reported, histologically diagnosed extraskeletal myxoid chondrosarcoma (EMC).** Molecular confirmation is unreported. Flag the illustrated example for specialist review. The caption cannot establish that any diagnosis was wrong or identify which patients would be affected.

## A reason to check the caption

[Ulucaköy et al., Materials and methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387953/) require histologic confirmation and describe abundant myxoid matrix with interconnected cords of uniform cells. [Figure 1 in the journal PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10387953.1/PMC10387953.1.pdf) describes hyaline cartilage and small cells, a small undifferentiated cell component and S100 positivity in cartilaginous regions. The figure has no patient number. The Discussion describes EWSR1/NR4A3 in general terms. Neither a case-level fusion result nor a central molecular review was identified.

- The study's own [reference 7, Diagnostic Criteria](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) says well-formed hyaline cartilage is virtually never seen in EMC. [Reference 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5105269/) describes a molecularly confirmed EMC with positive S100 staining and explains that EMC typically lacks cartilage matrix. The Ankara caption does not say the cartilage is well formed. S100 alone cannot settle the question.
- In contrast, a [20-case mesenchymal chondrosarcoma study](https://pubmed.ncbi.nlm.nih.gov/22208489/) describes small round or spindle cells interspersed with islands of hyaline cartilage. Two cases were extraskeletal. A [separate report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7162808/) discusses distinguishing mesenchymal chondrosarcoma by its HEY1-NCOA2 fusion even when the morphology is atypical. These are reasons to verify wording and provenance. No diagnosis was inferred from the images.

A caption error, imprecise language, an unusual illustration or a classification issue remain distinguishable possibilities. Before interpreting the series as molecularly verified, check which case is illustrated, whether pathology was rereviewed and whether any patient-specific NR4A3 results exist.

## A potential overlap with an earlier hospital survey

[Öztürk and colleagues, Methods and Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC6599414/) describe operations in January 2002–July 2013 and list seven malignant soft-tissue tumors as “extraskeletal chondrosarcoma.” The lead affiliation names the same Ankara oncology hospital. This window overlaps January 2006–January 2018 in the later report. The survey does not specify the myxoid subtype or provide a crosswalk. Even assuming the same catchment, counts alone permit zero to seven shared cases. Do not add seven patients or transfer chemotherapy and lung events between studies.

Two other Ankara publications address [primary bone malignancies](https://pmc.ncbi.nlm.nih.gov/articles/PMC8073427/) and [low-grade chondrosarcoma versus enchondroma](https://pmc.ncbi.nlm.nih.gov/articles/PMC7489149/). Neither yielded an EMC linkage. A [later Turkish report citing the study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11666071/) concerns an extraskeletal chondrosarcoma in the trapezius, without establishing the myxoid subtype or a cohort link.

## What happened to the chemotherapy result in a later citation?

[Lai et al., Discussion, reference 20](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376927/) cite the Ankara article for clinical activity of sunitinib and pazopanib, especially after first-line anthracycline failure. The Ankara article mentions antiangiogenic drugs in its Introduction but names neither agent and presents no earlier anthracycline exposure or drug-specific response. Table 1's CT category cannot be used for this purpose.

There is a path to the actual clinical evidence. Ankara's [reference 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) cites the [ten-person sunitinib series](https://pubmed.ncbi.nlm.nih.gov/24703573/) and the [pazopanib trial](https://pubmed.ncbi.nlm.nih.gov/31331701/) as references 39 and 40. The latter abstract discusses use after anthracycline failure **as the authors' interpretation**. This does not establish that all participants had failed that treatment, that both drugs work better in that subgroup or that any Ankara patient received either agent. Cite the primary studies separately. Neither the Ankara paper nor the Chinese case adds a drug-specific response here.

## Scope and replication

A [targeted search](sources.json) on 14 December 2026 used Ankara author names and affiliation with chondrosarcoma (13 PubMed records), Turkish affiliations with selected extraskeletal terms (12) and PubMed links from citing publications (six). The quoted title search returned a phrase warning. Separate title terms recovered the original. These sets overlap. Pathology search results were screened selectively. No published patient crosswalk was recovered. Unindexed material and unavailable full reports remain unresolved. The checks are AI-assisted and require human source and pathology review.

Run `python check.py` for offline receipt checks and `python check.py --fetch` to verify the archived full-text versions, terminology, broad count and reference link. Alternatively pass `--cache DIRECTORY` with files named by their receipt keys.
