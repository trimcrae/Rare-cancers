---
id: DOC-EMC-ERRORS-TRIAGE-20261216
title: Two screening decisions for every PubMed record
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Preserve the first screening decisions, including proposed exclusions and disagreements.
scope: 681 PubMed records only. No final eligibility decisions.
audience: [maintainers, external reviewers]
---

# Which papers need a closer look?

Six AI workers each read two different batches of titles and available abstracts. They were instructed to decide without reading the paired worker's output, using the same eligibility rules. Each worker also contributed to other parts of this review. The two readings can share model errors and prior knowledge. No human has verified these decisions.

For PubMed rank 1 through 681, allocate reader 1 through 6 in rotation, then pair each with the preceding reader, wrapping 1 to 6. The [raw votes](reads.csv) use P for original clinical observations, H for hybrid, S for secondary, U for uncertainty, C for a notice, D for a different disease or incidental mention, L for laboratory, animal or other nonclinical work. The last two are proposals to exclude. Include a human case presenting an EMC diagnosis even if the abstract gives no later outcome. Preserve ambiguity around historical labels. [Batch generator](../search/blind.py) uses the archived XML and does not distribute abstracts.

The [paired decisions](decisions.csv) have 313 primary, 55 hybrid, 44 secondary and two notice agreements. **134 more agreed on uncertainty.** Both readers proposed the same exclusion reason for 94, including one without an abstract. Check these before excluding. All 39 differences require retrieval, including 17 with one proposed exclusion. For instance the readers flagged record 124 as a possible correction or uncertain. [The linked notice](../notices/README.md) resolves its role. Keep the original votes.

No paper has been excluded by code. Retrieve full articles for the 587 records without two matching exclusion decisions, check the other 94, and screen all records outside this arm. Do not treat the 587 as eligible reports. Run `python -B check.py` here to verify allocation, codes, PMID links and counts. See the [working protocol](../protocol.md).

## Title-only extension

Two separate AI readings also covered all 399 records without PubMed IDs in the [candidate inventory](../inventory.csv). [Title votes](titles.csv) use one-based inventory data row numbers, with the stable key alongside. Agreements comprised 142 primary, 18 secondary, 15 hybrid, one possible notice, 159 uncertain and 50 proposed exclusions. The remaining 14 disagreed. All six missing titles remain open. These were title-only assignments, including translated and original-language titles. Retrieve abstracts and verify the language and identity before assigning final eligibility. Do not combine these decisions with PubMed title and abstract screening as a single completed stage.
