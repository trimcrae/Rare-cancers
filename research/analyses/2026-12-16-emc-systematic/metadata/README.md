---
id: DOC-EMC-ERRORS-LINKED-METADATA-20261216
title: Which records need screening beyond the initial PubMed retrieval?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Preserve additional PubMed records and editorial links found by other routes.
scope: 1,850 linked PubMed identifiers outside the 681 original hits.
audience: [external reviewers, maintainers]
---

# Which records need reading beyond the initial PubMed query?

Of the 2,249 additional [inventory records](../inventory.csv), 399 lack a PubMed identifier and received a separate title screen. For the remaining 1,850, a PubMed lookup by identifier returned [1,849 records](linked.csv), including 1,768 abstracts. The missing identifier 34700853 yielded no document summary. [Crossref](https://doi.org/10.1016/j.ijrobp.2021.07.671) matches the European index's pediatric proton therapy title. Keep it in the queue. [Follow-up routes](proton.json).

We flagged 24 for [closer attention](../additional/README.md) by gene, disease or abbreviation in the title or abstract. For other records check the article body, tables, figures, supplements and registry, including mixed cohorts. None has been excluded by the algorithm. The [editorial metadata](relations.csv) include 58 ErratumIn links. Establish article eligibility and what each notice changed before interpreting these. Full screening and notice review remain pending.

To refresh metadata by ID, run `python -B fetchmore.py NEWDIR` outside the previous archive, then compare the new results to [the original requests and hashes](sources.json). Run `python -B check.py` for ID checks. Supply the external metadata/raw directory for hash verification and extraction. Only article identifiers, titles, indicator fields and editorial links are preserved here.
