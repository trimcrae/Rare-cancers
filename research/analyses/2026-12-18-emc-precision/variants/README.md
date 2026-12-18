---
id: DOC-EMC-RERECENT-20261218
title: Molecular labels and follow-up in five recent EMC reports
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Test alternative explanations for the imaging association and verify how variant cases are counted.
scope: Five partial Tier 1 reviews and selected linked passages. Human review pending.
audience: [external reviewers, maintainers]
---

# Molecular labels and follow-up in five recent EMC reports

All five remain eligible Tier 1 primary reports with partial AI checks. This is an extension of the presentation packet under the systematic protocol including amendments 2 and 3, with publication cutoff 15 December 2026. The questions were chosen after earlier results. No newly completed report, established duplicate patient or new independent reporting error is counted. Human adjudication is pending. Report identifies the anchor, including for checks of its later interpretation, and root includes the anchor and outcome. Cross-report patient linkage remains provisional.

## What the public evidence resolves

- [Ashburner](https://doi.org/10.1007/s00256-025-05050-w) uses EWSR1 in the original Results and Table 3. [HGNC:3508](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:3508) supports correcting the gene symbol in Fig 3A. This strengthens presentation-40 without verifying panel identity. Fig 3B cannot establish a morphology exclusive to FUS. The later [two-case Discussion](https://doi.org/10.1007/s12672-026-05818-z) uses ref 6 for imaging features.
- [Gjeorgjievski](https://doi.org/10.1016/j.humpath.2025.105719) and [Chen](https://doi.org/10.1111/his.70131) share just one named fusion pair in the two abstracts, conditional on unchanged diagnoses and one pair per case. Their NR4A2 partners differ. [Qeios version 4](https://doi.org/10.32388/VL3LJR.4) p2 ref 3 is compatible if read as two FUS::NR4A3 among five variants. Counting FUS irrespective of partner gives three. This is an ambiguity of scope. Neither tally is a population prevalence.
- [Güler Çekiç](https://doi.org/10.1111/jog.16235) cites a PET case with abdominal wall uptake. The index abstract gives no basis to transfer that site. The ankle article's two uses of the index report were already addressed in ankle-24 and ankle-25.
- [Widagdo and Basuki](https://doi.org/10.15674/0030-59872026191-95) give aggregate MSTS percentages. Even the highest allows six distinct integer profiles under the [original instrument](https://pubmed.ncbi.nlm.nih.gov/8425352/). The abstract does not identify the version.

## Alternative explanations for Table 3

The reported MRI p-value could come from a global comparison. Assuming the ten patients in Table 2 exhaust the positive endpoint, at most ten could be positive in each tested subset. For each feasible nonzero event total, check.py enumerates allocations at fixed group sizes and sums probabilities no greater than the candidate table's probability. Only the hypothetical allocation 3/6 solid, 6/18 mixed and 0/10 sparse reproduces .035 to three decimals under this model. The denominators use rounded percentages and the assumption that all 34 were classified. This extends presentation-38. The binary contrast shown in the table is different. Similarly the genetic p-value is numerically attainable by combining the four FISH observations with six non-EWSR1 fusions in one residual group (two FISH categories, four observations). Neither reconstruction identifies actual cells, direction, testing method or missingness. Other analyses could yield these values. Seek the full Methods, event cross-tabs and prespecified contrasts before interpreting any particular comparison.

## Access and replay

The 2–6 file prefixes reuse the presentation receipts and dates. Numbers starting 44 or 71 with ten digits identify OpenAlex citing-work filters. The single pages returned two, one, one, one and zero records respectively in presentation order 2–6. All were already indexed. Actual passages examined in two, ankle and pre. Chen and Suemitsu citing passages remain unavailable. The e-prefixed Europe PMC files are abstract evidence only. The ag manuscript supplies comparative morphology. No comprehensive audit of linked reports is implied. See coverage.csv for remaining needs. Alternate OJS paths returned 503. Additional Wiley routes returned 403. PubMed browser checks and the NCBI gene interstitial were unusable. Metadata alone cannot clear unavailable content. Correction screening from presentation stands pending refresh.

Run `python check.py` for the arithmetic and packet structure, or `python check.py /path/to/raw` with the local receipts and pdftotext for hash and content tests. The cache is separate. Independent readers should check both exact enumerations, compare the caption with the molecular rows, and test the stronger and narrower readings of the FUS statement against ref 3.
