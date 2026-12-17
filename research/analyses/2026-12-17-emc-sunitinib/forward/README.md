---
id: DOC-EMC-SUNITINIB-FORWARD-20261217
title: What did later reports use the mixed sunitinib trial for?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Separate database citations from actual use of the patient outcome.
scope: One forward search with linked case and treatment readings, no estimates of frequency.
audience: [external reviewers, maintainers]
---

# What did later reports use the mixed sunitinib trial for?

[George et al.](https://pubmed.ncbi.nlm.nih.gov/19451429/) enrolled one patient with EMC. In the [2012 case report](../course/), citation 32 supports activity in other sarcomas. No response for the earlier patient can be inferred from that passage. A later table listing sunitinib in EMC does not by itself establish reliance on this earlier patient.

## Reproduce the search

Use the dated URLs and SHA-256 values in sources.json. For PubMed cited-in links use pm in sorted PMID order. For OpenCitations use oc in response order and for Semantic Scholar use ss in response order. Preserve all 141 + 299 + 314 rows, mapped to 348 provisional keys in discovery.csv. These are sightings. Coverage and chronology vary between services. No complete citation census is implied. Search PubMed for the combined PMID list in batches of 50, then Crossref for additional DOIs. Keep original identifiers even where they disagree.

Two OpenCitations hits pair a notice PMID and an original paper DOI. PubMed explicitly links a [retraction](https://pubmed.ncbi.nlm.nih.gov/36303190/) and a [corrigendum](https://pubmed.ncbi.nlm.nih.gov/29485136/) to their respective parents. Counting them as independent endorsements would mislead. Neither notice establishes a correction of EMC outcomes. See relationships.csv for these and the other four exceptions, including an unindexed PubMed identifier. Check the possible duplicate renal leiomyosarcoma records at screen ranks 329 and 486 separately.

## Follow the text

From PubMed records with PMC IDs plus three specified controls, 110 of 125 XML requests yielded usable files. Search back references by PMID, DOI or combined name and title terms. Test body links by exact rid token. There were 107 files with matching reference candidates and 92 with explicit links. Citation ranges, missing body markup and alternate versions can defeat this pass. Scan body text for the expanded disease name or EMC and EMCS. Inspect the twelve matches in queue.csv with the neighboring text, then prioritize full-text verification of the treatment series and mixed cohorts. Table-only, alternate-language and spelling variants require further review. A missing string does not justify exclusion. Check the references and table citations in the [2017 treatment review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5455204/) against the ten-patient series next.
