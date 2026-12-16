---
id: DOC-EMC-SAFETY-PARTNERS-20261216
title: Can one denominator explain the published fusion frequencies?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Distinguish observations from people and test whether missing partner data suffice.
scope: Two GENIE 12.0 reports, eight partner percentages and subgroup counts.
audience: [external reviewers, maintainers]
---

# A missing subset cannot by itself reconcile all eight percentages

The [GENIE author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC11874058/) lists four EWSR1-positive counts totaling **450**. The next sentence gives eight partner percentages. If the authors used one common denominator with one observation per positive case, even dropping cases with unknown partners cannot produce all eight rates. That is a conditional result. The article could be counting several fusion records per tumor, using different denominators or applying another calculation.

| Test | What fits? |
|---|---|
| Nearest tenth of a percent at 450 | FLI1 180, WT1 99, ERG 23, NR4A3 11 and CREB1 8 are individually feasible. ATF1 6.1%, CREB3L1 3.2% and DDIT3 1.2% are impossible individually. |
| All eight simultaneously | Only 495 and 505 fit from 1 through 700. Allowing ties in either direction still requires at least 495. Truncation requires at least 485. |
| Try to disprove a transcription error | With **hypothetical** group totals of 214, 33, 16 and 232, the eight numerators could be 198, 109, 30, 25, 16, 12, 9 and 6, leaving 90 other observations. WT1 at 109/214 and NR4A3 at 10/16 reproduce the subgroup percentages. The [script](check.py) supplies a feasible allocation. It has no biological interpretation. |

These tests extend [smart-24](../smart/checks.csv) under one shared issue. Do not infer that there were 495 records or 10 cases. The 14 EWSR1 positives across bone ultra-rare types and the 14 entries labeled EMC in Supplement 3 refer to different group definitions. Neither 62.5% nor 2.4% estimates the fraction of EMC patients with this fusion.

## Check grouping before comparing numbers

Both studies use GENIE 12.0. Compare [Frontiers Supplementary Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890057/) with [S1](https://ndownloader.figshare.com/files/43139155), S2 and S3 in the [download record](sources.json). The declared chordoma grouping reproduces 98 from 88 plus 10. The mesenchymal counts match, while the dedifferentiated and EMC counts differ. The separate myxoid chondrosarcoma row must stay separate. The earlier paper explicitly tabulates samples. No public mapping in these comparisons establishes why 16 and 14 differ or whether the NTRK findings represent the same patient. Keep them linked pending a check of deduplication, filters, units and the partner counting method in the publisher version or analysis code.

Run `python check.py` to enumerate integer solutions. Supply the directory of six keyed files to verify original XML and supplement cells against their hashes. See the [five checks](checks.csv).
