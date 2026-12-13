---
id: DOC-EMC-PUBLISHED-DESIGN
title: Review of two published sarcoma tissue markers
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Record the comparison before reviewing the individual gene results.
scope: Published HAR1B and HOTAIR measurements in 23 sarcoma tissue arrays.
audience: [external reviewers, maintainers]
---

# Local plan

The previous quality associations and the authors' identification of HAR1B and HOTAIR are known. Check all exact symbol matches in the original GPL21185 annotation. Preserve any annotation or workbook differences explicitly, without picking probes by outcome. Review the article and corrected tables. Compare published directions, fold changes and p values to the deposited measurements for all 23 FFPE tumors using GEO labels and the authors' reported method where identifiable. Check detection, reported flags, associations with global background, background outlier fraction, detection, and robustness to alternative normalizations. Keep each probe visible and report the gene median if more than one. Treat quality adjustment as descriptive. No analysis of cell models or other experiments and no inference of causation or clinical utility.

## Additional sensitivity after initial calculations

After observing that pooled residuals can shrink the contrast considerably, also fit a joint model with the group label and one ranked quality measure at a time. This adjusts both variables for the covariate and avoids interpreting one-sided residualization as a conditional treatment contrast. Include a separate model with slide indicators. These are descriptive checks on the same selected group.
