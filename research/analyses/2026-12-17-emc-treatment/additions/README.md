---
id: DOC-EMC-TREATMENT-ADDITIONS-20261217
title: How were the new leads counted?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Trace the 160 additions and 86 repeated links to public sources.
scope: Targeted register, reference, citation and multilingual searches under the original cutoff.
audience: [external reviewers, maintainers]
---

# How were the new leads counted?

[Discovery](discovery.csv) records 246 links to additional or previously registered identifiers. The first part of file names the section, the rest its response key in sources.json. The [160 additions](records.csv) include editorial material, notices, trials, contextual comparators and two references of uncertain identity. They are not 160 eligible papers. The [public identifiers](sources.json) allow follow-up. Search hits that only list citing items are documented with their parent in the passage ledgers. Keep screening these for new leads.

* The [Japanese ledger](../compare/japan.csv) preserves 59 hits, including 28 additions. Among the [new readings](../screen/roster.csv), ranks 34 and 49 concern the same author and similar forearm and lung titles, with different years and pages (1997 S1151 vs 2005 1569–72). Link as possible presentations of one case. Ranks 28 and 36, and 51 and 52, may link project records with articles. Compare authors and research outputs. Similar generic foot and two-case titles do not establish identity.
* Ranks 113 and 118 have the same title. PubMed explicitly links a [parent](https://pubmed.ncbi.nlm.nih.gov/31081028/) with a [public correction](https://pubmed.ncbi.nlm.nih.gov/31168580/). Keep the three comments with the same study and see [notice](../notice/README.md). Rank 160 is a separate editorial on the [lung ablation study](https://pubmed.ncbi.nlm.nih.gov/34612679/).
* Retain references 10 and 14 from [Menezes](../reuse/README.md) as provisional pointers until a reliable bibliographic identity is found. The other disease at the exact pages of 14 is a distinct contextual comparator. No outcome inferred.
* Publication years run through 2026. For 17 new PubMed entries with a 2026 issue year, check online or issue dates. Three other 2026 DOI entries have Crossref dates in March, April and October, one an OpenAlex date in May. None identified as first appearing after 15 December. Reconfirm dates for ambiguous versions before synthesis. Keep future additions outside the frozen 2,930.

Run python -B check.py optionally with the additions/raw directory to replay source checks including pdftotext. Next retrieve the potential Japanese version pairs and determine overlap before combining any patients. The comprehensive search refresh remains due at synthesis.
