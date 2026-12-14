---
id: DOC-EMC-DRILON-FIRST-DROP
title: A separate check using the first drop after six months
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test how much the lower bound depends on rounding of published survival estimates.
scope: One step in the published Drilon chemotherapy curve.
audience: [external reviewers, maintainers]
---

# A separate check using one step

The [published curve](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ece3/2779719/265ab9bedd6a/nihms139129f3.jpg) in [Drilon, Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) allows a second conditional check. This uses the same image, without using either printed percentage in the arithmetic.

Read the first long drop after the plateau associated with six months. Assume an ordinary unweighted Kaplan–Meier curve, no late entry, linear plotting with zero at row 627.5, and at least one event in this drop. At most eight observations immediately before the drop would imply that the ratio of the next level to the current one cannot exceed 7/8. Ties can only reduce it.

The previous audit's probe columns 428 and 451 give rows 393.5 and 419.5. The ratio is (627.5 − 419.5)/(627.5 − 393.5) = 208/234. Allowing each of the three readings to vary by up to 1.5 pixels independently gives a minimum 205/234, just above 7/8. Thus at least nine observations remained at the start of this drop under those assumptions. **At two pixels this particular bound no longer excludes eight.** These margins are sensitivity scenarios. Changing the darkness cutoff shifts these readings by at most half a pixel across the four cutoffs tested. Line thickness and plotting error need separate consideration.

The short mark at column 415 follows the six-month tick and precedes the first drop. If this is a censor, at least ten observations were present at the beginning of that plateau. It is already behind the column 428 probe. The next short mark near 458 nearly coincides with a long drop around 461. Their strokes overlap. No ordering of these later marks enters this check. The [original article](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) lacks a risk table. Neither the number of distinct people nor the membership of the response groups follows from this calculation.

Run `python check.py` for arithmetic and add the original JPEG path to check its hash and image coordinates with Pillow. A second AI reading on 14 December 2026 used the earlier calibration and knew the question. This is a check on one published series, without independent human verification.
