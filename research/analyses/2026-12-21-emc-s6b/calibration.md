---
id: DOC-EMC-S6B-CALIBRATION-20261221
title: Figure S6 image calibration and sensitivity checks
kind: memo
status: live
date: 2026-12-21
last_verified: 2026-12-21
purpose: Independently recover the plotted expression levels without using external measurements.
scope: Dot detection, overlap resolution and axis checks for Figure S6 panels A and B.
audience: [maintainers, external reviewers]
---

# Blind digitization of PeerJ 21497 Fig S6A–B

Run `python digitize_s6.py S6.png --points points.csv --checks checks.csv` on the unscaled 3000 × 5100 PNG with SHA-256 `29932259e722fa46b84f01e2b662bcd58b66a108db669eca5035913eb9d8df03`. Tested with NumPy 2.3.5, SciPy 1.17.0 and Pillow 13.0.0. The PNG was the only measurement input.

The script uses zero-based pixel centers from the upper left. Each panel and gene has its own linear calibration, with `y = slope_px * expression + intercept_px`. The major tick labels were transcribed from the image. Centering the dark tick marks using edge coverage gives residuals below 0.002 px. The major gridline centers agree within 0.030 px. Panel A H1FX has only two labeled ticks, so its tick fit is exact by construction. The smallest scale is 141.86 px per log2 unit.

To model the gray dots, isolated circles on white were fitted to a 70% opaque gray disk with a 70% opaque black stroke. This gave approximate radius 10.624 px and half-stroke width 1.747 px. A clean vertical strip beside the points provides the background at each height. Nine central columns are omitted at the whiskers. The detector adds circles behind existing layers while the image fit improves sufficiently, then iterates local layer ordering and subpixel centering. Group sizes are checked after detection. Quartiles, published statistics and external expression data do not enter the fitting criterion.

The fit recovers 360 markers across 12 groups. The largest absolute residual over the included grayscale pixels is 9.79 on a 0–255 scale. The closest pair is panel B TYMS case ranks 15–16, just 1.53 px apart. Removing either of these and refitting the remaining 18 centers for five passes produces a peak residual of 78.7, with 207 pixels exceeding 12. A preliminary outline-only scan confused one with a whisker crossing. Use the layered fit in `points.csv`. Changing the minimum improvement from 75,000 to 50,000 or 100,000 gave the same detections and coordinates. Varying the mask from columns 116–124 to 115–125 or 118–123, the soft-L1 scale from 10 to 50, or the passes from three to six changed y by at most 0.006 px in separate runs.

The 36 quartiles including medians from the recovered points agree with independent box-rule centers within 0.083 px or 0.00056 log2. Extrema are taken from the points, as whiskers can end short of outliers. The final comparison uses a one-pixel sensitivity threshold for identifying matching groups, without a statistical coverage claim. Extra decimal places aid calculation. Tiny cross-group rank differences can be sensitive to pixel error. Ranks are local to each gene and group and do not link samples. These measurements cannot identify the source dataset or the diagnoses of subjects.
