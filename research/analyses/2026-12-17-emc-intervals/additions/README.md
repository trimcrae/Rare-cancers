---
id: DOC-EMC-INTERVALS-ADDITIONS-20261217
title: Targeted citation and trial links
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Track incoming references, clinical trial mentions and direct comparator leads.
scope: Supplemental searches after the locked inventory. No population estimate.
audience: [external reviewers, maintainers]
---

# Targeted citation and trial links

All returned [Europe PMC](https://europepmc.org/) citation lists for PubMed 32572850, 33801399, 36568164 and 33994796 and text searches for NCT01548144 and NCT02793050 are included. Seven further linked references come from the clinical sections. [Discovery](discovery.csv) keeps repeated routes and [records](records.csv) supplies 39 new identifiers and four identifier enrichments. No patient merge or eligibility inference. Exact title markup for PMID 34055346 is rendered as text. [Receipts](sources.json) include a supplemental XML retrieval pass. A text search cannot clear any report. Each lead retains its locator in the corresponding section. Verify publication date and source versions again at synthesis.

Run `python -B check.py` with the optional external raw directory. Next check the untyped treatment series and follow original trial-linked reports rather than treating a citation as replication.
