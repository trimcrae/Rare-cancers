---
id: DOC-EMC-DSS-FORWARD-CHECK-20261213
title: Has anyone repeated the Japanese registry survival medians?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Determine whether the two disputed survival medians have been corrected or repeated.
scope: Public citation and correction records for Masunaga et al. checked on December 13, 2026.
audience: [external reviewers, collaborators]
---

# No repeat verified, one citation unresolved

The [publisher's article](https://link.springer.com/article/10.1186/s13018-025-06245-6) still pairs 38 and 41 months with both follow-up and disease-specific survival. Neither can be the survival median for its group given the five-year estimates. The [registry audit](../prognosis/README.md) explains the conflict.

**No linked correction surfaced.** Crossref reported zero updates. The [PubMed record](https://pubmed.ncbi.nlm.nih.gov/40885991/) had no linked comment or correction. Searches by title terms in PubMed and by DOI or correction title in Europe PMC found the original paper alone. A correction under another title or an unindexed update could be missed.

**One citing paper was identified.** OpenAlex and Semantic Scholar returned the same [review by Nagy et al.](https://pubmed.ncbi.nlm.nih.gov/41930936/). Crossref reference 156 confirms the citation. The review's abstract uses neither figure. No citation passage was available through Semantic Scholar and the journal request returned HTTP 402. Europe PMC's zero citing records miss this confirmed link.

Within the single confirmed citing paper the number repeating either median is therefore **zero or one**. This gives no upper bound for unindexed publications. Two additional OpenAlex text matches cite different Masunaga studies. A separate [38-month result](https://pmc.ncbi.nlm.nih.gov/articles/PMC12910854/) concerns EWSR1::PBX3 myoepithelial tumors. The [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) uses 41 months for individual case outcomes. Neither is evidence of repeating a registry median. A meeting PDF also matched the broad search. Its text extraction was incomplete.

[Retrieval log](sources.json) includes response hashes, dates and queries. Run `python recheck.py` to retest the index counts against live services. The script skips the meeting PDF and denied article request in live mode. Indexes may change. For an offline audit, pass a directory of saved responses named by log key. Citation context and alternative text matches were checked manually.
