---
id: DOC-EMC-SAFETY27-20261218
title: What can the checkpoint toxicity series establish for EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Audit patient attribution, clinical outcomes and evidence reuse.
scope: Two mixed reports under amendment 3. AI review only.
audience: [external reviewers, maintainers]
---

# Checkpoint inhibitor associated celiac disease

AI review, 18 December 2026 UTC, amended protocol through amendment 3. Publication cutoff 15 December 2026. Human adjudication pending.

[Badran et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7319774/) (24 June 2020) identify **one person with reported EMC** among eight patients with positive tTG and clinical duodenitis after checkpoint inhibition. The original series provides no patient key for regimen, time to symptoms, biopsy, response to dietary treatment, further doses, tumor control or survival. The diagnosis could represent unmasking or a flare. There is no denominator for frequency among exposed EMC patients. No EMC-specific clinical conflict established.

[The later case series](https://pmc.ncbi.nlm.nih.gov/articles/PMC12994008/) (9 March 2026) cites this group in Table 1 with a spelling error. Its three original patients had other indications. Count the EMC observation once within this pair. Require a tumor and treatment record before linking other MGH reports. The [16 July 2020 notice](https://pmc.ncbi.nlm.nih.gov/articles/PMC7368468/) concerns authorship spelling only.

## Reading the checks

Rows 04–19 and 21 concern mixed or comparator evidence only. The strongest numerical discrepancies involve the diagnostic tTG summary and percentages. The tTG test assumes the same diagnostic draws as described. No corrected assay range can be recovered. The secondary rounded mean depends on row 07 and the continuation statement on rows 17–18. Do not count these uses as independent evidence. The possible denominator mismatch in row 21 also concerns the nausea test in row 06. Direction and threshold language in tissue comparisons depend on named comparators. Recheck raw tests and figure annotations before correction. None of these results measures EMC tumor immune phenotype.

These reports were selected from the mixed-study search after discovery. This packet tests identifiable EMC evidence and pertinent group summaries. It does not certify unrelated disease claims, every comparator test, or individual observations behind group statistics. No exhaustive forward citation search is implied. Reopen if patient-linked records, new notices or other versions appear.

Run `python check.py` offline or supply the raw receipt directory as an argument. The manifest includes the two original PubMed batches from the GEIS search, PMC XML, journal PDFs via PMC, the two-page appendix, notice and Crossref update queries. The direct JITC PDF request at https://jitc.bmj.com/content/8/1/e000958.full.pdf returned HTTP 429. The PMC journal PDF includes the correction note. Full texts remain outside the packet.
