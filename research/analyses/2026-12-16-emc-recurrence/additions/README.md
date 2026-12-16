---
id: DOC-EMC-RECURRENCE-ADDITIONS-20261216
title: Which linked reports were missing from the initial EMC inventory?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Recover linked records, identify duplicate keys and separate formal corrections from commentary.
scope: Report identifiers from two evidence ledgers and one generation of linked PubMed comments or corrections for newly looked up records.
audience: [maintainers, external reviewers]
---

# Which linked reports were missing?

**24 reports need screening.** Of these, 21 have PubMed and PMC identifiers, two have journal DOIs without a PubMed match in this search, and one is a [Cologne thesis](https://kups.ub.uni-koeln.de/80470/). They were found through targeted comparisons, often in mixed or different diseases. Their presence does not establish eligibility, independent patients or new EMC outcomes.

The [earlier table review](../../2026-12-16-emc-tables/evidence.csv) contributes 27 report keys and the current section ledgers contribute 53. Both use [one review](https://doi.org/10.1093/oncolo/oyaf337), leaving 79 distinct keys.

|Reconciliation against the [2,930-record inventory](../../2026-12-16-emc-systematic/inventory.csv)|Reports|
|---|---:|
|Matched directly, including search of alternate DOI entries|54|
|Matched by other identifiers after DOI lookup|1|
|Additional reports from the current ledgers|23|
|Additional report from the earlier classifier work|1|

**A duplicate recovered.** The [trabectedin report](https://doi.org/10.1371/journal.pone.0280508) maps to [PMID 36857355](https://pubmed.ncbi.nlm.nih.gov/36857355/) and PMC9977011, both already in C3051 beside the matching title. The DOI and year were blank. Preserve that record and its pending decision. By contrast, the [pediatric classifier](https://pubmed.ncbi.nlm.nih.gov/39567898/) has no match. Its linked discussion of other tumor types warrants separate review from the EMC classification results.

## One public repair and two comments

Three further rows are linked publications, kept outside the 24. PubMed and Crossref identify a [23 June 2025 correction](https://doi.org/10.3390/cancers17132096) to the [Gonzalez review](https://doi.org/10.3390/cancers17030401). The authors report an omitted Table 3 and missing text citations about surgical margin classification. All six rows of the restored table match the notice cell by cell after removing whitespace. The notice does not address the [ultrasound study](https://doi.org/10.1186/s40644-023-00645-9) cited at reference 111. Count the repair once with [the linked check](../links/checks.csv) and keep it outside EMC-specific outcome corrections.

A [letter about treatment comparisons](https://doi.org/10.21037/atm-21-7018) questions trial counts in the Dang synthesis. A [pathologic response editorial](https://doi.org/10.1001/jamaoncol.2022.7940) links to two studies. These are comments. Neither linkage alone establishes a correction or endorsement. The editorial full text was unavailable on the routes tried.

## Reading and reproducing the supplement

- Filter [records.csv](records.csv) on `candidate` for the 24 additions. `existing_alias` preserves the duplicate, while `linked_notice` and `linked_comment` preserve the three additional documents. Join the lowercase `key` to the evidence ledgers. `record` gives the proposed stable identifier. `origin` lists the source section and check IDs or a directed PubMed link. The study ledgers, initial inventory and earlier screening remain unchanged by this supplement.
- Under the [dated protocol](../../2026-12-16-emc-systematic/protocol.md), compare case-insensitive identifiers including `other_doi`, then check recovered PubMed, PMC and OpenAlex identifiers and normalized titles. All additional records are in English. No language filter was applied. Exact matching can miss titles in translation, older versions and overlapping cohorts.
- [Receipts](sources.json) preserve queries and routes on 16 December. PubMed article-identifier search found 22 of 24 DOI queries. Only the article's own ID list is used, excluding cited references. Crossref and OpenAlex cover all 27 queried journal items including linked publications. Five Europe PMC requests failed in transport and two returned 503. The classifier was recovered by PMID. A failed PMC XML route for the JAMA trial was covered by [PMC HTML](https://pmc.ncbi.nlm.nih.gov/articles/PMC10064283/).
- Dates preserve available precision. The [nodal review](https://doi.org/10.5603/ocp.100872) p 1 gives 12 August 2024 for early publication despite 2025 issue metadata. The [J Cancer report](https://www.jcancer.org/v16p0135.htm) gives 1 January 2025 despite an earlier OpenAlex date. For the thesis, use the repository datestamp of 15 June 2026 for availability. The landing page labels the text English and supplies a German abstract. These dating choices are all safely before the 15 December cutoff. Earliest dissemination is not established for every version.
- Run `python -B check.py` in this folder. Pass the receipt directory as one argument to verify archived hashes, rebuild metadata and compare the public correction. With Poppler available the script checks two PDF dates. The exact linked URLs allow a new retrieval, though the live files and service results can change.

This is AI-assisted identification and verification. Independent screening and human adjudication remain pending. Next, reconcile translated or alternate titles and study families, prioritize the imaging review and treatment comparator issues, and check trial reports against the published critique. No estimate of error frequency follows from this selection.
