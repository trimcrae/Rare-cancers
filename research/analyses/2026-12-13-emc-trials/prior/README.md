---
id: DOC-EMC-TRIAL-PRIOR-20261213
title: Which of the eight outcomes were already visible?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Compare prospective EMC outcomes with earlier reviews and existing repository evidence.
scope: Eight specified reports, a defined set of EMC reviews and selected broader comparisons.
audience: [maintainers, external reviewers]
---

# Which outcomes were already visible?

**Present this as a traceable index of scattered evidence.** The original authors reported these observations or provided the information needed to constrain them. A result absent from a review may still be well known. The value of the index is to show exactly what was observed, which cases were included and what remains unknown.

[Eight comparisons](comparison.csv) · [Review screen](reviews.csv) · [Earlier repository locations](repository.csv) · [Source receipts](sources.json)

## Strongest counterexamples

- **Nivolumab plus sunitinib.** [Stacchiotti et al., 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) explicitly describe one partial response by RECIST and two by Choi criteria among four EMC participants, citing conference results [62]. [A 2023 review, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10166169/) and [a 2024 review, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10816403/) also report a response. Different ways of measuring tumor response cannot be added together. These are reports of the same trial.
- **Cabozantinib.** The [primary abstract](https://pubmed.ncbi.nlm.nih.gov/34716194/) identifies activity in EMC. Two 2025 sarcoma reviews [name EMC as promising](https://pmc.ncbi.nlm.nih.gov/articles/PMC12404982/) or [describe favorable outcomes](https://pmc.ncbi.nlm.nih.gov/articles/PMC12409922/). The original Results give the specific count of one confirmed partial response. The older repository generator `research/hypotheses/build-candidates.mjs` line 67 and `candidates.json` line 327 still say no EMC-specific reporting at the checked revision. That statement conflicts with the cited paper.

## What this adds to earlier repository work

The [earlier screen](../../2026-12-13-emc-audit/screen/additional.csv) already records the cabozantinib, nivolumab plus sunitinib, sorafenib and spartalizumab observations. The nivolumab combination response was also described in `research/manuscripts/neoantigen/immunotherapy-options-emc.md`, lines 60–63.

The clearest additional lead is [15 months of stable disease on trabectedin plus docetaxel](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/). Only a catalog record surfaced by identifier. The older `research/literature/emc-trabectedin-denominator-2026-09-01.json` inventory omitted this combination. Preserve the regimen and study separately. Do not increase the count of unique patients by assumption.

For first-line anlotinib and selumetinib plus pembrolizumab, the October 5 [measurement review](../../../autonomy/fresh-discovery-2026-10-05-round9/clinical_measurements/EVALUATED-SOURCES.json) and [amendment](../../../autonomy/fresh-discovery-2026-10-05-round9/clinical_measurements/SOURCE-CONDITION-AMENDMENT-01.json) already identified enrollment. They left graphical evidence unassessed. The 2020 review also listed the Notch inhibitor trial NCT01154452. Distinguish an assigned stable disease result from merely excluding a response, and preserve conflicts between figures.

## Coverage and limits

On December 13, 2026 the PubMed query in receipt `focusPM` returned 13 records with the disease name in the title and a review label or review in the title, dated 2020–2026. Eleven article bodies were available. The jugular foramen and vulva reports (PMIDs 37231851 and 33075019) remained abstract or metadata only. The [2026 Wąż review](https://doi.org/10.5603/ocp.108816) was added separately. Its gemcitabine–docetaxel case concerns another combination. [Remiszewski 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) discusses cabozantinib in a different combination trial. Across the twelve available focal texts, only the IMMUNOSARC I observation was clearly retold as a matching outcome.

The screen used study identifiers and drug names, including RO4929097, vismodegib, XL184, PDR001, docetaxel and IMMUNOSARC. Broader comparisons used Europe PMC, OpenAlex and accessible sarcoma texts, including disease synonyms near the drug name. Those extra searches were exploratory. The receipts include blocked requests and discovery records. No complete search of supplements, non-English aliases, abstracts, every citing paper or full publication history was performed. Earlier papers had no opportunity to cite later results. Absence here does not establish priority or a publication error.

The repository snapshot is `ecf7aa821af3ef1a630fd8e64207659048d83a73`. The file list uses case-insensitive Git searches for each PMID, PMCID and DOI under `research/` with additional targeted reading by drug names. Matching a bibliography or search log alone does not establish that someone extracted the outcome. Run `python check.py` to verify the inventories, or pass the local response directory for hash and passage checks.
