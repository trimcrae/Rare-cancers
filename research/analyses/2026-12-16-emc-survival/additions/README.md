---
id: DOC-EMC-SURVIVAL-ADDITIONS-20261216
title: Which reports and earlier versions should enter screening?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Resolve missing and duplicate identifiers, notice links and earlier versions.
scope: Thirty targeted reports plus one generation of linked publications.
audience: [maintainers, external reviewers]
---

# Which reports and earlier versions should enter screening?

**Six further journal reports, one linked editorial and one earlier manuscript need screening.** These reports include other diseases and mixed populations. No new patients or errors can be inferred from their identification. A separate apparent addition matches an existing record.

## Reconciling the reports

The [crosswalk](crosswalk.csv) joins lowercase DOI to record identifier. The 30 inputs comprise 24 distinct keys from the apatinib, death, imaging, posthoc, radiomics and young checks plus the cabozantinib report and screening positions 32, 43, 65, 95 and 235. The `origin` field gives section and check identifiers or selection positions. The [initial inventory](../../2026-12-16-emc-systematic/inventory.csv) contains 23 direct DOI matches and one further match by PubMed ID, PMC ID and title. No remaining match appeared in the [previous additions](../../2026-12-16-emc-recurrence/additions/records.csv). The `rows` and `screen` fields preserve the original inventory links and historical routing, even when later decisions exist.

- [Oncolytic virotherapy](https://doi.org/10.3892/ol.2024.14377) maps to [PMID 38638849](https://pubmed.ncbi.nlm.nih.gov/38638849/) and PMC11024735 at C2200, which lacks a DOI and year. Join the apatinib citation check to this record once.
- [Records](records.csv) contains this alias, the six new candidates and two linked publications. All six candidates have PMC identifiers. They address age and treatment outcomes, proteomics, tumor boards, surgery, radiotherapy or clear cell sarcoma. Assess EMC relevance passage by passage.
- The [cabozantinib study](https://doi.org/10.1158/1078-0432.CCR-21-2480) has one PubMed `CommentOn` link to an [issue editorial](https://pubmed.ncbi.nlm.nih.gov/35045957/). That editorial links back to three studies. Its index entry establishes neither the wording of a claim nor a correction.
- The same study has five Crossref `has-preprint` links. The targets resolve to three [supplement versions](https://api.figshare.com/v2/collections/6531276/articles) and two identifiers for the collection. Keep these with the underlying report. The [clear cell case](https://doi.org/10.1159/000534935) links to a [CARE checklist](https://doi.org/10.6084/m9.figshare.24711756). This is supporting material.

## One study with two manuscripts

The [November 2023 preprint](https://doi.org/10.1101/2023.11.18.567667) and the [May 2024 article](https://doi.org/10.1038/s43856-024-00522-x) have different titles. The [bioRxiv record](https://api.biorxiv.org/details/biorxiv/10.1101/2023.11.18.567667) and reciprocal Crossref links establish their relationship. OpenAlex returns the journal article for both DOI requests. Preserve separate manuscripts in one family and leave the preprint's OpenAlex ID blank. Its Crossref reference 13 points to the same [young adult series](https://doi.org/10.1089/jayao.2020.0010) used in the article. Both introductions give the same sentence describing chemotherapy resistance among younger patients and cite reference 13. The claim was present in the preprint. Keep both uses under the same conditional interpretation in young-32, with one source and no independent replication.

## How to check

Under the [protocol](../../2026-12-16-emc-systematic/protocol.md), compare identifiers including alternate DOIs and titles normalized to lowercase letters and digits after Unicode decomposition. This may miss translations or shared patients. No language restriction was applied. All additions were in English based on PubMed metadata or the preprint abstract. Dates reflect electronic publication, issue date for the editorial, and version 1 posting for the preprint. All precede the 15 December cutoff.

[Receipts](sources.json) give 16 December queries, results, failures and hashes. PubMed DOI searches returned all 30 inputs. Verify each against its own article identifiers. Check one generation of PubMed comment and correction links and Crossref relations and update filters, including the linked documents. These queries identified no formal correction. Incomplete indexing and silent revisions remain possible. Individual DOI retrieval recovered metadata after initial rate limits. The preprint has Europe PMC identifier PPR762588. Direct full text requests failed. The [Europe PMC bulk archive](https://ftp.ebi.ac.uk/pub/databases/pmc/preprints/) supplied the preprint in PPR634307_PPR805750.xml.gz. Compare it to [the article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11102500/).

Run `python -B check.py` here. Supply the archived receipt directory as one argument to replay the metadata and relation checks. With the surrounding files present the script also checks the original inventory, previous additions and six source ledgers. This is AI-assisted identification. Independent human verification and screening remain pending. Next, check the editorial text and resolve the new candidates against study families before synthesis.
