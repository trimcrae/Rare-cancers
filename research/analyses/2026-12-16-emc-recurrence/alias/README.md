---
id: DOC-EMC-RECURRENCE-ALIAS-20261216
title: Was the missing pediatric abstract about EMC?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate a recovered index entry and a real arithmetic discrepancy from evidence specific to EMC.
scope: Initial record A2523 and a later skull base series by the same group.
audience: [external reviewers, maintainers]
---

# A missing abstract and a diagnostic boundary

The [original retrieval](../../2026-12-16-emc-systematic/metadata/README.md) missed one PubMed record among 1,850 requests. The earlier Europe PMC lookup timed out. The new [core record](https://europepmc.org/article/MED/34700853) returns the abstract with a matching [2021 DOI](https://doi.org/10.1016/j.ijrobp.2021.07.671) and title. PubMed XML still returned an empty set and the web response was an interstitial. The publisher route failed. An author and diagnosis query independently returned the same text. Retain one report and leave both clinical screening votes pending.

**Do not extract an EMC denominator.** In the skull base cohort from 1984–2018 the abstract describes 42 mixed hyaline and myxoid, ten myxoid, four hyaline and four mesenchymal tumors. Those counts total 60 of 65. No extraskeletal identity is established. The surgical categories sum to 65. Gross total removal and biopsy are each given as seven patients and 6%. Each seven would be 10.8% of 65. The indexed wording alone cannot tell us whether the proceedings or the index introduced the conflict, or whether a count or a percentage should change.

A [later report](https://pubmed.ncbi.nlm.nih.gov/39303998/) spans 1981–2023, describes 79 conventional and five mesenchymal tumors and gives 9, 64 and 11 in the three surgical groups. Those counts sum to 84. Similar authorship, site and overlapping years warrant linkage review. No patient matching or public correction is established. No new EMC error is entered in the catalogue. Check original pathology definitions and the meeting page before deciding eligibility.

[Searches and hashes](sources.json) · Run `python -B check.py` or pass the directory of receipt-keyed files to verify archived text and identifiers. AI reading only.
