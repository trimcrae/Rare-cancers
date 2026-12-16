---
id: DOC-EMC-SAFETY-ADDITIONS-20261216
title: Report matching and public notice checks
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Identify repeat reports and prepare new candidates for screening.
scope: Reports used in this batch, with PubMed and Crossref linkage.
audience: [external reviewers, maintainers]
---

# Match reports before comparing counts

[63 keys](crosswalk.csv) map to 63 records. The [21 additional records](records.csv) need paired screening. Some are mixed-population sources, comparisons or notices. Being in this file does not establish eligibility. Compare the record field with previous ledgers before treating a finding as new.

The [request log](sources.json) records three PubMed fetches with 62 records, Crossref update queries over 62 DOIs, and two separate DOI lookups. For PMID 19309044 the Crossref title matches after punctuation and case normalization. The DOI-only INI1 paper uses its previous key. PubMed comment links stay distinct from corrections. Both services identify the [Molecules notice](https://doi.org/10.3390/molecules30112472), which concerns an affiliation. See the [trabectedin comparison](../trab/README.md). The third batch used the inventory PMID directly. An empty auxiliary search returned no usable list. A negative linked-notice search cannot exclude a publisher change.

A separate context check links five Figshare supplement DOIs and file numbers to their parent studies, verifies three Crossref identifiers, and checks PubMed identifiers for Tetta, Alliance and the AcSé correction. PubMed links PMID 37797643 to PMID 37429302. That link alone does not tell us what changed. These auxiliary checks are outside the 63-key notice search.

Run `python check.py` to check the two ledgers and identifier coverage or add the directory of keyed responses to reconstruct both from source. Recheck versions and read the linked comments before closing each file.
