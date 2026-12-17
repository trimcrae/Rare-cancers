---
id: DOC-EMC-REGISTRY-EDGES-20261217
title: What did the unusual diagnosis names lead to?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check historical names, diagnostic marker evidence and candidate matches from the mixed study screen.
scope: One secondary naming issue, its primary comparator and studies outside confirmed EMC. Partial checks only unless explicitly excluded.
audience: [external reviewers, maintainers]
---

# What did the unusual diagnosis names lead to?

[Checks](checks.csv) · [Scope decisions](coverage.csv) · [Source manifest](sources.json)

The [INSM1 paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9750778/) uses “extrasolar” and “extracorporeal” in its opening discussion of earlier work. References 21, 22 and 25 and the later Discussion identify the intended cancer as extraskeletal myxoid chondrosarcoma. The percentages beside reference 25 survive scrutiny. [Yoshida et al.](https://www.nature.com/articles/modpathol2017189.pdf) found staining in 28 of 31 cases with a confirmed rearrangement. Eleven of 187 comparison tumors also stained. A negative result cannot by itself rule out EMC. The six unspecified chondrosarcomas in the review's Table 3 require a different source check.

A recheck of the 1,625 available original XML bodies for the spelling myxochondrosarcoma returned four. The other hits were the [eribulin report](../eribulin/README.md), a [cerebellar case](https://pmc.ncbi.nlm.nih.gov/articles/PMC5708947/) and a [citation within an intracranial report](https://pmc.ncbi.nlm.nih.gov/articles/PMC3055022/). The PubMed title/abstract query without a qualifying word retrieved ten historical candidates, including two also found in our reference check. The more restrictive query with extraskeletal, extra-skeletal, soft tissue or NR4A3 retrieved zero. Search expansion is warranted. Do not assign the older bone and intracranial cases to EMC by name alone. Europe PMC requests did not yield comparable results.

**Outside the confirmed EMC evidence.** The [pazopanib abstract](https://pmc.ncbi.nlm.nih.gov/articles/PMC6473235/) gives 46.3% disease control but its own counts and Table 2 support 38.2%. None of eight chondrosarcomas in Table 3 has a specified subtype. In the [regorafenib report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7328961/) the complete histology account excludes EMC. The [crizotinib study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9145625/) and Supplementary Material 3 show that a gene mention can simply identify a pathway in another sarcoma.

[Additional source check for the guideline](../jseries/README.md). The HAL record for [the missing extremity study](https://doi.org/10.1016/j.ejca.2018.09.028) points to ISTEX. Its advertised full text returned an institutional sign-in page. The abstract alone cannot resolve the comparison. No absence claim follows.

Run `python -B check.py` or add the source directory to verify the article, supplement and retrieval receipts. Add the earlier systematic bodies/raw directory as a second argument to repeat the expanded XML scan. Only the named subset was checked. Look for subtype evidence in the mixed cohort and verify cited primary reports in the remaining diagnostic tables. All readings by AI.
