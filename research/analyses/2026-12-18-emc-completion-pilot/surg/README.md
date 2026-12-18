---
id: DOC-EMC-SURG35-20261218
title: Can a swap reconcile the Korean survival curve?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Test the consequences of a survival discrepancy for the observation subgroup.
scope: Partial AI reassessment of Kong et al. Independent review pending.
audience: [external reviewers, maintainers]
---

# Can a swap reconcile the Korean survival curve?

[Kong et al.](https://jkoa.org/DOIx.php?id=10.4055/jkoa.2022.57.4.300) recorded no deaths among five patients observed for lung metastases. [Table 2](https://jkoa.org/ArticleImage/0043JKOA/jkoa-57-300-i002-l.jpg) supports this statement. Their median recorded time after metastasis was 28 months assuming a shared diagnosis clock. One of these patients had 39 months of follow-up, the apparent first death time in [Figure 1](https://jkoa.org/ArticleImage/0043JKOA/jkoa-57-300-g001-l.jpg).

The table gives death times of seven and 56 months. Holding all durations fixed, only two possible pairs of deaths match the plotted steps. Each would require changing a survivor's status. **The graph cannot identify which patients died.** Simply swapping seven with 39 months leaves either a recurrence at month 25 or the [three-year scan](https://jkoa.org/ArticleImage/0043JKOA/jkoa-57-300-g003-l.jpg) outside follow-up under the stated assumptions. Keep the table and graph separate pending dates, death indicators and time origins. Neither supports preferring observation over surgery.

This extends the earlier kr31 checks without adding an independent conflict. No retraction flag or update-to notice appeared in the reused OpenAlex and Crossref records. The check does not rule out separate notices. Article images lack the [Table 1](https://jkoa.org/ArticleImage/0043JKOA/jkoa-57-300-i001-l.jpg) footnotes and the publisher PDF returned a loading page. [Ogura](https://doi.org/10.1007/s00402-012-1557-9) supports late failure, but the actual fraction remains uncertain. [Paioli](https://doi.org/10.1245/s10434-020-08737-7) lung surgery details remain inaccessible. Verify historical pathology in [Chang](https://doi.org/10.4055/jkoa.1995.30.4.1084) and Kim et al. (1997, ref 10), and complete the background and classification checks before closing this report. No new screening decisions.

Run `python check.py` for the calculations or add a raw directory to validate [source hashes](sources.json). Receipts include failed retrieval of the [cryosurgery](https://doi.org/10.15674/0030-59872026191-95) and [diagnostic mimic](https://doi.org/10.9734/aorj/2026/v9i1159) cases. Their prior abstract reviews remain partial.
