---
id: DOC-EMC-INV26-20261218
title: Four inverted disease names in molecular tables
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check EMC classification and disease attribution in molecular tables.
scope: Four targeted Tier 3 AI readings. Human verification pending.
audience: [external reviewers, maintainers]
---

# Four inverted disease names in molecular tables

These checks follow the systematic protocol through amendment 3 with a 15 December 2026 cutoff. They cover the disease-specific questions in coverage.csv only. No exclusions, full audits or independent human decisions follow. No clinical escalation emerged. Reopen on new assay data, revised classification or a linked patient result.

[RWCFusion](https://pmc.ncbi.nlm.nih.gov/articles/PMC5308635/) reports a direct computational result. Its supplement explicitly defines H as haematological and places both known EMC fusions there. Figure 1E repeats the placement. The Methods use clinical categories. [Agaram](https://pubmed.ncbi.nlm.nih.gov/24746215/) identifies EMC as a soft tissue sarcoma. This is one provisional classification discrepancy. Holding all predictions fixed and moving just EMC shifts the identified counts from 189/287 to 187/285 and 80/196 to 82/198. The aggregate stays 269/483. This sensitivity check leaves all other labels untouched. It cannot recover reclassified AUCs or establish how the authors implemented the ROC analysis. Seek historical inputs and fold predictions. Broader method validation and the unrelated breast cancer analysis remain outside this check.

[Jaw osteosarcoma](https://pmc.ncbi.nlm.nih.gov/articles/PMC8801143/) links a TFG copy gain to a disease list. [A separate fusion report](https://pubmed.ncbi.nlm.nih.gov/15188455/) supports the association. The two ALS panels ([2020 JCM](https://pmc.ncbi.nlm.nih.gov/articles/PMC7073901/) and [2020 Genes](https://pmc.ncbi.nlm.nih.gov/articles/PMC7600768/)) list TAF15. Disease annotations do not establish affected patients. [Ref 85](https://pubmed.ncbi.nlm.nih.gov/21438137/) is an ALS comparator only on its abstract. No further EMC report identified. No historical OMIM snapshot verified. Comparator abstracts are limited to the indicated assertions.

Run `python check.py` for structure and counts or add a cache directory for receipt, XML and supplement checks using pdftotext. The four article XML files reuse existing public retrievals. See sources.json for all versions and timestamps. Figures were visually inspected for the benchmark. Other figure checks concern captions only.
