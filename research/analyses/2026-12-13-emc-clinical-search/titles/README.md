---
id: DOC-EMC-LUNG-RESOLVED-TITLES
title: What the 54 missing titles and six archived abstracts add
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Close a title retrieval gap and check six earlier decisions against full reports.
scope: Follow-up of the earlier 646-record PubMed Central search.
audience: [external reviewers, maintainers]
---

# What the 54 missing titles and six archived abstracts add

**All 646 records now have titles. No new paper met the earlier title rule.** We also obtained article text for all six records previously selected from archived abstracts. None of the six supplied paired measurements of lung tumors linked to a systemic treatment.

These distinctions matter for interpreting those reports.

- [Clinical follow-up, section 3.5](https://pmc.ncbi.nlm.nih.gov/articles/PMC6011095/) reports one death due to lung metastases. It gives no lung response measurement during drug treatment.
- [Han, Figure 1 caption](https://pmc.ncbi.nlm.nih.gov/articles/PMC3029822/) places the reported disappearance after four chemotherapy cycles in a sacrococcygeal mass near the tailbone.
- [The cardiac case](https://pmc.ncbi.nlm.nih.gov/articles/PMC2949372/) describes tumor extending into the pulmonary artery and later regression under treatment. It does not assign regression to lung nodules.

## Scope and remaining limits

We preserved the [original search](../../2026-12-13-emc-lung-outcomes/search/README.md) and its 65 decisions. We used a single NCBI PMC summary request for the 54 missing titles and six archive-only matches. The title rule was the literal phrase “myxoid chondrosarcoma” with case ignored. All six earlier matches still qualified. They are reassessments, not additional patients.

As a secondary check we picked 16 of the 54 titles for possible clinical relevance or confusion between diagnoses. We checked text for 15, plus an [original scanned table on page 230](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e65e/471608/586e5f43e179/thorax00093-0038.png) for one historical report. The table lists a 1955 myxochondrosarcoma without primary site information. A [vulvar case](https://pmc.ncbi.nlm.nih.gov/articles/PMC3784128/) uses EMC to mean a different diagnosis, extraskeletal mesenchymal chondrosarcoma. Two registry reports concern skeletal primary sites. The other 38 had title checks alone. Neither this secondary search nor the original rule establishes complete coverage of mixed sarcoma studies.

[Review ledger](review.csv) · [Source receipts](sources.json) · [Checks](check.py)

Run `python check.py` from this directory. The prior discovery CSV can be supplied as the first argument, followed by an optional local cache of the raw downloads. The offline checks confirm the match set and coverage. Source hashes identify the versions reviewed. This resolves a retrieval issue without changing the decision on a standalone lung-response paper.
