---
id: DOC-EMC-LANDMARKS-SURVIVALPLOT-20261216
title: Does the prior survival discrepancy survive a wider reading?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Check whether displacement along the time axis could reconcile the printed 15-year result.
scope: A sensitivity check of the same archived figure, with a search for independent artwork.
audience: [external reviewers, maintainers]
---

# Does the prior survival discrepancy survive a wider reading?

[PMID:18951519](https://pubmed.ncbi.nlm.nih.gov/18951519/) · [archived Figure 2D](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ece3/2779719/d9a30dd2a67e/nihms139129f2.jpg) · [previous analysis](../../2026-12-16-emc-combination/courses/README.md)

The prior check varied the horizontal reading by six pixels. Here the test changes both the color selection and the distance. In the lower right panel, the previous calibration places years 10 and 15 at x = 629 and 702. At every column from 659 to 774 (roughly years 12 to 20), the blue curve lies near 52%. The preceding level near 58% is visible at x = 625–650. The drop near x = 651–654 is about three years before the 15-year mark. Vary both vertical anchors at 461.5 and 784.5 independently by four pixels, include censoring ink and allow half a percentage point rounding. The late readings remain below 57.5%.

The [Wiley version](https://doi.org/10.1002/cncr.23978) and specific repository, citation and metadata routes checked in [receipts](sources.json) did not yield independent final artwork. The earlier 10-year sensitivity finding remains conditional. Keep the 15-year discrepancy open. No substitute survival estimate, individual event sequence or statistical confidence interval follows from pixels. This is the same source and claim, so no second evidence row. The [separate check](../arrays/README.md) concerns receptor terminology.

Run `python -B check.py` or add an archival directory for Pillow and NumPy checks. The two windows were chosen after seeing the image. Seek version-of-record artwork and underlying survival tables before revising any prognosis.
