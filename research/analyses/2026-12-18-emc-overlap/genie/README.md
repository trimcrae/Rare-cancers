---
id: DOC-EMC-GENO28-20261218
title: Which genomic findings can be attributed to EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Separate sample counts, molecular findings and diagnostic revisions from evidence of treatment benefit.
scope: Two mixed retrospective genomic reports reviewed under amendment 3.
audience: [maintainers, external reviewers]
---

# Which genomic findings can be attributed to EMC?

## One reported NTRK-positive patient in GENIE

[Pestana and Serrano §4.2.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890057/) report **one patient labelled extraskeletal myxoid chondrosarcoma (EMC)** among four NTRK-positive patients in their bone group. [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC9890057.1/fonc-12-1079909-g002.jpg) actually names EMC separately. Its crowded labels reconcile if the authors allocated whole percentages to total 100 using the largest fractional remainders of the [S3 sample shares](https://pmc-oa-opendata.s3.amazonaws.com/PMC9890057.1/Table_1.docx). That example cannot establish the plotting method or the patient distribution. S3 lists 16 EMC samples and totals 1,090 samples against Table 1's 1,088 in 978 people.

The [other GENIE v12 analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC11874058/) specifies NTRK3 in [S3 row 47](https://ndownloader.figshare.com/files/43139149). Possible overlap precludes counting independent confirmations. Neither 1/16 nor the other analysis's 1/14 estimates prevalence for the first study. Histology confirmation, individual fusion details, assay coverage and treatment eligibility remain open.

The pooled future-target count also needs reconciliation. Tables 3–5 give **197 memberships at most for 202 reported patients**. A person appearing twice would further reduce the distinct total. The rounded combined 5% alone cannot distinguish the alternatives. This concerns the mixed population.

## Seven entries and two diagnostic revisions

[Kyriazoglou et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12529307/) show two changes to EMC. [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12529307.1/mmc5.docx) favors a post-review classification because it lacks several original carcinoma labels and includes rare destinations in Table 2. Under uniform final coding, seven would already include both revisions. The printed 16% and 35% for changes from two other diagnoses use the listed counts as initial totals. Reversing all incoming and outgoing changes under final coding instead gives 14.7% and 28.1%. Both reconstructions depend on consistent labels and one transition per changed patient. Obtain separate original and revised counts before choosing.

Use **Figure 2C** for fusions despite the caption. In [Figure S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12529307.1/mmc3.pdf), the EWSR1–NR4A3 cell in the seven-entry EMC column matches approximately 0.57 on the occurrence scale. Rendering at 1,100 pixels wide gives a color match near y=343, between 0.50 near 354 and 0.75 near 318. Within 0.02 only four of seven fits if the denominator is the column count. The pooled plot also gives four. Two TAF15–NR4A3 events lack this mapping. No regimen or clinical benefit is explicitly attributed to EMC.

## Audit trail

Full AI review of applicable published results for both Tier 1 reports. Human adjudication, comprehensive citation follow-up and unavailable underlying mappings remain open. Preserve phase-26–30, models-31–32, smart-31, partners-04–05 and specimens18-17–29. Rechecks here do not create independent issues or observations. Reopen with revised files, histology and assay crosswalks or treatment linkage. The eight Europe PMC citing records for the first report are discovery leads only.

[Checks](checks.csv) and [coverage](coverage.csv) use the [saved public receipts](sources.json) from prior reviews, with original retrieval times. Run `python check.py` offline or `python check.py ../raw` with the cached sources, PyMuPDF and openpyxl to verify hashes and selected source calculations.
