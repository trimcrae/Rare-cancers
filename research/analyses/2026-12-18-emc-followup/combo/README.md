---
id: DOC-EMC-COMBO32-20261218
title: What the two combination trial records establish for EMC
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check trial populations, exposure, adverse events and outcome attribution.
scope: Two Tier 1 registry records linked to existing study families. AI review only.
audience: [external reviewers, maintainers]
---

# What the two combination trial records establish for EMC

Neither registry identifies extraskeletal myxoid chondrosarcoma (EMC) in a results row. The publications establish inclusion. Treat the registry observations as additional evidence about those same cohorts. No individual molecular confirmation follows from either registry.

## Selumetinib plus pembrolizumab

[Table 1c](https://pmc.ncbi.nlm.nih.gov/articles/PMC11164811/) locates one EMC in the 125 mg group. [Registry results](https://clinicaltrials.gov/study/NCT03833427?tab=results) confirm **14 starts, 14 treated and 14 with an adverse event**. Table 2 attributes at least one event to treatment in all 14. This supports a related event in the EMC participant by inclusion. We cannot tell whether it was serious or dose limiting. The only partial response at this dose was in thyroid cancer. The EMC case falls among seven stable and six progressive cases.

The [protocol and analysis plan](https://cdn.clinicaltrials.gov/large-docs/27/NCT03833427/Prot_SAP_000.pdf#page=72) allow several ways to classify dose-limiting toxicity. Grade 2 retinal detachment falls below the specific eye threshold but could qualify through missed doses or treatment discontinuation. The registry provides no individual history to decide this. [Online Resources 3 and 4C](https://pmc-oa-opendata.s3.amazonaws.com/PMC11164811.1/10637_2024_1428_MOESM1_ESM.pdf#page=7) distinguish treatment completion from study exit. The 27 death marks in panel C agree with all-cause mortality across doses, including one more death than exits due to death. Follow-up after exit could explain this.

The [posted protocol](protocol.txt) makes hospitalization or death an exception to excluding progression from adverse events. The registry describes an exception for drug-related progression. Differences between collection and display remain possible. No change to event counts is justified.

Two further problems concern pooled data. Baseline sex labels reverse between registry and paper, giving **10 versus 22 women among 32**, even though dose totals and age bands agree. The registry uses a percentage measure of variation as the unit of minimum drug concentration. Verify the coding and original concentration units before quoting either result. Check whether late sample denominators are reused analysis populations. Twelve participants at 125 mg in the cycle 5 row would be surprising given a median of three cycles.

## RO4929097 with or without vismodegib

[Registry flow](https://clinicaltrials.gov/study/NCT01154452?tab=results) reconciles ten phase Ib starts with nine treated. It supports the planned 21-day lead-in. It cannot reconcile 68 phase II starts with 67 reported participants and 66 in the safety table. The [histology supplement](https://ndownloader.figshare.com/files/39939546) places one EMC in each randomized arm. [Figure 3B](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5e3/9187109/8797cb831f20/nihms-1813171-f0003.jpg) and [Figure 5D](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5e3/9187109/f5be1f166ecf/nihms-1813171-f0005.jpg) disagree on combination treatment. Withhold that magnitude and duration. No objective response was reported in either randomized arm.

The [author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC9187109/) also has an impossible follow-up interval under the printed axis definition. In [Figure 4B](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5e3/9187109/090cbf7b0227/nihms-1813171-f0004.jpg) the final combination censor mark lies beyond 200 months since randomization. From June 2010 through April 2022 fewer than 143 months elapsed. The plot supplies no histology key. Check the publisher version and underlying time origin before quoting the tail. This discrepancy concerns the linked graphic, with the registry providing the date constraint.

## Review boundary

The [checks](checks.csv) use the August 2018 and November 2024 registry versions and revisit the earlier [sarcoma](../../2026-12-17-emc-denominators/targets/README.md) and [solid tumor](../../2026-12-18-emc-antigens/therapy18/README.md) comparisons. The [prior mixed trial](../../2026-12-13-emc-trials/mixed/README.md) and [sarcoma case](../../2026-12-13-emc-trials/unclear/README.md) readings supply independent paths to the same publications. Crossref update queries returned no linked notices. The earlier search could not verify the Gounder publisher PDF. This review covers the public registry versions, listed files and attributable results. It leaves the individual histories and source discrepancies open. No treatment recommendation or standalone paper follows. Reopen on corrected labels, visit counts or linked patient-level results.

Run `python -B check.py` offline. Add the raw directory path to verify successful [receipts](sources.json), registry groups, event counts, outcomes and the article sex rows. The four unavailable figure objects were retrieved from the PMC image server instead. The signed supplement redirect query was removed from the receipt.
