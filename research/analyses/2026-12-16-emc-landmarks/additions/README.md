---
id: DOC-EMC-LANDMARKS-ADDITIONS-20261216
title: Link new discoveries without replacing the original inventory
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Keep versions, collateral records and duplicate aliases traceable.
scope: Records from citation checks, registry-linked meeting reports and public identifiers.
audience: [external reviewers, maintainers]
---

# Link new discoveries without replacing the original inventory

[Discovery paths](discovery.csv) include 152 lookups resolving to 149 record keys. Of the lookups, 133 introduce keys, six add identifier information to established keys and 13 repeat known links. The [registration rows](records.csv) include only new keys or expanded identifiers. The [catalogue](../catalogue.py) resolves each path against the prior inventory. A matching PMID, DOI or PMCID supports identifier reconciliation. Similar participants or titles alone do not.

The paths include the forward and backward sources selected for wound and pulmonary checks, the linked reports used for radiation, expression and disease classification, related meeting records and selected sarcoma comparators. They are a mixed queue with contextual controls, including unrelated diseases. Other background citations remain in individual passage logs. This is an incremental extension, without a new search cutoff. The 2026 dates inspected were within the 15 December window, including index dates for gray literature. Verify dates against the source before inclusion. No new record is eligible by default.

Retain the GEIS 2003 precursor under meeting and number pending recovery. Its source is the *later* abstract citing it. Keep interim reports and final trial reports distinct. Reconcile shared cases before synthesis. Next pair the 133 additions, checking title, language, corrections and aliases first.

Run `python -B check.py` or supply the additions raw directory with sibling source directories in the layout recorded in the file column. The [receipts](sources.json) cover additional PubMed and Crossref calls. Other files inherit receipts from their respective sections.
