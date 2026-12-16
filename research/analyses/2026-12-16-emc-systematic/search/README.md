---
id: DOC-EMC-ERRORS-SEARCH-20261216
title: Broad retrieval for a systematic review of clinical reporting in EMC
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Preserve disease searches, bibliographic records, correction links and article-level coverage gaps.
scope: PubMed, PMC and two Europe PMC searches on 16 December 2026.
audience: [maintainers, external reviewers]
---

# Look beyond the disease name in the title

We collected 681 PubMed records (625 with indexed abstracts), 1,313 PMC records, 686 Europe PMC title or abstract hits and 1,511 Europe PMC unrestricted-field hits. Sources overlap. A full-text index may include a reference or a passing mention. It can also find one patient in a large trial. Neither source access nor eligibility follows from a hit.

[Query receipts and translations](sources.json) give every successful URL, date and response hash. [Record ledger](records.csv) preserves route and rank across the four searches. [PubMed editorial links](links.csv) include six ErratumIn links from parent articles, three reciprocal ErratumFor links and 18 comment relationships. The supplementary [title search](../supplement/README.md) adds other languages and publications. Check [notices](../notices/README.md) before inferring what was changed.

No language, error keyword, study design, outcome or date filter was imposed on these four searches. Apply the [cutoff](../protocol.md) at screening. Year is bibliographic metadata, which may reflect future issue assignment for a paper already online. PubMed used title and abstract terms, including historical terms and a gene plus sarcoma query. Two rare quoted phrases were unavailable in the PubMed index. See the translated query. The expanded full-text searches also cover fusion aliases. An earlier Europe PMC all-field request for the four disease spellings with pages of 1,000 failed with HTTP 503/500. The broader spelling and fusion query in pages of 100 completed. Searches are separate snapshots.

**Reproduce.** Run `python -B check.py` here. Supply an external cache path to also verify the saved search pages, PubMed order, linked notices, complete counts and extracted fields. To repeat live use `python -B fetch.py NEWDIR`, then `python -B pmc.py NEWDIR` against a new external directory. In a separate working copy, `python -B check.py NEWDIR --create` rebuilds the extracts. Changes in the online indexes and linked notices should trigger comparison and re-screening. Keep the December inputs and raw abstracts outside version control.
