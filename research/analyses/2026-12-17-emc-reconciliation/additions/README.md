---
id: DOC-EMC-RECONCILIATION-ADDITIONS-20261217
title: New records and earlier versions
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Keep a reproducible account of discovery, duplicate links and dates.
scope: Public follow-up to clinical, molecular and mixed tumor sources.
audience: [external reviewers, maintainers]
---

# New records and earlier versions

[Discovery](discovery.csv) contains 604 incoming links, 419 new records, 184 matches and one alias for PMID 32579783. [Records](records.csv) registers the additions and that alias. The file column in discovery points to a section and the download key in its sources.json. Source-specific queries, controls and failures are preserved there. These are retrieval candidates. The 370 citations to a linked non-EMC cohort report were separately checked for direct leads in [trialcut](../trialcut/README.md). A citation alone is insufficient.

[Date checks](dates.csv) cover 54 boundary-year records. Signals comprise 41 electronic dates, ten PubMed postings, two Europe PMC preprint dates and one Crossref publication date. All are on or before 15 December 2026. Four book chapters carry a 2027 print year with electronic publication in October or November 2026. Keep separate editions, including 77 and 93, and 113 and 142 in the [roster](../screen/roster.csv), which have different chapter DOIs. Check the editions before attributing repeated results. Confirm first public dates before synthesis and register later work separately.

Use check.py with the raw additions folder and adjacent source folders to verify the discovery identifiers, receipts and dates. Follow-up is targeted. Refresh multilingual queries and forward links before estimating completeness.
