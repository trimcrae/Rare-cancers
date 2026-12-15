---
id: DOC-EMC-TOKAI-JAPANESE-PATH
title: Can we recover lung and bone outcomes from other Tokai reports?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test whether Japanese records or linked treatment reports identify an EMC course within the bone series.
scope: Japanese institutional searches, Tokai eribulin tables and a related chemotherapy cohort.
audience: [external reviewers, maintainers]
---

# A related Japanese cohort reports both sites but leaves their overlap unknown

The [CiNii record for Hagi et al.](https://cir.nii.ac.jp/crid/1870590493699546368) identifies the 59-person bone metastasis report by DOI, title and author list. The abstract does not identify any extraskeletal myxoid chondrosarcomas (EMC) or give their lung outcomes. A search for linked series led to new checks on two reports. Neither author overlap nor a shared consortium establishes shared patients.

## Between zero and nine could have had both sites in a later report

[Nakamura et al., 2026, Table 1 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC13256064/#cancers-18-01849-t001) share nine exact author names with the bone report. This separate study covers 131 patients aged at least 65 starting chemotherapy for advanced soft tissue sarcoma in 12 hospitals from November 2012 to December 2023. It cites the [2019 eribulin study](https://link.springer.com/article/10.1007/s10585-019-09980-3) at reference 22. It lists 84 lung, nine bone, 11 liver and 18 other metastatic site counts. Fifteen people are in an “Others” histology category. No EMC row or table crossing histology with site and treatment was found.

- The text gives 69 with metastases alone and 38 with both unresectable local disease and metastases. That makes 107 with distant spread. The four distant site counts sum to 122. Fifteen excess entries cannot identify specific overlaps.
- For **every** possible lung and bone intersection from zero to nine, the [check](check.py) constructs anonymous groups with those four margins and a union of 107. In particular all nine bone cases could fall among 23 people without lung findings, or all nine could fall among the 84 with lung findings. The other sites can accommodate either. This is arithmetic, with no assignment of a diagnosis or a probability.
- The same Results paragraph first gives 64 with unresectable local disease. The partition instead implies 24 + 38 = 62. Table 1 lists 64 with a primary site involved. Clarify the distinction, definitions and time points before using those totals. Changing the assumed number with distant disease cannot overcome a missing EMC label or response linkage.

The data statement offers access by request. No patient data were requested. An open companion table stratifying by site, histology and treatment would change this assessment. Keep this series separate from the 59 people with bone metastases.

## The earlier eribulin report leaves five records unaccounted for in its response table

An [earlier screen](../../2026-12-14-emc-mie/multi/README.md) had only the abstract. Direct Springer table pages for Nakamura et al. (2019) now allow the following checks.

| Group | [Table 2](https://link.springer.com/article/10.1007/s10585-019-09980-3/tables/2) | Partial response | Stable | Progression | Not evaluated | [Table 3](https://link.springer.com/article/10.1007/s10585-019-09980-3/tables/3) sum | Gap |
|---|---:|---:|---:|---:|---:|---:|---:|
| Liposarcoma or leiomyosarcoma | 37 | 3 | 15 | 15 | 2 | 35 | 2 |
| Other sarcomas | 45 | 1 | 13 | 25 | 3 | 42 | 3 |

The gaps equal the numbers labeled “not evaluated” even though those cells are already included. The printed totals could reflect an unreported subset, another response category or transcription. No complete-response row is displayed. Do not assume which outcomes account for the difference, or silently change the denominator to 77.

[Table 6](https://link.springer.com/article/10.1007/s10585-019-09980-3/tables/6) splits the 45 into 13 undifferentiated pleomorphic sarcoma cases and 32 others. [Phillips et al., reference to Nakamura 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC9014307/) attribute the single recorded partial response in this group to myxofibrosarcoma. Their three named instances of stable disease lasting at least six months also concern other diagnoses. This is a secondary account. It cannot identify the missing outcomes or an EMC exposure. Keep the [national surveillance EMC case](../../2026-12-13-emc-validation/eribulin/README.md) separate.

[Table 1](https://link.springer.com/article/10.1007/s10585-019-09980-3/tables/1) lists performance scores for 34 + 27 + 17 + 3 = 81. Tables 2 and [5](https://link.springer.com/article/10.1007/s10585-019-09980-3/tables/5) together support 28 at score one. Table 5 lists 44 of 82 strictly above age 60 despite a median of 60. If ages are integer years, both middle values must exceed 60 under that labeling. An inclusive category, rounding or a label issue could explain the difference. Table 1 counts 46 with metastasis alone and 23 with both, versus 47 and 22 in Table 5. Both sum to 69. Disease presence and the treatment target could differ. [Table 4](https://link.springer.com/article/10.1007/s10585-019-09980-3/tables/4) reports survival associations, without an EMC group.

Check the journal PDF, response denominator and any unlisted categories before considering a clarification. The PDF route returned the subscription preview. [Crossmark](https://crossmark.crossref.org/dialog/?doi=10.1007/s10585-019-09980-3) displayed current, Crossref returned no indexed updates and PubMed no linked correction. Unlinked notices remain possible. These exploratory checks add no EMC response to the paper.

## Search limits and replay

- [Initial scope](plan.txt). Fourteen CiNii searches covered the DOI, title, consortium, English and Japanese author forms, Japanese bone metastasis, sarcoma and meeting terms. They returned [188 unique records](cinii.csv) by CiNii ID, including seven consortium title matches. The [1997](https://cir.nii.ac.jp/crid/1571417125243320064) and [1999](https://cir.nii.ac.jp/crid/1573950399848802560) orthopedic meeting titles on bone spread have different authors and predate the recent Tokai publications by decades. The Japanese author and bone combination found a [renal cancer case](https://cir.nii.ac.jp/crid/1390869844366126720). The English name also found [leiomyosarcoma](https://cir.nii.ac.jp/crid/1873123768458377216). These queries are metadata screens, with targeted inspection only.
- WEKO repository searches in Mie, Nagoya, Nagoya City and Gifu using the consortium and bone-series title phrases yielded no hits. Mie's DOI query was empty. Mie returned two records for the first author, a [dissertation summary](https://mie-u.repo.nii.ac.jp/records/12324) and a [lung imaging paper](https://mie-u.repo.nii.ac.jp/records/12325). Visual AI inspection of the [scanned paper](https://mie-u.repo.nii.ac.jp/record/12325/files/2018DM1206.pdf), p. 3636, Table I found no EMC histology among the pulmonary nodules. This does not exclude EMC among all patients screened. J-STAGE author searches returned nine English and 20 Japanese records. A successful Japanese bone and author search pointed to the renal report. Five other combinations produced ERR_001. National Diet Library access timed out and J-GLOBAL returned 503. Conference coverage is incomplete.
- [Europe PMC citations](citing.csv) of the 2019 eribulin study yielded 14 records and ten accessible PMC articles with direct references. The additional groups above arose in this follow-up. The [Tokyo report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7709564/) uses myxoid chondrosarcoma without specifying extraskeletal origin, consistent with the earlier surveillance check. Four bodies were unavailable through this route. Crossref reported 15 citations, leaving a possible gap. Several Springer figure routes were rate limited. No absence claim beyond the inspected material follows.
- Run `python -B check.py` to reproduce the [counts](counts.csv) and bounds. The table extract uses zero-based row positions including headers. Paired columns preserve the publisher's left-to-right order. Supply a directory of cached responses named by [receipt keys](sources.json) to verify hashes, scan coverage, citation links and selected source cells using lxml. AI readings and arithmetic await independent human review.
