---
id: DOC-EMC-RAW-ADDITIONAL
title: Additional checks after the first array comparison
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Record the reason for additional quality comparisons.
scope: Same 23 GSE156344 tumors.
audience: [external reviewers, maintainers]
---

# Additional comparisons

The first pass found lower flagged fractions and lower global background in 112 of 130 responder comparisons. Decompose the aggregate flags. Test sensitivity of the original score and processing alternatives to each quality measure taken separately. Inspect residuals from a linear rank adjustment and score ordering in pairs with similar levels of quality (within three ranks), including a stricter within-slide subset. Check overall quality association within each outcome group to expose circular interpretation of pooled correlations.

Match the larger signed list to random gene lists sampled without replacement within bins of expression level, detection and variability. Compare a control based on all measured genes to the well-detected subset and show both arms. Keep the result descriptive because genes are correlated and the original panel arose through selection in another data set. Additional controls should be identified as exploratory, never a substitute for a new cohort.

After the first matched-panel run on quantile-normalized feature-extraction signals, I added a direct test on the same shuffled genes in the deposited normalized matrix and on quantile-normalized foreground. This avoids attributing any change in the benchmark to quality matching when preprocessing also changed. These use a shared set of controls, not independent tests.

After seeing the attenuation with increasingly strict detection filters, check whether *only* the smaller number of genes would plausibly account for it. Draw 5,000 subsets of the 193 measured list members for each filter, preserving the filtered sign counts but using every original probe for the sampled genes. Separately score the genes retained by detection using all their original probes. This distinguishes a change in gene composition from a change in which probes were used to summarize multi-probe genes.
