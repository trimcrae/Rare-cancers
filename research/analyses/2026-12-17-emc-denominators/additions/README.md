---
id: DOC-EMC-DENOMINATORS-ADDITIONS-20261217
title: New routes to candidate reports
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile search hits and linked studies against the existing inventory.
scope: Targeted citation and comparator searches on 17 December 2026. The original 15 December cutoff remains fixed.
audience: [external reviewers, maintainers]
---

# New routes to candidate reports

The [route ledger](discovery.csv) preserves **69 occurrences**. Of these, 27 already had identifiers in the inventory or duplicated another route and 42 entered [the candidate register](records.csv). There are 39 new PubMed identifiers and three DOI-only keys in this snapshot. These are review candidates, including comparators and notices.

* Six complete Europe PMC citation responses yielded 18 occurrences. The source articles were [35454787](https://pubmed.ncbi.nlm.nih.gov/35454787/), [36636681](https://pubmed.ncbi.nlm.nih.gov/36636681/), [39228518](https://pubmed.ncbi.nlm.nih.gov/39228518/), [41055792](https://pubmed.ncbi.nlm.nih.gov/41055792/), [41630035](https://pubmed.ncbi.nlm.nih.gov/41630035/) and [41735186](https://pubmed.ncbi.nlm.nih.gov/41735186/). Exact request URLs and fingerprints are in [the receipts](sources.json). Future live lists may change.
* The [plasma report](../burden/README.md) prompted the Europe PMC query `("MEAF6-PHF1" OR "MEAF6::PHF1") AND (ossifying OR "extraskeletal myxoid")`. The [returned page](../burden/sources.json) accounts for all 43 occurrences. This is a search for candidate diagnostic comparisons. No automatic disease attribution follows.
* Eight further routes were a Crossref preprint relation, four references from chondrosarcoma coverage, one molecular review and two correction notices. See the adjacent imaging, chondroid and stains receipts. The [ethics notice](https://pubmed.ncbi.nlm.nih.gov/32656080/) and [biomarker notice](https://pubmed.ncbi.nlm.nih.gov/32611736/) retain their own identifiers separate from the corrected articles. Neither adds patients.

A [preprint](https://doi.org/10.1101/2025.08.22.25334220) appears on two routes. It has one key and remains linked to its [journal version](https://doi.org/10.1002/ijc.70403). Keep the two different archived objects titled “Bone and Soft Tissue Pathology” (PMC7104456 and PMC7104473) separately traceable. A shared title cannot reconcile their component abstracts. The [molecular review](https://doi.org/10.5603/ocp.2018.0045) carries a 2018 issue year and a 2019 online date. Carry the issue year in the register. Recheck public dates at synthesis and track any post-cutoff work separately.

Run `python -B check.py` for ledger checks and supply the additions raw directory to reconcile against the six source lists, query response and adjacent source files. [Paired readings](../screen/README.md) cover all 42. Next obtain the original subtype tables and unresolved citing passages. This targeted extension leaves the full multilingual refresh for synthesis.
