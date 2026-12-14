---
id: DOC-EMC-SHAO-CITING
title: Which patients did the 1.7 to 1 ratio describe?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test whether later reports resolve the single adolescent's history and preserve the population behind reported numbers.
scope: Citing records for Shao 2016, two overlapping head and neck compilations and an adult lung observation.
audience: [external reviewers, maintainers]
---

# The denominator behind a repeated ratio

**Shao's male-to-female ratio of 1.7 to 1 covers the whole series. Only two tumors were in the head and neck.** Neither the [Clinical findings preview](https://web.archive.org/web/20240217012925id_/https://www.sciencedirect.com/science/article/abs/pii/S1092913416300235) nor the later sources inspected here link the youngest patient's age to a particular site, genetic test or lung outcome.

The [2025 review by Remiszewski et al., p. 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12504171.1/PMC12504171.1.pdf#page=2) correctly describes one adolescent among 40 but cites Shao for 1.7 to 1 in a study of head and neck cases. The [original abstract](https://pubmed.ncbi.nlm.nih.gov/27402218/) describes 25 males and 15 females. The preview adds the two head and neck tumors among those 40. No sex split of two people can give that ratio. Another possible interpretation is that Shao discussed a different literature sample in inaccessible pages. Verify those pages before requesting clarification. [Another citation, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC6637820/) correctly assigns the ratio to the 40.

## Why a similar ratio elsewhere cannot settle the citation

- [Fidele et al., 2019, pp. 439–441](https://pmc-oa-opendata.s3.amazonaws.com/PMC6933961.1/PMC6933961.1.pdf) summarize 42 entries for head and neck disease. Table 1 has 25 males, 15 females and two unavailable values. The first two numbers happen to be identical to Shao's. The two unavailable entries represent 4.76%, printed as 4.86%. The case narrative describes a 56-year-old female. The present case row says 56/male. If only this row follows the narrative, the counts become 24 and 16, giving 1.5 to 1. This sensitivity calculation cannot establish the correct sex.
- The Shao row and the present case row agree on all five fields from age/sex through outcome, including parotid site, surgery and 12 months alive without recurrence. Reference 16 cites the Chinese series. The match could be coincidental or a copied row. Preserve the entries as printed and flag for comparison with the original case table. No duplicate or erroneous individual diagnosis is established. The [42-row transcription](fields.csv) includes five ages under 18, none on the Shao row.
- [Li et al., 2023, p. 3 and Figure 5A](https://pmc-oa-opendata.s3.amazonaws.com/PMC10498572.1/PMC10498572.1.pdf) cite Fidele and Romañach. The 48 cases include 29 males, 18 females and one unknown. The ratio is 1.61, described as about 1.5. The 2025 review cites both Li and Fidele for 1.5 to 1. Do not combine these overlapping literature summaries or use them for clinical prognosis.

## Two clinical checks

[Shukla et al., 2019, pp. 80–81](https://ijmbs.info/index.php/ijmbs/article/download/382/284) describe a 63-year-old with a popliteal tumor diagnosed as EMC after amputation. A chest radiograph and later CT used different methods. The later scan suggested probable bilateral lung metastases. The inguinal mass was sampled, with no lung histology reported. The abstract gives eight months and the account describes returning after seven months. Their reference dates could differ. The authors describe starting gefitinib and planning radiotherapy. No later lung measurement, objective response or molecular confirmation was identified. This is evidence of reported exposure only. An [earlier Shukla report, January 2019, pp. 35–36](https://saudijournals.com/media/articles/SJPM-4-1-35-41-c.pdf) matches the July report on lead author, sex, age, left popliteal site, cardiomegaly with bronchitis on chest X-ray, amputation and tumor measurements (6.0 × 3.5 × 3.5 cm). Treat the two as probable reports of one case. The later report adds suspected lung spread and treatment.

[Bounniyt et al., 2017, p. 2 and reference 3](https://doi.org/10.4172/2167-0870.1000332) cite Shao after survival ranges of 82–91%, 65–78% and 58–78% at 5, 10 and 15 years. These are not Shao's own 71% and 60% at five and seven years. The lower limits coincide with [Drilon's 86 patients](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/). The ranges could summarize literature reviewed in the unavailable text. Avoid assigning these intervals to the 40 or to a metastatic subgroup. [Earlier evaluation](../../2026-12-14-emc-mie/regression/README.md) covers the authors' own lung case.

## Scope and reproduction

The [candidate list](candidates.csv) records 31 Semantic Scholar hits and two additional DOI records from 25 OpenCitations links. All 17 PubMed citing records were already in the list. Twenty-two texts were available for targeted checks, including 14 PubMed Central articles, six other PDFs, an online review and a preprint. The preprint and journal buttock reports likely overlap. Some metadata entries may duplicate full reports. These are records, never counts of independent patients. Texts were checked for Shao attribution and linked observations. Other entries have only abstracts, references or metadata. The PubMed Central and search-provider sets differ. OpenAlex counted 27 and Crossref 22. The OpenAlex listing was rate limited and Europe PMC searches timed out. Further full texts, image-only tables and unindexed citations remain unresolved.

Run `python -B check.py` for the offline recount. With PyMuPDF and lxml, add the folder of source responses named by [receipt keys](sources.json) to verify hashes, identifiers and printed material. Live results can change. These AI-assisted checks require human review. First verify the Shao parotid entry before using age or follow-up from that row.
