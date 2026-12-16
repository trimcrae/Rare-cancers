---
id: DOC-EMC-REVIEW-XML-LOCATIONS
title: Where the disease name appears in mixed reports
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Route mixed studies to full-text verification without discarding references or inaccessible reports.
scope: All 1,983 candidate records carrying a PMC identifier in the initial 2,930-record inventory.
audience: [maintainers, external reviewers]
---

# Read tables as well as narrative

**159 records contain a specific disease term only in a table or its associated text.** Start with those tables, their headers, footnotes and patient disposition. In [one mixed treatment study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10206273/), for example, the term occurs in a row of the histology breakdown. Check diagnosis, enrolled versus eligible populations, treatment and reported outcomes against the original study before inclusion. This index makes no eligibility or error judgments.

[Locations by PMCID](locations.csv) cover every PMC identifier from the [initial inventory](../inventory.csv). The other 947 candidates require separate routes. These are candidate records, not independent studies or patients. Use the full combination of letters in each column, including when the priority label highlights just one location.

| First applicable location of a specific term | Records |
|---|---:|
| T, table including title or notes | 309 |
| B, body or appendix outside tables and figures | 521 |
| F, figure or associated text | 22 |
| R alone, structured references or citations | 193 |
| Other combination including title or abstract | 5 |
| No specific match in available XML with body content | 575 |
| Unknown, missing or incomplete XML | 358 |

Across overlapping locations **648** had a body mention, **309** a table mention and **127** both. Of the 852 with a body, table or figure mention, 740 had screening field `pending` at this checkpoint. A means article title, abstract or keywords. X covers remaining XML text such as metadata and notes. R takes precedence inside nested citations. Locations are structural approximations, including nested articles. A table signal can indicate a list of eligible diagnoses, a cited study or a differential diagnosis.

## Protect against omissions

[Script](check.py) normalizes Unicode, separates XML text nodes, folds case and replaces punctuation with spaces. The explicit English pattern includes extra-skeletal and extraosseous forms, selected misspellings, reversed order and soft-parts wording. Additional columns allow overlap and flag broader myxoid chondrosarcoma or chordoid sarcoma terms, selected fusion pairs, and nonspecific short forms including NR4A3 and EMC. No marker confirms histology. An initial test joined authors to reference titles and numbers to text. Separating nodes recovered 19 records previously marked no explicit match. Word splits, ambiguous acronyms, non-English names, scans, external supplements and unstructured lists still require direct review.

A reference-only signal cannot justify exclusion. [A falcine case](https://pmc.ncbi.nlm.nih.gov/articles/PMC5820899/) has a specific match only in references but uses broader language in the body and needs pathology review. Of 575 without a specific match, 22 have a selected gene-pair signal in narrative, figure or table text. No automatic exclusion is warranted in any category.

## Source identity and access on 16 December

The NCBI ID converter was checked for all 1,983 records. [PMC8645513](https://pmc.ncbi.nlm.nih.gov/articles/PMC8645513/) is the pleural effusion article, DOI 10.25259/Cytojournal_61_2020. The other [cytology case](https://pmc.ncbi.nlm.nih.gov/articles/PMC7827372/) is PMID 33500692, DOI 10.25259/Cytojournal_69_2019. The XML records agree. Keep separate. For [PMC6066791](https://pmc.ncbi.nlm.nih.gov/articles/PMC6066791/) XML uses 10.14694/EDBK_175378. Both Crossref routes return 10.1200/edbk_175378 and the same title.

We selected 1,241 digest-verified cached XML records and 401 fresh ones. Of these 1,642 files, 17 lack body, table or figure text and 1,625 supplied a location test. Two current versions could not be fetched (PMC5577945 and PMC7607515, earlier manuscripts scanned), and 11 XML files lacked version labels. Check current versions and public notices at extraction. The converter also identified five version 319 files recovered despite initial version 1 misses. Europe PMC fallback was stopped after repeated service errors. NCBI EFetch covered all 346 initial misses. It gave XML restrictions on all remaining 341. This is a restriction on that route. Public HTML, PDFs and supplementary material may still be accessible.

**Reproduce.** Run `python -B check.py` for offline ledger checks or append the external cache directory for hash checks, version, access and XML replay. Single-article [retrieval receipts](sources.csv) give URL, date, status, archive key and SHA-256 of saved XML. Use status 200 for the selected key. [Batch receipts](sources.json) include the converter, EFetch and Crossref lookups. Cache files are named by key and intentionally excluded from git. Fresh downloads can differ. Reverify changed files and rerun with `--create` after the cache argument in a separate working copy only after updating provenance. The script never fetches missing texts.

**Shelve as a standalone study.** This is a retrieval aid. Clinical interpretation, overlap and correction review remain pending across the inventory. Compare mixed-study tables with narrative and supplement extractions, then have independent readers verify both inclusions and exclusions.
