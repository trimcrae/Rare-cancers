---
id: DOC-EMC-FFPE-FOLLOWUP
title: Paired preservation sensitivity decisions
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Explain additional checks chosen after viewing results.
scope: Paired tumor RNA.
audience: [external reviewers, maintainers]
---

# Checks prompted by results

After observing the large downward movement of Figure 2C scores in sarcoma and colorectal data, and the reverse in breast data, rank measurements within each specimen across all available complete genes (or probes before collapsing array duplicates), then repeat the per-gene ranks. This reduces global scale effects and is a different score. Summarize matching quality without dropping pairs by measuring where each fixed specimen's genome-wide rank correlation with its matched frozen specimen falls among correlations with all frozen specimens. Use only the common complete measurements.

After observing the instability of the broad score, also restrict the paired sarcoma results to the genes scored in the earlier Yamada analysis. Independently check floor effects in these paired data by separating genes according to whether they clear the floor in 80% of the observations. Preserve both directions. These checks test sensitivity only. No treatment labels enter these checks.
