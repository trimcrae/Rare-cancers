---
id: DOC-EMC-ERIBULIN-ADDITIONS-20261217
title: Which older names and newer sources changed the list?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Track discoveries, aliases and linked reports.
scope: Incremental searches, linked studies and citations. Historical disease labels remain provisional.
audience: [external reviewers, maintainers]
---

# Which older names and newer sources changed the list?

[Records for registration](records.csv) add 61 candidates and six extra identifier links to the previous 3,491. [Discovery rows](discovery.csv) include matches that added nothing. Search hits, historical names, citing articles and material from other diseases remain visible. No number here measures eligible patients, papers or errors.

**Targeted title extension.** Three [OpenAlex queries and five Crossref queries](sources.json) add contracted and translated variants of myxochondrosarcoma, including Japanese and Korean spellings, through 15 December 2026. OpenAlex returned 10, 5 and 0 title hits. Crossref returned 4, 1, 0, 0 and 0 after retries. Each response was within a single page. Preserve alternate spellings. One record concerns spontaneous regression of pulmonary metastases under an older spelling. Its identity and clinical course require original-language review. A separate PubMed metadata check bridges the older reports. The two 1981 cerebellar papers suggested by the duplicate DOIs have matching title, author group, journal, issue and starting page. Keep both identifiers on one record, PMID 7266799.

**Citation and reference routes.** Additional sources include the clinical cases and diagnostic audits, a mixed chemotherapy review, KoreaMed and the lung case. File keys point to the named section's raw archive and adjacent source receipts. All 2026 PubMed records in these additions have issue or article dates compatible with the cutoff. The Nov–Dec issue lead PMID 42957265 requires confirmation of the first date. The Russian differential review is in a 2025 issue with 2026 metadata. Retain these versions at screening. Resolve dates before synthesis and log genuinely later publications separately. Earlier title truncations and remaining source searches stay open.

Run `python -B check.py` with an optional raw directory. Preserve the section-name and raw directory structure. Review unlinked preprints and diagnostic sources before merging further records.
