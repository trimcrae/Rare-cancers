---
id: DOC-EMC-DIAGNOSIS-REFIT-20261216
title: Independent software checks of response and survival
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Challenge numerical findings using another statistical implementation.
scope: Xie response and survival by diagnosis, Oliveira survival by tumor size. AI calculations only.
audience: [external reviewers, maintainers]
---

# Could a different test give 0.08?

**Yes, under additional assumptions.** [Xie et al.](https://doi.org/10.2147/CMAR.S253201) report 0.08 in text and 0.14 in Figure 4. The appendix and figure support a candidate event order. In R, the ordered fit reproduces the figure’s hazard ratio 0.31 and interval 0.07–1.44, with a Wald p-value of 0.1352. The same fit’s likelihood-ratio comparison gives 0.0938. If events at 642 and 643 days are instead treated as simultaneous, the Efron method gives a likelihood-ratio p-value of 0.07996 and the exact treatment of ties gives 0.08413. Neither tied fit also reproduces the full printed hazard and interval. Comparing all nonconventional cases together against conventional cases gives a Wald value of 0.08128. Several calculations round to 0.08. Matching a rounded number cannot identify the analysis.

This is a conditional replication of the [model reconstruction](../model/README.md), with its proposed event order already known. It cannot resolve the original time precision, case linkage or choice of model. No comparison here establishes that apatinib benefits EMC more than other diseases. The separate response comparison using R’s Fisher test gives 0.7769 for the reported counts. It remains above 0.14 for every allocation of six confirmations among the eight appendix labels. A larger p-value leaves real differences possible.

[Oliveira et al.](https://doi.org/10.1038/modpathol.3880161) address a different population and question. R reproduces the [change from an inclusive to a strict size cutoff](../figures/README.md) and the illustrative alternative grouping. This cross-check changes software, keeping the same extracted source observations and assumptions.

Run `R --vanilla --slave -f verify.R` here with survival installed. [Script](verify.R) · [Recorded output](verified.txt) · [Xie inputs](../model/sources.json) · [Oliveira inputs](../figures/sources.json). The two group-specific survival outputs are diagnostics under hypothetical linkage only. The offline Python checks do not re-execute R. Independent human review remains necessary.
